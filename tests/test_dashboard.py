"""Text checks on the dashboard page; nothing here runs a browser.

S24: only http(s) links (behaviour was checked in Node). Q22: motion rules of the page's own <style> block.
Q23: lead rows get their entrance class only on renders that bring fresh rows.
Q24: placeholder rows during the first load only (behaviour was checked in Node).
Q25: stat numbers count up in script, opt-in, with the duration and curve read from the CSS tokens (behaviour was checked in Node).
Q26: the sync button shows work, then a tick that leaves by itself; the toast's curves are pinned (behaviour was checked in Node).
Q26b: the refresh button's icon shows work exactly while a load is out, by a count; the button is never disabled (behaviour was checked in Node).
Q27a: one keyboard focus ring for every focusable element, which no utility class can switch off.
Q27b: enabled buttons press, stat cards lift where a pointer hovers; both opt-in, transform only, shadow fixed.
Q27c: no Tailwind transition utility; links, buttons and fields fade their colours through one token-driven default.
Q30: the footer says "Loading" under the placeholders only, and the error row brings its own footer text (behaviour was checked in Node).
Q34: an answer is stored only after it is known to be a list (behaviour was checked in Node).
Q33: the table keeps the last good answer; the error row is only for a table that never had one (behaviour was checked in Node).
Q35: what is stored can be shown: every element is checked before the answer is stored (behaviour was checked in Node).
Q36: loads are numbered; one that is older than the answer on the screen changes nothing and says nothing, and the error row waits for the last
     load out (behaviour was checked in Node).
Q37: both requests run inside a time limit that covers the fetch and the body, and end on the failure path that exists (behaviour was checked in Node).
"""
import re
from pathlib import Path

PAGE = (Path(__file__).resolve().parents[1] / "frontend" / "index.html").read_text(encoding="utf-8")
SCRIPT = PAGE[PAGE.rindex("<script>"):PAGE.rindex("</script>")]
STYLE = re.sub(r"/\*.*?\*/", "", PAGE[PAGE.index("<style>") + 7:PAGE.index("</style>")], flags=re.S)
OPT_IN = "prefers-reduced-motion: no-preference"
MOVES = re.compile(r"\b(transform|translate|rotate|scale)\b")
TOKENS = {"--motion-fast", "--motion-base", "--motion-slow", "--motion-ease-enter", "--motion-ease-exit", "--motion-ease-standard"}


def css_rules(css, media=""):
    """Yield (enclosing @media, selector, body) per rule. A brace walker: enough for this page, not a CSS parser."""
    position = 0
    while (start := css.find("{", position)) != -1:
        depth, end = 1, start + 1
        while depth:
            depth += {"{": 1, "}": -1}.get(css[end], 0)
            end += 1
        selector, body = css[position:start].strip(), css[start + 1:end - 1]
        if selector.startswith("@media"):
            yield from css_rules(body, selector)
        else:
            yield media, selector, body
        position = end


RULES = list(css_rules(STYLE))
KEYFRAMES = {selector.split()[1]: body for _, selector, body in RULES if selector.startswith("@keyframes")}


def declarations(prefix):
    """(@media, selector, property, value) for each declaration whose property starts with `prefix`."""
    return [
        (media, selector, name.strip(), value.strip())
        for media, selector, body in RULES if not selector.startswith("@keyframes")
        for name, _, value in (item.partition(":") for item in body.split(";"))
        if name.strip().startswith(prefix)
    ]


MOTION = declarations("transition") + declarations("animation")


def test_safe_url_helper_is_defined():
    assert "function safeUrl(" in SCRIPT


def test_every_dynamic_href_goes_through_safe_url():
    hrefs = re.findall(r'href="\$\{([^}]*)\}"', SCRIPT)
    assert hrefs, "expected at least one templated href"
    for expression in hrefs:
        if re.fullmatch(r"\w+", expression):
            definitions = re.findall(rf"(?:const|let|var) {expression} = (.*);", SCRIPT)
            assert len(definitions) == 1, expression
            expression = definitions[0]
        assert "escapeHtml(safeUrl(" in expression, expression


def test_lead_url_is_never_used_raw():
    assert set(re.findall(r"(\w+\()?\w+\.url\b", SCRIPT)) == {"safeUrl("}


# Q22: motion foundation

def test_motion_tokens_are_defined_and_used():
    root = next(body for _, selector, body in RULES if selector == ":root")
    defined = set(re.findall(r"(--motion-[\w-]+)\s*:", root))
    assert TOKENS <= defined
    assert set(re.findall(r"var\((--motion-[\w-]+)", STYLE)) <= defined
    assert MOTION
    for _, selector, name, value in MOTION:
        assert not re.search(r"\d(ms|s)\b", value), f"{selector}: {name} uses a raw time instead of a token"


def test_no_transition_all():
    assert not re.search(r"transition(-property)?\s*:\s*all\b", STYLE)
    assert "transition-all" not in PAGE


def test_no_reduced_motion_duration_hack():
    assert ".01ms" not in PAGE


def test_movement_is_opt_in_for_reduced_motion():
    moving = {name for name, body in KEYFRAMES.items() if MOVES.search(body)}
    assert {"rise-in", "spin"} <= moving
    for media, selector, name, value in MOTION:
        moves = MOVES.search(value) if name.startswith("transition") else moving & set(re.findall(r"[\w-]+", value))
        assert not moves or OPT_IN in media, f"{selector}: `{name}: {value}` must sit inside @media ({OPT_IN})"


def test_entrance_is_css_only_and_cannot_hide_content():
    assert re.findall(r"([\w%]+)\s*\{", KEYFRAMES["rise-in"]) == ["from"]
    entrance = " ".join(value for _, selector, _, value in declarations("animation") if selector == ".rise-in")
    assert "rise-in" in entrance and not re.search(r"\b(forwards|both|infinite)\b", entrance)
    assert not [selector for _, selector, body in RULES if selector.startswith(".rise-") and re.search(r"opacity|visibility|display", body)]
    assert PAGE.count('class="rise-in') >= 5 and "rise-in" not in SCRIPT


def test_no_inline_style_attributes():
    assert 'style="' not in PAGE


# Q23: staggered lead rows

def test_row_entrance_is_opt_in_and_cannot_hide_rows():
    rules = [(media, value) for media, selector, _, value in declarations("animation") if selector == ".row-enter"]
    assert rules and all(OPT_IN in media for media, _ in rules)
    entrance = " ".join(value for _, value in rules)
    assert "rise-in" in entrance and "backwards" in entrance and not re.search(r"\b(forwards|both|infinite)\b", entrance)
    assert not [selector for _, selector, body in RULES if selector.startswith(".row-enter") and re.search(r"opacity|visibility|display", body)]


def test_row_stagger_covers_exactly_one_page_and_stays_short():
    rows = int(re.search(r"const ROWS_PER_PAGE = (\d+);", SCRIPT).group(1))
    steps = {int(n): int(step) for n, step in re.findall(r"\.row-enter:nth-child\((\d+)\)\s*\{\s*--row-step:\s*(\d+);", STYLE)}
    assert steps == {n: n - 1 for n in range(2, rows + 1)}
    root = next(body for _, selector, body in RULES if selector == ":root")
    stagger, base = (int(re.search(rf"{token}:\s*(\d+)ms", root).group(1)) for token in ("--motion-stagger", "--motion-base"))
    assert (rows - 1) * stagger + base <= 600


def test_row_entrance_is_switched_on_per_render_only():
    assert SCRIPT.count("row-enter") == 1 and "${enter ? ' row-enter' : ''}" in SCRIPT
    assert "row-enter" not in PAGE[PAGE.index("<body"):PAGE.rindex("<script>")]
    assert not re.search(r"addEventListener\([^)]*,\s*(applyFilters|renderTable)\)", SCRIPT)


# Q24: loading skeleton

def test_skeleton_shimmer_is_opt_in_and_reduced_motion_still_pulses():
    assert set(re.findall(r"([\w-]+)\s*:", KEYFRAMES["skeleton-sweep"])) == {"transform"}
    sweep = [media for media, _, _, value in declarations("animation") if "skeleton-sweep" in value]
    assert sweep and all(OPT_IN in media for media in sweep)
    assert all(OPT_IN in media for media, selector, _ in RULES if selector.startswith(".skeleton") and "::" in selector)
    still = [value for media, selector, _, value in declarations("animation") if selector == ".skeleton-bar" and not media]
    assert len(still) == 1 and "sync-pulse" in still[0] and "infinite" in still[0]
    assert set(re.findall(r"([\w-]+)\s*:", KEYFRAMES["sync-pulse"])) == {"opacity"}


def test_skeleton_is_one_page_of_rows_built_by_the_script():
    row = re.search(r"const SKELETON_ROW = '(.*)';", SCRIPT).group(1)
    assert row.count("<tr") == 1 and row.count("<td") == PAGE.count("<th ") == 5
    assert 'aria-hidden="true"' in row and "skeleton-bar" in row
    assert "SKELETON_ROW.repeat(ROWS_PER_PAGE)" in SCRIPT
    assert "skeleton" not in PAGE[PAGE.index("<body"):PAGE.rindex("<script>")]


def test_placeholders_and_busy_state_leave_with_any_row_write():
    writers = re.findall(r"(?:body|\$\('leads-table-body'\))\.innerHTML\s*=\s*([^;]*);", SCRIPT)
    assert sorted(writers) == ["SKELETON_ROW.repeat(ROWS_PER_PAGE)", "html"]
    set_rows = re.search(r"function setRows\(html\) \{(.*?)\n        \}", SCRIPT, re.S).group(1)
    assert "body.innerHTML = html;" in set_rows and "body.removeAttribute('aria-busy');" in set_rows
    assert SCRIPT.count("setAttribute('aria-busy', 'true')") == 1 and "aria-busy" not in PAGE[:PAGE.rindex("<script>")]


def test_skeleton_is_for_the_first_load_only_and_every_way_out_removes_it():
    load = SCRIPT[SCRIPT.index("async function loadLeads("):SCRIPT.index("async function forceSync(")]
    assert SCRIPT.count("showSkeleton()") == 2 and re.search(r"try \{\s*if \(first\) showSkeleton\(\);", load)
    assert "const first = firstLoad;" in load and SCRIPT.count("firstLoad = false;") == 1
    # Success: the answer releases the placeholders, and the first rows swap in without the row entrance.
    assert re.search(r"skeletonShown = false;\n(\s*//.*\n)?\s*try \{ applyFilters\(!first\); \}", load)
    # Failure: the error row replaces them even on a silent load, once no other load is out (Q36). Meanwhile a filter change leaves them alone.
    assert "if (!everLoaded && loadsOut === 1) { setRows('<tr>" in load
    assert re.search(r"function renderTable\(enter = false\) \{\s*(//.*\n\s*)?if \(skeletonShown \|\| !everLoaded\) return;", SCRIPT)


# Q25: stat count-up

def test_stat_numbers_use_tabular_figures_and_go_through_the_counter():
    for stat in ("total-leads", "high-score", "average-score", "source-count"):
        assert re.search(rf'<p id="{stat}" class="[^"]*\btabular-nums\b', PAGE), stat
        assert SCRIPT.count(f"countTo('{stat}', ") == 1 and f"$('{stat}').textContent" not in SCRIPT
    assert "$('top-stack').textContent = " in SCRIPT and "countTo('average-score', average, (number) => number.toFixed(1));" in SCRIPT


def test_count_up_is_opt_in_and_takes_its_budget_from_the_css_tokens():
    probe = SCRIPT[SCRIPT.index("function countMotion("):SCRIPT.index("function countTo(")]
    assert "document.visibilityState !== 'visible'" in probe and "matchMedia('(prefers-reduced-motion: no-preference)').matches" in probe
    root = next(body for _, selector, body in RULES if selector == ":root")
    assert "motionTime('--motion-slow')" in probe and "getPropertyValue('--motion-ease-enter')" in probe
    assert set(re.findall(r"'(--motion-[\w-]+)'", SCRIPT)) == {"--motion-slow", "--motion-ease-enter", "--motion-hold"} <= set(re.findall(r"(--motion-[\w-]+)\s*:", root))
    # No second set of numbers: the token's time and any curve literal stay out of the script.
    code = SCRIPT[SCRIPT.index("function motionTime("):SCRIPT.index("function renderStats(")]
    assert re.search(r"--motion-slow:\s*(\d+)ms", root).group(1) not in code and not re.search(r"cubic-bezier\(\s*[\d.]", SCRIPT)
    assert "return time[1] * (time[2] ? 1 : 1000);" in code[:code.index("function countMotion(")] and "Math.min(1, Math.max(0, curve(y1, y2, " in probe


def test_count_up_ends_on_the_real_value_without_waiting_for_a_frame_and_runs_one_loop():
    count = SCRIPT[SCRIPT.index("function countTo("):SCRIPT.index("function renderStats(")]
    assert "setTimeout(finish, motion.duration)" in count and "catch { finish(); }" in count
    assert "if (text === counter.text) return;" in count
    stop = re.search(r"const stop = \(\) => \{(.*?)\};\n", count).group(1)
    assert "cancelAnimationFrame(counter.frame)" in stop and "clearTimeout(counter.timer)" in stop
    assert re.search(r"const finish = \(\) => \{ stop\(\); .*element\.textContent = text; \};", count) and re.search(r"\n\s*stop\(\);\n", count)
    assert count.count("requestAnimationFrame(step)") == 2 and count.count(".textContent = ") == 2
    # A count starts from the number on screen, ends through finish, and formats every frame like the end.
    assert "const from = counter.shown;" in count and "if (!motion || from === value) return finish();" in count
    assert "if (progress >= 1) return finish();" in count and "element.textContent = format(counter.shown);" in count


# Q26: sync button feedback, and the toast

def test_toast_is_a_status_region_that_enters_on_the_enter_curve_and_leaves_faster_on_the_exit_curve():
    assert re.search(r'<div id="toast" class="toast [^"]*" role="status">', PAGE)
    still = {(selector, name): value for media, selector, name, value in declarations("transition") if not media}
    assert still[".toast", "transition"] == "opacity var(--motion-fast) var(--motion-ease-exit)"
    assert (still[".toast.visible", "transition-duration"], still[".toast.visible", "transition-timing-function"]) == ("var(--motion-base)", "var(--motion-ease-enter)")


def test_sync_button_shows_work_then_a_tick_that_only_moves_when_motion_is_allowed():
    button = re.search(r'<button id="sync-button".*?</button>', PAGE, re.S).group(0)
    assert '<svg class="sync-icon"' in button and re.search(r'<svg class="sync-tick[^"]*"[^>]* aria-hidden="true">', button)
    working = [media for media, selector, _, _ in declarations("animation") if selector == ".loading .sync-icon"]
    assert len(working) == 2 and not working[0] and OPT_IN in working[1]
    shown = {selector: value for media, selector, _, value in declarations("display") if not media and "sync-" in selector}
    assert shown == {".sync-tick": "none", ".synced .sync-tick": "block", ".synced .sync-icon": "none"}
    tick = [(media, value) for media, selector, _, value in declarations("animation") if "sync-tick" in selector]
    assert len(tick) == 1 and OPT_IN in tick[0][0] and "tick-in" in tick[0][1] and not re.search(r"\b(forwards|both|infinite)\b", tick[0][1])
    assert re.findall(r"([\w%]+)\s*\{", KEYFRAMES["tick-in"]) == ["from"] and set(re.findall(r"([\w-]+)\s*:", KEYFRAMES["tick-in"])) <= {"opacity", "transform"}


def test_tick_follows_a_sync_that_worked_and_leaves_by_itself_after_the_hold_token():
    root = next(body for _, selector, body in RULES if selector == ":root")
    assert re.search(r"--motion-hold:\s*[\d.]+m?s;", root)
    sync = SCRIPT[SCRIPT.index("function showSynced("):SCRIPT.index("$('search-input').addEventListener")]
    assert "const hold = motionTime('--motion-hold');" in sync and "syncedTimer = setTimeout(() => button.classList.remove('synced'), hold);" in sync
    assert not re.search(r"setTimeout\([^;]*,\s*[\d.]+\)", sync) and "catch { button.classList.remove('synced'); }" in sync
    assert re.search(r"clearTimeout\(syncedTimer\);\s*button\.classList\.remove\('synced'\);\s*button\.classList\.add\('loading'\);", sync)
    assert SCRIPT.count("classList.add('synced')") == 1 and SCRIPT.count("showSynced(button)") == 2 and "if (worked) showSynced(button);" in sync
    assert "let worked = false;" in sync and re.search(r"added\.`\);\s*worked = true;\s*\} catch", sync) and sync.count("worked = ") == 2
    # No tick without a real hold time, and every sync ends with the button usable and its normal label.
    assert "if (!(hold > 0)) return;" in sync
    assert re.search(r"finally \{\s*button\.classList\.remove\('loading'\); button\.disabled = false; button\.querySelector\('span'\)\.textContent = 'Force sync now';", sync)


# Q26b: the refresh button shows work while a load is out

def touched(member):
    """Ids of the elements whose `member` (a regex) the script uses; a variable counts through its one `const name = $('id');`."""
    ids = set()
    for target, name in re.findall(rf"(?:\$\('([\w-]+)'\)|\b(\w+))\.{member}", SCRIPT):
        if name:
            (target,) = set(re.findall(rf"const {name} = \$\('([\w-]+)'\);", SCRIPT))
        ids.add(target)
    return ids


def test_every_element_the_script_marks_as_loading_holds_an_icon_that_shows_it():
    marked = touched(r"classList\.(?:add|toggle)\('loading'")
    assert {"refresh-button", "sync-button"} <= marked
    # The finder sees every way the class is given: the script names it only in classList calls, and the markup never starts with it.
    assert len(re.findall(r"classList\.\w+\('loading'", SCRIPT)) == SCRIPT.count("loading") and not re.search(r'class="[^"]*\bloading\b', PAGE)
    for control in marked:
        element = re.search(rf'<(\w+) id="{control}".*?</\1>', PAGE, re.S).group(0)
        assert re.search(r'<svg class="(?:[^"]* )?sync-icon[ "]', element), control
    # Nothing hides that icon on the refresh button: `.synced` goes on in showSynced only, which is called for the sync button only.
    sync = SCRIPT[SCRIPT.index("async function forceSync("):]
    assert len(re.findall(r"showSynced\(", SCRIPT)) == 2 and "const button = $('sync-button');" in sync and "showSynced(button);" in sync


def test_refresh_button_is_never_disabled_so_a_keyboard_user_keeps_focus_on_it():
    disabled = touched(r"disabled\s*=(?!=)")
    assert "sync-button" in disabled and "refresh-button" not in disabled
    assert not re.search(r"Attribute\('disabled'", SCRIPT)
    assert not re.search(r"\bdisabled\b", re.search(r'<button id="refresh-button"[^>]*>', PAGE).group(0))


def test_refresh_button_shows_work_through_one_switch_that_follows_the_count_of_loads_out():
    switches = re.findall(r"\$\('refresh-button'\)\.classList\.\w+\(([^;]*)\);", SCRIPT)
    assert len(switches) == 1 and "'loading'" in switches[0] and "loadsOut > 0" in switches[0]
    track = re.search(r"function trackLoad\(change\) \{(.*?)\n        \}", SCRIPT, re.S).group(1)
    assert switches[0] in track and track.index("loadsOut += change;") < track.index(switches[0])
    assert re.findall(r"\bloadsOut\s*([-+*/]?=(?!=)|\+\+|--)\s*([^;]*);", SCRIPT) == [("=", "0"), ("+=", "change")]
    # One step up before the try, with nothing waited for in between, and one step down in its finally: success and failure both give the step back.
    load = SCRIPT[SCRIPT.index("async function loadLeads("):SCRIPT.index("async function forceSync(")]
    assert re.findall(r"trackLoad\(([^)]*)\)", SCRIPT) == ["change", "1", "-1"] and load.count("finally") == 1
    assert re.search(r"trackLoad\(1\);\n\s*try \{", load) and "await" not in load[:load.index("trackLoad(1);")]
    assert re.search(r"\} finally \{ trackLoad\(-1\); \}\n        \}\n", load)


# Q27a: keyboard focus ring

def contrast(first, second):
    """WCAG contrast ratio of two #rgb or #rrggbb colours."""
    def luminance(colour):
        digits = colour.lstrip("#")
        digits = "".join(2 * digit for digit in digits) if len(digits) == 3 else digits
        channels = [int(digits[i:i + 2], 16) / 255 for i in (0, 2, 4)]
        red, green, blue = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
        return 0.2126 * red + 0.7152 * green + 0.0722 * blue
    light, dark = sorted((luminance(first), luminance(second)), reverse=True)
    return (light + 0.05) / (dark + 0.05)


def test_focus_ring_is_one_rule_for_every_focusable_element_and_is_not_motion():
    # Universal selector: links, buttons, inputs, selects and script-built rows are covered without a class or an id.
    # `!important` settles it against Tailwind, whose stylesheet is injected after this one (`outline-none`, preflight's `:-moz-focusring`).
    assert [(media, selector) for media, selector, _ in RULES if "focus" in selector] == [("", ":focus-visible")]
    assert declarations("outline") == [
        ("", ":focus-visible", "outline", "2px solid var(--focus-ring) !important"),
        ("", ":focus-visible", "outline-offset", "2px !important"),
    ]
    assert not [selector for _, selector, name, value in MOTION if "outline" in value or "focus" in selector]


def test_nothing_in_the_page_switches_an_outline_off():
    assert not re.search(r"outline-(none|0|hidden|transparent)\b|outline(-style|-width|-color)?\s*:\s*(none|0|transparent)\b|\.outline\w*\s*=", PAGE)


def test_focus_ring_can_be_seen_on_light_and_on_dark_surfaces():
    root = next(body for _, selector, body in RULES if selector == ":root")
    ring = re.search(r"--focus-ring:\s*(#[0-9a-f]{3,6});", root).group(1)
    ink = re.search(r"ink: '(#[0-9a-f]{6})'", PAGE).group(1)
    on_dark = re.fullmatch(r"\s*--focus-ring:\s*(#[0-9a-f]{3,6});\s*", next(body for media, selector, body in RULES if selector == ".bg-ink" and not media)).group(1)
    assert contrast(ring, "#ffffff") >= 4.5 and contrast(on_dark, ink) >= 4.5
    assert contrast(ring, ink) >= 3, "the default ring must still pass on a dark surface that forgot the class"
    # Both dark surfaces that hold controls carry the class the light ring hangs on.
    assert re.search(r'<aside class="sidebar [^"]*\bbg-ink\b', PAGE)
    assert "bg-ink" in re.findall(r'<section class="([^"]*)"', PAGE[:PAGE.index('id="sync-button"')])[-1]


def test_every_control_is_an_element_the_keyboard_can_reach():
    for control in set(re.findall(r"\$\('([\w-]+)'\)\.addEventListener", SCRIPT)):
        assert re.search(rf'<(\w+) id="{control}"', PAGE).group(1) in {"button", "input", "select"}, control
    links = re.findall(r"<a\b[^>]*>", PAGE)
    assert len(links) >= 6 and all(" href=" in link for link in links)
    assert not re.search(r'onclick|role="button"|cursor-pointer|tabindex="-', PAGE)


# Q27b: press and lift

PRESSABLE = ':is(button:not(:disabled), a[class*="px-"])'
FADES = "color, background-color, border-color, opacity"  # what the controls' default transition names, for everyone (Q27c)


def test_enabled_buttons_and_boxed_links_press_only_when_motion_is_allowed():
    press = [(media, selector, body.strip()) for media, selector, body in RULES if ":active" in selector]
    assert len(press) == 1 and press[0][1:] == (f"{PRESSABLE}:active", "transform: scale(.98);")
    assert OPT_IN in press[0][0] and "hover" not in press[0][0]
    # A link with its own horizontal padding is a box, so it presses like a button: the row's "View" link does, text and icon links do not.
    links = re.findall(r'<a href="\$\{url\}"[^>]*class="([^"]*)"', SCRIPT)
    assert ["px-" in classes for classes in links] == [False, True] and "inline-flex" in links[1].split(), "an inline box cannot be transformed"
    assert not [link for link in re.findall(r"<a\b[^>]*>", PAGE[:PAGE.rindex("<script>")]) if "px-" in link]
    # The press eases through the controls' default (Q27c): inside the opt-in block its property list gains `transform`, for pressable elements only.
    eased = [(media, name, value) for media, selector, name, value in declarations("transition") if selector == ':where(button, a[class*="px-"])']
    assert len(eased) == 1 and OPT_IN in eased[0][0] and "hover" not in eased[0][0]
    assert eased[0][1:] == ("transition-property", f"{FADES}, transform")
    assert STYLE.index(":where(a, button, input)") < STYLE.index(OPT_IN), "equal weight: the later rule wins, so the default must come first"


def test_stat_cards_lift_only_where_a_pointer_hovers_and_their_shadow_stays_fixed():
    lift = [(media, selector, body.strip()) for media, selector, body in RULES if ":hover" in selector and "transform" in body]
    assert len(lift) == 1 and lift[0][1:] == ("article.soft-card:hover", "transform: translateY(-2px);")
    assert OPT_IN in lift[0][0] and "(hover: hover)" in lift[0][0]
    assert [(media, value) for media, selector, _, value in declarations("transition") if selector == "article.soft-card"] == [(lift[0][0], "transform var(--motion-fast) var(--motion-ease-standard)")]
    cards = re.findall(r"<article\b[^>]*>", PAGE)
    assert len(cards) == 5 and all("soft-card" in card for card in cards)
    assert all(not media and ":" not in selector for media, selector, _, _ in declarations("box-shadow"))


def test_nothing_but_colour_opacity_and_transform_is_ever_transitioned():
    for media, selector, name, value in declarations("transition"):
        if name in ("transition", "transition-property"):
            moved = {part.split()[0] for part in re.split(r",(?![^(]*\))", value)}
            assert moved <= {"color", "background-color", "border-color", "opacity", "transform"}, f"{selector}: {value}"
    # No utility class may move something on hover or press behind the opt-in block's back.
    assert not re.search(r"(hover|active|focus):-?(scale|translate|rotate|skew)", PAGE)


def test_table_row_keeps_its_colour_feedback_and_declares_no_transform():
    assert [(media, name, value) for media, selector, name, value in declarations("transition") if "table-row" in selector] == [("", "transition", "background-color var(--motion-fast) var(--motion-ease-standard)")]
    assert not [selector for _, selector, body in RULES if re.search(r"table-row|\btr\b", selector) and "transform" in body]


# Q27c: the motion tokens are the only clock

def test_no_tailwind_transition_utility_is_left_in_markup_or_templates():
    classes = re.findall(r'class="([^"]*)"', PAGE) + re.findall(r"classList\.\w+\('([^']*)'", SCRIPT)
    assert len(classes) > 100
    assert not [attr for attr in classes if re.search(r"(?<![\w-])(transition\b|duration-|ease-|delay-)", attr)]
    # The one Tailwind animation left is the "Engine active" dot, tracked as Q13.
    assert re.findall(r"(?<![\w-])animate-[\w-]+", " ".join(classes)) == ["animate-pulse"]


def test_links_buttons_and_fields_fade_their_colours_from_the_tokens_for_everyone():
    default = {name: value for media, selector, name, value in declarations("transition") if selector == ":where(a, button, input)" and not media}
    assert default == {"transition-property": FADES, "transition-duration": "var(--motion-fast)", "transition-timing-function": "var(--motion-ease-standard)"}
    # Zero specificity, so it must be the only transition these elements get: no other rule of the page may name a transition for them.
    own = {selector for _, selector, _, _ in declarations("transition")}
    assert own == {":where(a, button, input)", ':where(button, a[class*="px-"])', ".table-row", ".toast", ".toast.visible", "article.soft-card"}
    # The seven that carried the utility are such elements.
    for control in ("search-input", "refresh-button", "prev-page", "next-page", "sync-button"):
        assert re.search(rf'<(input|button) id="{control}"', PAGE), control
    assert len(re.findall(r'<a href="\$\{url\}"', SCRIPT)) == 2


def test_the_default_names_exactly_what_the_controls_change_between_states():
    fades = {"bg": "background-color", "text": "color", "border": "border-color", "opacity": "opacity"}
    at_once = {"ring", "cursor"}  # the search box's ring is a box-shadow and appears at once; the outline (Q27a) is the focus indicator
    changed = set()
    for tag in re.findall(r"<(?:a|button|input)\b[^>]*>", PAGE):
        for utility in re.findall(r"(?:hover|focus|disabled|active):([a-z]+)-", tag):
            assert utility in fades or utility in at_once, f"{utility}: decide whether this state change fades, then list it here"
            changed.add(fades.get(utility))
    assert changed - {None} == set(FADES.split(", "))


# Q30: the footer says what the table shows

def test_footer_says_loading_only_while_the_placeholders_are_up():
    skeleton = re.search(r"function showSkeleton\(\) \{(.*?)\n        \}", SCRIPT, re.S).group(1)
    assert "setFooter('Loading opportunities…');" in skeleton
    assert len(re.findall(r"Loading", PAGE)) == 1, "neither the markup nor another function may say it"


def test_error_row_brings_its_own_footer_text_and_no_page_to_turn_to():
    load = SCRIPT[SCRIPT.index("async function loadLeads("):SCRIPT.index("async function forceSync(")]
    # Inside the same condition as the error row: a refresh that fails keeps the old rows (Q33), so it keeps their count too.
    assert re.search(r"if \(!everLoaded && loadsOut === 1\) \{ setRows\('<tr>[^;]*'\); setFooter\('Could not load opportunities'\); \}", load)
    footer = re.search(r"function setFooter\(text\) \{(.*?)\n        \}", SCRIPT, re.S).group(1)
    assert "$('pagination-info').textContent = text;" in footer and "$('prev-page').disabled = $('next-page').disabled = true;" in footer
    # Two callers and the definition; the only other writer of the footer is renderTable, with the count.
    assert SCRIPT.count("setFooter(") == 3 and SCRIPT.count("$('pagination-info').textContent = ") == 2


# Q34: only a list is stored

def test_an_answer_is_stored_only_after_it_is_known_to_be_a_list():
    load = SCRIPT[SCRIPT.index("async function loadLeads("):SCRIPT.index("async function forceSync(")]
    attempt = load[load.index("try {"):load.index("} catch")]
    # Between the list check and the store sit the element check (Q35) and the way out for an answer older than the screen (Q36), nothing else.
    assert re.search(r"const leads = await withTimeLimit\(LOAD_LIMIT_MS, async \(signal\) => \{\n.*\n.*\n\s*return response\.json\(\);\n\s*\}\);\n(\s*//.*\n)?\s*if \(!Array\.isArray\(leads\)\) throw new Error\([^;]*\);\n\s*if \(!leads\.every\(isLead\)\) throw [^\n]*\n\s*if \(mine < shownLoad\) return;\n\s*allLeads = leads;", attempt)
    assert load.count("response.json()") == 1
    # The start value and the checked answer: nothing else is ever put into the list the page filters.
    assert re.findall(r"\ballLeads\s*=(?!=)\s*([^;]*);", SCRIPT) == ["[]", "leads"]


# Q33: the table keeps the last good answer

def test_an_answer_counts_once_shown_and_only_its_own_attempt_takes_the_claim_back():
    assert re.findall(r"\beverLoaded\s*=(?!=)\s*([^;]*);", SCRIPT) == ["false", "true", "before"]
    load = SCRIPT[SCRIPT.index("async function loadLeads("):SCRIPT.index("async function forceSync(")]
    # After the list check and the stats, which throw on a bad answer: read, claim, render, and the take-back if that render throws.
    # The claim is the flag and the number of the load now on the screen (Q36): both are read, set and put back side by side.
    block = re.search(r"allLeads = leads;\n\s*renderStats\(\);\n(.*?)\n\s*\$\('last-updated'\)", load, re.S).group(1)
    code = " ".join(line.strip() for line in block.splitlines() if not line.strip().startswith("//"))
    assert code == "const before = everLoaded; const shownBefore = shownLoad; everLoaded = true; shownLoad = mine; skeletonShown = false; try { applyFilters(!first); } catch (error) { everLoaded = before; shownLoad = shownBefore; throw error; }"
    assert re.findall(r"\bshownLoad\s*=(?!=)\s*([^;]*);", SCRIPT) == ["0", "mine", "shownBefore"]
    # A value read before an await could be stale when it is put back, so the read sits after the last one.
    assert "await" not in code and "await" not in load[load.index("allLeads = leads;"):] and "everLoaded" not in load[:load.index("allLeads = leads;")]


def test_a_failed_load_writes_the_error_row_only_into_a_table_that_never_had_an_answer():
    load = SCRIPT[SCRIPT.index("async function loadLeads("):SCRIPT.index("async function forceSync(")]
    failure = load[load.index("} catch (error) {\n"):]  # the outer catch; the render's own one stays on its line
    # The toast keeps its own condition, so a refresh the user asked for still says that it failed.
    assert re.search(r"if \(!everLoaded && loadsOut === 1\) \{ setRows\('<tr>[^;]*Backend unavailable[^;]*'\); setFooter\([^;]*\); \}\n\s*if \(showError \|\| first\) showToast\(", failure)
    assert [failure.count(call) for call in ("setRows(", "setFooter(", "showToast(", "last-updated")] == [1, 1, 1, 0]
    # Until then a filter or page change leaves that row alone; these are the only two places that ask.
    assert re.search(r"function renderTable\(enter = false\) \{\s*(//.*\n\s*)?if \(skeletonShown \|\| !everLoaded\) return;", SCRIPT)
    assert SCRIPT.count("!everLoaded") == 2 and len(re.findall(r"\beverLoaded\b", SCRIPT)) == 6


# Q35: what is stored can be shown

def test_every_element_is_checked_before_the_answer_is_stored():
    load = SCRIPT[SCRIPT.index("async function loadLeads("):SCRIPT.index("async function forceSync(")]
    assert re.search(r"const leads = await withTimeLimit\(LOAD_LIMIT_MS, async \(signal\) => \{\n.*\n.*\n\s*return response\.json\(\);\n\s*\}\);\n(\s*//.*\n)?\s*if \(!Array\.isArray\(leads\)\) throw new Error\([^;]*\);\n\s*if \(!leads\.every\(isLead\)\) throw new Error\([^;]*\);\n\s*if \(mine < shownLoad\) return;\n\s*allLeads = leads;\n\s*renderStats\(\);", load)
    assert SCRIPT.count("function isLead(value) {") == 1 and SCRIPT.count("isLead") == 2
    is_lead = re.search(r"function isLead\(value\) \{(.*?)\n        \}", SCRIPT, re.S).group(1)
    assert "Object.prototype.toString.call(value) === '[object Object]'" in is_lead and "(!value.source || typeof value.source === 'string')" in is_lead
    # Printed fields and tags are text, numbers or booleans (the tags as the readers get them); the score is read last, when it cannot throw.
    assert "const prints = (field) => ['string', 'number', 'boolean'].includes(typeof field);" in is_lead
    assert "[value.title, value.author, value.comfort_score, value.score, value.created_at].every((field) => field == null || prints(field))" in is_lead
    assert re.search(r"&& techStack\(value\)\.every\(prints\)\n\s*&& Number\.isFinite\(scoreOf\(value\)\) && scoreOf\(value\) >= 0;", is_lead)
    read = set(re.findall(r"\blead\.(\w+)", SCRIPT))
    assert read == {"title", "author", "source", "url", "tech_stack", "comfort_score", "score", "created_at"}, "a new field is read: decide what isLead needs of it"


def test_tag_reader_gives_a_list_for_every_value():
    reader = re.search(r"function techStack\(lead\) \{(.*?)\n        \}", SCRIPT, re.S).group(1)
    assert "if (Array.isArray(lead.tech_stack)) return lead.tech_stack;" in reader and SCRIPT.count("JSON.parse(") == 1
    assert "return Array.isArray(parsed) ? parsed : [parsed]; } catch { return lead.tech_stack ? [lead.tech_stack] : []; }" in reader


# Q36: the screen never goes back to an older request

OLDER = "if (mine < shownLoad) return;"  # the one comparison: with the newest answer shown, not with the newest load started
WRITES = re.compile(r"allLeads\s*=|renderStats\(|applyFilters\(|renderTable\(|setRows\(|setFooter\(|showToast\(|textContent|innerHTML")


def test_each_load_takes_its_number_when_it_starts_before_anything_is_waited_for():
    load = SCRIPT[SCRIPT.index("async function loadLeads("):SCRIPT.index("async function forceSync(")]
    assert re.findall(r"\bloadsStarted\b[^;]*;", SCRIPT) == ["loadsStarted = 0;", "loadsStarted;"] and SCRIPT.count("++loadsStarted") == 1
    assert "await" not in load[:load.index("const mine = ++loadsStarted;")]
    # The number is read where it was taken, in the two ways out and in the claim, and is never changed.
    assert len(re.findall(r"\bmine\b", SCRIPT)) == 4 and load.count(OLDER) == 2 and load.count("shownLoad = mine;") == 1


def test_a_load_older_than_the_answer_on_the_screen_changes_nothing_and_says_nothing():
    load = SCRIPT[SCRIPT.index("async function loadLeads("):SCRIPT.index("async function forceSync(")]
    attempt, failure = load[load.index("try {"):load.index("} catch (error) {\n")], load[load.index("} catch (error) {\n"):load.index("} finally")]
    # A good answer: every write of the attempt (store, stats, rows, time) sits behind the comparison; before it only the first load's placeholders go up.
    assert attempt.count(OLDER) == 1 and WRITES.findall(attempt[:attempt.index(OLDER)]) == [] and "if (first) showSkeleton();" in attempt
    assert len(WRITES.findall(attempt[attempt.index(OLDER):])) == 4
    # A failure: the log line, then the comparison, then the error row and the toast.
    assert re.search(r"\} catch \(error\) \{\n\s*console\.error\([^;]*\);\n\s*" + re.escape(OLDER) + r"\n", failure)
    assert WRITES.findall(failure[:failure.index(OLDER)]) == [] and len(WRITES.findall(failure[failure.index(OLDER):])) == 3
    # Both ways out are inside the try, so the load still ends in the finally and the count of loads out stays true (Q26b).
    assert re.search(r"\} finally \{ trackLoad\(-1\); \}\n        \}\n", load) and (attempt + failure).count("return;") == 2


def test_error_row_waits_for_the_last_load_out():
    load = SCRIPT[SCRIPT.index("async function loadLeads("):SCRIPT.index("async function forceSync(")]
    failure = load[load.index("} catch (error) {\n"):]
    # In the catch this load still counts as out, so "no other load out" is a count of one. The toast does not wait.
    assert re.search(r"\n\s*if \(!everLoaded && loadsOut === 1\) \{ setRows\([^;]*\); setFooter\([^;]*\); \}\n\s*if \(showError \|\| first\) showToast\(", failure)
    assert failure.index("loadsOut === 1") < failure.index("trackLoad(-1)") and len(re.findall(r"\bloadsOut\b", SCRIPT)) == 4


# Q37: every request has a time limit

def test_every_request_runs_inside_a_time_limit_with_its_signal_on_the_fetch_and_its_body_read_inside():
    limited = re.findall(r"const (\w+) = await withTimeLimit\((\w+), async \(signal\) => \{\n(.*?)\n\s*\}\);\n", SCRIPT, re.S)
    assert [(result, limit) for result, limit, _ in limited] == [("leads", "LOAD_LIMIT_MS"), ("added", "SYNC_LIMIT_MS")]
    for _, _, work in limited:
        lines = [line.strip() for line in work.splitlines()]
        # The signal goes into the fetch, and the body is read before the work ends: a server that sends headers and then stalls is inside the limit too.
        assert len(lines) == 3 and re.fullmatch(r"const response = await fetch\(`[^`]*`, \{ [^;]*, signal \}\);", lines[0])
        assert re.fullmatch(r"if \(!response\.ok\) throw new Error\([^;]*\);", lines[1]) and lines[2] == "return response.json();"
    # No request and no body read outside those two: the helper is named in its definition and at the two calls, nowhere else.
    assert SCRIPT.count("fetch(") == 2 == SCRIPT.count(".json()") and SCRIPT.count("withTimeLimit(") == 3


def test_time_limit_helper_aborts_by_a_timer_that_it_clears_however_the_work_ends():
    helper = re.search(r"async function withTimeLimit\(ms, work\) \{\n(.*?)\n        \}", SCRIPT, re.S).group(1)
    code = " ".join(line.strip() for line in helper.splitlines())
    assert code == "const controller = new AbortController(); const timer = setTimeout(() => controller.abort(), ms); try { return await work(controller.signal); } finally { clearTimeout(timer); }"
    assert SCRIPT.count("new AbortController(") == 1 and SCRIPT.count(".abort(") == 1


def test_both_limits_are_named_constants_and_a_sync_may_take_longer_than_a_load():
    limits = dict(re.findall(r"const (\w+_LIMIT_MS) = (\d+);", SCRIPT))
    assert limits == {"LOAD_LIMIT_MS": "10000", "SYNC_LIMIT_MS": "20000"} and int(limits["LOAD_LIMIT_MS"]) < int(limits["SYNC_LIMIT_MS"])
    # Each name is read once, by its own request, and no bare number stands in for one.
    assert all(len(re.findall(rf"\b{name}\b", SCRIPT)) == 2 for name in limits) and not re.search(r"withTimeLimit\(\d", SCRIPT)
    load = SCRIPT[SCRIPT.index("async function loadLeads("):SCRIPT.index("async function forceSync(")]
    assert "withTimeLimit(LOAD_LIMIT_MS, " in load and "withTimeLimit(SYNC_LIMIT_MS, " in SCRIPT[SCRIPT.index("async function forceSync("):]
