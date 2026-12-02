"""Dashboard source checks plus focused JavaScript runtime checks in Node; no browser is launched.

S24: only http(s) links (behaviour was checked in Node). Q21: refused and missing links render as text.
Q22: motion rules of the page's local stylesheet.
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
Q38: the sync answer is used only after it is known to be a list, and is refused before the table is fetched again (behaviour was checked in Node).
Q10: safe sync errors are shown, and success is reported only after the leads reload (checked in Node).
Q39: search finds a lead by the title and author its row shows: both come from the same two functions (behaviour was checked in Node).
Q32: the one search box is shown at every width: below `sm` the header wraps and the box fills a second row; from `sm` up nothing changed.
Q41: on a small screen each size is said once: the sidebar, its logo and the main panel's corners by a class with its `md:` counterpart, and
     the page's own small-screen block holds only what no class on the same element says.
Q12: the top-stack card counts tags in a Map keyed by the text a row prints, so no tag name can reach into the counter (behaviour was checked in Node).
Q42: that card counts a lead once for a tag, however often the lead carries it: the lead's tag texts go through a Set first (behaviour was checked in Node).
Q43: the row's source badge is two whole characters (code points) of the source's capitals, from one function (behaviour was checked in Node).
Q28a: a change of the score filter or of the sort goes through one helper that cross-fades where the browser can and motion is allowed, and
      renders directly otherwise; search, page turns and loads never do (behaviour was checked in Node).
Q28b: in that cross-fade only the table takes part, for the fast token's time on the standard curve; all of it inside the opt-in block.
Q33: the table keeps the last good answer; the error row is only for a table that never had one (behaviour was checked in Node).
Q35: what is stored can be shown: every element is checked before the answer is stored (behaviour was checked in Node).
Q36: loads are numbered; one that is older than the answer on the screen changes nothing and says nothing, and the error row waits for the last
     load out (behaviour was checked in Node).
Q37: both requests run inside a time limit that covers the fetch and the body, and end on the failure path that exists (behaviour was checked in Node).
S9b: a load reads the leads page by page inside its one time limit and stores them in one place, all pages or nothing; a lead that comes twice is
     kept once; a load cut off at its last page says so in fixed words under the table (behaviour was checked in Node).
S40c: the author, the one piece of outside text that shares a line with the page's own words, sits in <bdi>; every other piece is the whole
      content of a box of its own (behaviour was checked in Node).
Q44a: every class the page's own stylesheet names is carried by an element or given by the script, so no rule is left behind for a class that
      is gone or was renamed.
Q44b: the small-screen block ends right below `md` (767.98px, no whole pixel between them), and the active link's marker on a small screen is
      computed from the wide marker and the sidebar's two widths.
Q44c: a lead row's own class is `lead-row`; the page's stylesheet gives no rule to a name from a short list of Tailwind's, so no class has two
      owners.
Q44d: the one-line clamp of the lead's title and of the top-stack card is the page's own class `one-line` with its own rule; `line-clamp-1`,
      which is Tailwind's name, is gone from the page.
S10f: the API's address is the one set by hand, else the page's own origin for a page that came over http(s) from below `/dashboard/`, else
      the default; both requests build their address from it (the rule's line was run in Node).
Q48a: the toast is seen through one class: `showToast` alone gives it and its own timer takes the same one away, the timer of the toast before
      cleared first; the stylesheet's rule for that class is the one thing between unseen and seen.
Q48b: that class is the page's own name `toast-shown`; `visible`, which is Tailwind's name, is on the list of names the stylesheet gives no rule to.
Q52a: the page's two scripts name no way to ask the network besides `fetch`, which is only ever called, and none to run text as code; the text
      they write into the page holds only the eleven tags of today and no `url(` that leaves the page.
Q55: Node checks the extracted page script's syntax when available; absence of Node is an explicit skip.
Q57: the scripts do not clone elements to add loads, assign `src` or `href`, trigger links, or use `image-set`.
Q58: the tag inventory reads source whole, so `//` inside a template cannot hide markup.
Q76: nor a newer way to ask or to leave the page: `fetchLater`, `WebSocketStream`, `RTCPeerConnection`, `WebTransport`, `customElements`, `navigation`.
Q79: nor do the scripts, read with their comments, say Q61's other words for an address: `image-set(`, `@import`, `@font-face`.
Q52b: the page's markup asks by address for the four tags of the head (Tailwind's script, two `preconnect` links, the fonts' stylesheet) and for
      nothing else; every other address in it is a place in the page itself.
Q52c: the tags the page's script writes carry only the twenty attributes of today, each written as `name="..."`; none is an inline handler.
Q52d: the page's markup has only the thirty-five tags of today, in the page's own spelling; one reader gives its tags to this test and the next.
Q60: no tag of the markup carries an attribute whose name begins with `on`, in any case and however its value is written.
Q62: the markup's `meta` tags are the three of today, whole and in the head; none has `http-equiv`, which could send the page somewhere.
Q63: the tags of the markup carry only the thirty-four attribute names of today, in the page's own spelling.
Q59: every tag with a `target`, in the markup or written by the script, opens a new tab and says `noopener noreferrer`; every link the script
     writes has one.
Q61: the page's own stylesheet, read with its comments, names no way to load by address (`url(`, `image-set(`, `image(`, `src(`, `@import`, `@font-face`) and
     holds no backslash, which could spell one of them unseen.
Q65: the page's markup, read as text, holds no `url(`, `image-set(`, `image(`, `src(` or backslash, so no value of it (a class, a `fill`) loads by address.
S11d: a sync answered with 429 shows the answer's sentence only when it is, to the letter, the cooldown's or (S11h) the rate limit's as the API
      says it; anything else an answer says gets the page's own sentence, and the 429's body is read inside the sync's time limit (behaviour
      was checked in Node).
Q67: the page's `<script>` and `<style>` tags are the four of today as written, with their four closing tags: none has an attribute, a space
     or a capital, which every other reader here would pass by.
Q78: the page's scripts reach an element by a selector only for the sync button's label, and name no `.head`, no list of elements and no copy
     of one: the `<style>` element, whose text is a sheet too, is not reached by its place through any of them.
Q82: nor do they walk from an element to its neighbours: the thirteen names of a child, a sibling, a parent and `closest` are on that list too.
Q84: nor do they find one by its number, by a path or by a point: `.all`, a tree walker, a node iterator, `evaluate` and `elementFromPoint` too.
Q81: the scripts' code does not say the word `head` in any capitals, so the head is not named without a dot either (`document['head']`).
Q94: nor do they make a range, which holds and deletes what stands at a place: `createRange`, `getSelection` and (Q95) any name that holds
     `Range` with its capital, as `caretRangeFromPoint` does.
Q93: nor the word `all`, so the list of every element is not named without a dot or a bracket either (`const { all } = document`).
Q83: where the tests cut a comment off a line of the scripts, no text is open: a ` //` inside a text hides no code behind it from them.
Q85: no backtick text of the scripts runs over a line's end, where a cut could begin inside it with nothing before it on its line.
Q89: no line of the scripts ends in a backslash, behind which a `'` or `"` text would go on over the line's end in the same way.
Q86: the scripts hold no `/* ... */` comment, in which a ` //` would begin a cut and a quote sign would open a text for the tests only.
Q87: no pattern of the scripts holds the ` //` that begins a cut: outside its texts, a line that is cut has no `/` before the cut.
Q91: no backtick stands before a cut on a line of the scripts: a backtick text can hold code in `${ }`, which the tests read as text.
Q88: the page holds no U+2028 and no U+2029, at which a line ends for a browser's script and not for the tests' cut of a comment.
"""
import re
import shutil
import subprocess
from pathlib import Path

import pytest

FRONTEND = Path(__file__).resolve().parents[1] / "frontend"
PAGE = (FRONTEND / "index.html").read_text(encoding="utf-8")
SCRIPT = (FRONTEND / "app.js").read_text(encoding="utf-8")
STYLE_SOURCE = (FRONTEND / "styles.css").read_text(encoding="utf-8")
STYLE = re.sub(r"/\*.*?\*/", "", STYLE_SOURCE, flags=re.S)
TAILWIND_CONFIG = (Path(__file__).resolve().parents[1] / "tailwind.config.js").read_text(encoding="utf-8")
TAILWIND_CSS = (FRONTEND / "tailwind.css").read_text(encoding="utf-8")
OPT_IN = "prefers-reduced-motion: no-preference"
MOVES = re.compile(r"\b(transform|translate|rotate|scale)\b")
TOKENS = {"--motion-fast", "--motion-base", "--motion-slow", "--motion-ease-enter", "--motion-ease-exit", "--motion-ease-standard"}


def test_page_script_is_valid_javascript_when_node_is_available():
    node = shutil.which("node")
    if node is None:
        pytest.skip("Node.js is unavailable; the dashboard script syntax was not checked.")
    result = subprocess.run([node, "--check", str(FRONTEND / "app.js")], capture_output=True, text=True, check=False)
    assert result.returncode == 0, result.stderr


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
    uses = re.findall(r"(\w+\()?\w+\.url\b", SCRIPT)
    assert uses == ["", "", "safeUrl("]  # isLead checks the optional URL's type; the row still sanitizes it


def test_refused_or_missing_lead_urls_render_as_text_without_a_view_link():
    row = row_template()
    table = re.search(r"function renderTable\(enter = false\) \{(.*?)\n        \}", SCRIPT, re.S).group(1)
    assert "const titleLink = url === '#'" in table
    assert '<span class="one-line text-sm font-bold text-slate-800 group-hover:text-blue-600">${title}</span>' in table
    assert "const viewLink = url === '#' ? ''" in table and "${viewLink}" in row


def test_lead_row_only_links_when_the_url_is_usable():
    node = shutil.which("node")
    if node is None:
        pytest.skip("Node.js is required for the dashboard runtime check")
    harness = r"""
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const source = fs.readFileSync(0, 'utf8');
const escape = source.match(/function escapeHtml\(value\) \{[\s\S]*?\n        \}/)[0];
const safe = source.match(/function safeUrl\(value\) \{[\s\S]*?\n        \}/)[0];
const start = source.indexOf('function renderTable(');
const end = source.indexOf('\n        // Q37:', start);
assert(start >= 0 && end > start);
const renderTable = source.slice(start, end);

function render(lead) {
    let rows = '';
    const elements = {
        'pagination-info': { textContent: '' },
        'prev-page': { disabled: false },
        'next-page': { disabled: false }
    };
    const context = {
        skeletonShown: false,
        everLoaded: true,
        currentPage: 1,
        filteredLeads: [lead],
        leadsCapped: false,
        ROWS_PER_PAGE: 8,
        techStack: () => [],
        scoreOf: () => 4,
        escapeHtml: (value) => String(value ?? '').replace(/[&<>'"]/g, (char) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', "'": '&#39;', '"': '&quot;' }[char])),
        safeUrl: (value) => typeof value === 'string' && /^https?:\/\//i.test(value) ? value : '#',
        shownTitle: (value) => value.title || 'Untitled opportunity',
        shownAuthor: () => 'Unknown',
        sourceBadge: () => 'GH',
        formatDate: () => 'Today',
        scoreTone: () => 'score-high',
        setRows: (value) => { rows = value; },
        $: (id) => elements[id]
    };
    vm.runInNewContext(`${escape}; ${safe}; ${renderTable}; renderTable();`, context);
    return rows;
}

const valid = render({ title: 'Good & safe', url: 'https://example.com/issue' });
assert.equal((valid.match(/<a\b/g) || []).length, 2);
assert.match(valid, /href="https:\/\/example\.com\/issue"/);
assert.match(valid, /Good &amp; safe/);

for (const url of ['javascript:alert(1)', null, undefined]) {
    const refused = render({ title: 'Text only', url });
    assert.equal((refused.match(/<a\b/g) || []).length, 0);
    assert.match(refused, /<span class="one-line [^"]*">Text only<\/span>/);
    assert.doesNotMatch(refused, />View<\/a>/);
}
"""
    result = subprocess.run([node, "-e", harness], input=SCRIPT.encode("utf-8"), capture_output=True, check=False)
    assert result.returncode == 0, result.stderr.decode("utf-8", errors="replace")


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
    assert ".01ms" not in STYLE_SOURCE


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
    assert "row-enter" not in PAGE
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
    assert "skeleton" not in PAGE
    # Q113: and the constant's line is one text in single quotes up to its `;`, once, with no quote sign and no backslash inside: `showSkeleton` writes it as markup, and this test's first line reads it with `'(.*)';`, up to the line's last `';`.
    # With a name joined into the text (`...aria-hidden="true">' + note + '<td ...`) or behind it (`+ note + ''`) every test passed, and what the name holds is markup in the table's body. Not seen: what the fixed text itself says, as far as the lines above and the tests of the scripts' texts leave it open (`${note}` typed into it is printed as it stands, no value). The cost: an honest row with a `'` or a `\` in it stops the test until it is allowed on purpose.
    assert len(re.findall(r"\n        const SKELETON_ROW = '[^'\\\n]*';\n", SCRIPT)) == 1


def test_placeholders_and_busy_state_leave_with_any_row_write():
    writers = re.findall(r"(?:body|\$\('leads-table-body'\))\.innerHTML\s*=\s*([^;]*);", SCRIPT)
    assert sorted(writers) == ["SKELETON_ROW.repeat(ROWS_PER_PAGE)", "html"]
    set_rows = re.search(r"function setRows\(html\) \{(.*?)\n        \}", SCRIPT, re.S).group(1)
    # Q110: and `setRows` is these four lines and no other: the callers' tests hold what each hands it, not what it does with the text before the write. A line
    # `html = html.replace('refresh.', 'refresh. ' + reason);` above the write passed every test and puts an error's or an answer's text into every table as markup; so `html += note;`
    # and `body.append(note);` behind it. Not seen: the name or `$` given another meaning (a second `function setRows(` is Q100's count). The cost: an honest new line changes the list on purpose.
    assert set_rows.split("\n            ") == ["", "const body = $('leads-table-body');", "body.innerHTML = html;", "body.removeAttribute('aria-busy');", "skeletonShown = false;"]
    # Q111: and the page names `leads-table-body` three times: the `<tbody>`'s id and one `const body = $('leads-table-body');` each in `setRows` and `showSkeleton`, the two writers. A third writer beside
    # them (`$('leads-table-body').append(note);` behind `renderTable`'s if/else) and a second element with the id in front of the real one each passed every test. Not seen: the name put together from pieces (`$('leads-table-' + 'body')`). The cost: an honest third use changes the number on purpose.
    assert (PAGE + SCRIPT).count("leads-table-body") == 3
    # Q112: and `showSkeleton`, the other writer, is these five lines and no other: a line more that writes into the body (`body.append(note);`) and `body` handed to a name outside the function
    # (`tableBody = body;`), from where any function writes into the table without saying its name, each passed every test. Not seen: the name or `$` given another meaning; what `SKELETON_ROW` holds (a text joined behind it on its own line still passes) and what `setFooter` does with its text. The cost: an honest new line changes the list on purpose.
    assert re.search(r"function showSkeleton\(\) \{(.*?)\n        \}", SCRIPT, re.S).group(1).split("\n            ") == [
        "", "const body = $('leads-table-body');", "body.innerHTML = SKELETON_ROW.repeat(ROWS_PER_PAGE);", "body.setAttribute('aria-busy', 'true');", "skeletonShown = true;", "setFooter('Loading opportunities…');",
    ]
    assert SCRIPT.count("setAttribute('aria-busy', 'true')") == 1 and "aria-busy" not in PAGE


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
    # Q53: the toast's tag is held whole, and the name has one carrier: `toast` stands in one class text of the page, and `toast-shown` in none, so the
    # toast starts unseen. A Tailwind class beside `toast` that hides it for good or shows it always (`hidden`, `invisible`, `opacity-100`, `block`,
    # `visible`) fails here, and so does a second element of the class. The cost: an honest change of the toast's classes changes this line on purpose.
    # Not seen here: a rule of the page's stylesheet that names the toast by its id (Q48a sees its opacity, visibility and display, nothing else)
    # or by its role, an element around the toast that hides it, and a class attribute not written with double quotes.
    assert '<div id="toast" class="toast fixed bottom-5 right-5 z-50 rounded-2xl bg-ink px-4 py-3 text-sm font-semibold text-white shadow-2xl" role="status"></div>' in PAGE
    assert len(re.findall(r'class="[^"]*\btoast\b', PAGE)) == 1
    still = {(selector, name): value for media, selector, name, value in declarations("transition") if not media}
    assert still[".toast", "transition"] == "opacity var(--motion-fast) var(--motion-ease-exit)"
    assert (still[".toast.toast-shown", "transition-duration"], still[".toast.toast-shown", "transition-timing-function"]) == ("var(--motion-base)", "var(--motion-ease-enter)")


# Q48a: the toast's show and its hide are held together

def test_toast_is_shown_by_one_class_that_its_own_timer_takes_away_again():
    body = [line.strip() for line in re.search(r"function showToast\(message\) \{\n(.*?)\n        \}", SCRIPT, re.S).group(1).splitlines()]
    (name,) = re.findall(r"classList\.add\('([\w-]+)'\)", " ".join(body))  # read from the page: a rename of the class changes no line here
    # The class given is the class taken away, by the timer; the timer of the toast before is cleared first, so it cannot hide this one early.
    assert body == ["const toast = $('toast');", "toast.textContent = message;", f"toast.classList.add('{name}');", "clearTimeout(toastTimer);",
                    f"toastTimer = setTimeout(() => toast.classList.remove('{name}'), 3200);"]
    # Nothing else in the script gives or takes that class, reaches for the toast or touches its timer.
    assert [call for call, given in re.findall(r"classList\.(\w+)\('([\w-]+)'", SCRIPT) if given == name] == ["add", "remove"]
    assert len(re.findall(r"""['"`][#.]?toast['"`]""", SCRIPT)) == 1 and len(re.findall(r"\btoastTimer\b", SCRIPT)) == 3
    # The class is the one thing between unseen and seen: the toast starts without it, and of all that can hide an element its rules set these two only.
    assert name not in re.search(r'<div id="toast" class="([^"]*)"', PAGE).group(1).split()
    seen = [(media, selector, set_, value) for hides in ("opacity", "visibility", "display") for media, selector, set_, value in declarations(hides) if "toast" in selector]
    assert seen == [("", ".toast", "opacity", "0"), ("", f".toast.{name}", "opacity", "1")]


def test_toast_slide_ends_at_its_shown_position_only_when_motion_is_allowed():
    shifts = [(media, selector, value) for media, selector, _, value in declarations("transform") if "toast" in selector]
    assert shifts == [
        (f"@media ({OPT_IN})", ".toast", "translateY(12px)"),
        (f"@media ({OPT_IN})", ".toast.toast-shown", "translateY(0)"),
    ]
    moved = [
        value for media, selector, _, value in declarations("transition-property")
        if media == f"@media ({OPT_IN})" and selector == ".toast"
    ]
    assert moved == ["opacity, transform"]


def test_unseen_toast_does_not_intercept_clicks():
    pointer_rules = [value for _, selector, _, value in declarations("pointer-events") if "toast" in selector]
    assert pointer_rules == ["none"]


def test_sync_button_shows_work_then_a_tick_that_only_moves_when_motion_is_allowed():
    button = re.search(r'<button id="sync-button".*?</button>', PAGE, re.S).group(0)
    # Q117: the tick's class text is held whole, and one element carries the name. The page loads Tailwind too, so a `block` or a `hidden` beside `sync-tick`
    # competes with the two display rules below, and a second carrier (`<svg class="text-sm sync-tick">`) is a tick this test never read; each passed every test.
    # The cost: a wanted change of the tick's classes means changing this line on purpose.
    assert '<svg class="sync-icon"' in button and re.search(r'<svg class="sync-tick text-emerald-700"[^>]* aria-hidden="true">', button)
    assert len(re.findall(r'class="[^"]*\bsync-tick\b', PAGE)) == 1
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
    ink = re.search(r'ink: "(#[0-9a-f]{6})"', TAILWIND_CONFIG).group(1)
    on_dark = re.fullmatch(r"\s*--focus-ring:\s*(#[0-9a-f]{3,6});\s*", next(body for media, selector, body in RULES if selector == ".bg-ink" and not media)).group(1)
    assert contrast(ring, "#ffffff") >= 4.5 and contrast(on_dark, ink) >= 4.5
    assert contrast(ring, ink) >= 3, "the default ring must still pass on a dark surface that forgot the class"
    # Both dark surfaces that hold controls carry the class the light ring hangs on.
    assert re.search(r'<aside class="sidebar [^"]*\bbg-ink\b', PAGE)
    assert "bg-ink" in re.findall(r'<section class="([^"]*)"', PAGE[:PAGE.index('id="sync-button"')])[-1]


def test_every_control_is_an_element_the_keyboard_can_reach():
    for control in set(re.findall(r"\$\('([\w-]+)'\)\.addEventListener", SCRIPT)):
        assert re.search(rf'<(\w+) id="{control}"', PAGE).group(1) in {"button", "input", "select"}, control
    links = re.findall(r"<a\b[^>]*>", PAGE + SCRIPT)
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
    assert not [link for link in re.findall(r"<a\b[^>]*>", PAGE) if "px-" in link]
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
    assert [(media, name, value) for media, selector, name, value in declarations("transition") if "lead-row" in selector] == [("", "transition", "background-color var(--motion-fast) var(--motion-ease-standard)")]
    assert not [selector for _, selector, body in RULES if re.search(r"lead-row|\btr\b", selector) and "transform" in body]


# Q27c: the motion tokens are the only clock

def test_no_tailwind_transition_utility_is_left_in_markup_or_templates():
    classes = re.findall(r'class="([^"]*)"', PAGE + SCRIPT) + re.findall(r"classList\.\w+\('([^']*)'", SCRIPT)
    assert len(classes) > 100
    assert not [attr for attr in classes if re.search(r"(?<![\w-])(transition\b|duration-|ease-|delay-)", attr)]
    assert re.findall(r"(?<![\w-])animate-[\w-]+", " ".join(classes)) == []


def test_links_buttons_and_fields_fade_their_colours_from_the_tokens_for_everyone():
    default = {name: value for media, selector, name, value in declarations("transition") if selector == ":where(a, button, input)" and not media}
    assert default == {"transition-property": FADES, "transition-duration": "var(--motion-fast)", "transition-timing-function": "var(--motion-ease-standard)"}
    # Zero specificity, so it must be the only transition these elements get: no other rule of the page may name a transition for them.
    own = {selector for _, selector, _, _ in declarations("transition")}
    assert own == {":where(a, button, input)", ':where(button, a[class*="px-"])', ".lead-row", ".toast", ".toast.toast-shown", "article.soft-card"}
    # The seven that carried the utility are such elements.
    for control in ("search-input", "refresh-button", "prev-page", "next-page", "sync-button"):
        assert re.search(rf'<(input|button) id="{control}"', PAGE), control
    assert len(re.findall(r'<a href="\$\{url\}"', SCRIPT)) == 2


def test_the_default_names_exactly_what_the_controls_change_between_states():
    fades = {"bg": "background-color", "text": "color", "border": "border-color", "opacity": "opacity"}
    at_once = {"ring", "cursor"}  # the search box's ring is a box-shadow and appears at once; the outline (Q27a) is the focus indicator
    changed = set()
    for tag in re.findall(r"<(?:a|button|input)\b[^>]*>", PAGE + SCRIPT):
        for utility in re.findall(r"(?:hover|focus|disabled|active):([a-z]+)-", tag):
            assert utility in fades or utility in at_once, f"{utility}: decide whether this state change fades, then list it here"
            changed.add(fades.get(utility))
    assert changed - {None} == set(FADES.split(", "))


# Q32: search at every width

def search_chain():
    """(tag name, class set) of <main>, each element that encloses the search box, and the box itself. A tag walker for this page, not an HTML parser."""
    stack = []
    for closing, name, rest in re.findall(r"<(/?)(\w+)([^>]*)>", PAGE[PAGE.index("<main"):PAGE.index('id="refresh-button"')]):
        if closing:
            stack.pop()
        elif not rest.endswith("/"):  # the shapes inside an <svg> close themselves
            stack.append((name, set(" ".join(re.findall(r'class="([^"]*)"', rest)).split())))
        if 'id="search-input"' in rest:
            return stack


def test_search_box_is_the_only_one_and_nothing_around_it_is_hidden_at_any_width():
    assert PAGE.count('id="search-input"') == 1 == PAGE.count('type="search"')
    assert re.search(r'<label class="[^"]*">\s*<span class="sr-only">Search opportunities</span>\s*<svg class="pointer-events-none absolute [^>]*>.*?</svg>\s*<input id="search-input" type="search" ', PAGE)
    chain = search_chain()
    assert [name for name, _ in chain] == ["main", "div", "header", "div", "label", "input"]
    # Neither a utility (bare or behind any breakpoint or state prefix) nor a rule of the page's own stylesheet takes one of them off the screen.
    assert not [token for _, tokens in chain for token in tokens if token.split(":")[-1] in {"hidden", "invisible", "sr-only", "collapse"}]
    own = " ".join(selector for _, selector, _, value in declarations("display") + declarations("visibility") if value in ("none", "hidden"))
    assert ".sidebar-bottom" not in own and not [token for _, tokens in chain for token in tokens if re.search(rf"\.{re.escape(token)}(?![\w-])", own)]


def test_search_row_fills_the_width_below_sm_and_every_class_that_does_it_is_undone_from_sm_up():
    (_, header), (_, controls), (_, label), (_, box) = search_chain()[2:]
    # Below `sm`: the header wraps, the controls take a full row, the label grows and the box fills it. Each of those has its `sm:` counterpart
    # on the same element, with the value the wide layout always had (no wrap, own width, `flex: 0 1 auto`, `w-44`), and nothing else is width-dependent.
    pairs = ((header, "flex-wrap", {"sm:flex-nowrap"}), (controls, "w-full", {"sm:w-auto", "sm:gap-5"}), (label, "flex-1", {"sm:flex-initial"}), (box, "w-full", {"sm:w-44", "lg:w-56"}))
    for tokens, small, wide in pairs:
        assert small in tokens and {token for token in tokens if re.match(r"(sm|md|lg|xl|2xl|max-[\w\[\]]+|min-[\w\[\]]+):", token)} == wide, small
    assert {"rise-in", "flex", "items-center", "justify-between", "gap-4"} <= header and {"flex", "items-center", "gap-3"} <= controls and "relative" in label
    # The title, search and refresh control stay in the header; there is no invented profile without authentication.
    places = [PAGE.index(mark) for mark in ("<header", "<h1", 'id="search-input"', 'id="refresh-button"', "</header>")]
    assert places == sorted(places)


def test_pipeline_chart_uses_recent_lead_dates_and_has_no_static_account_or_status_controls():
    chart = SCRIPT.split("function renderChart() {", 1)[1].split("\n        }", 1)[0]
    load = SCRIPT.split("async function loadLeads", 1)[1].split("// Q26:", 1)[0]
    assert "lead.created_at" in chart and "Array.from({ length: 7 }" in chart
    assert "pipeline-label-" in chart and 'role="img" aria-label="New leads created per day over the last seven days"' in PAGE
    assert load.index("allLeads = leads;") < load.index("renderChart();")
    assert all(text not in PAGE for text in ("Aashu M.", "Sign out", "Live sync", "Engine active"))
    assert all(f'id="pipeline-label-{index}"' in PAGE for index in range(4)) and ">Last 7 days</span>" in PAGE


def test_statistics_and_filters_reflow_for_narrow_viewports():
    stack = re.search(r'<div id="stack" class="([^"]+)"', PAGE).group(1).split()
    filters = re.search(r'<div class="([^"]+)"\s*>\s*<label class="sr-only" for="score-filter"', PAGE).group(1).split()
    assert {"grid-cols-1", "sm:grid-cols-2", "xl:grid-cols-4"} <= set(stack)
    assert {"flex", "flex-wrap"} <= set(filters)


# Q41: on a small screen each size is said once

SMALL = "@media (max-width: 767.98px)"  # ends right below Tailwind's `md` (Q44b)
MD = 768  # px, where Tailwind's `md` starts by default (`min-width: 768px`); the page's config names no screens, which the block test holds
FRAME = {  # the page's own class of an element -> its tag and its whole class list
    "sidebar": ("aside", "sidebar flex w-full md:w-[94px] shrink-0 flex-row md:flex-col items-center justify-between md:justify-start bg-ink px-5 md:px-0 py-3 md:py-7 text-white"),
    "sidebar-logo": ("div", "sidebar-logo flex h-[38px] w-[38px] md:h-12 md:w-12 items-center justify-center rounded-2xl bg-butter text-ink shadow-lg shadow-black/10"),
    "main-panel": ("main", "main-panel custom-scrollbar flex min-h-0 min-w-0 flex-1 flex-col overflow-y-auto rounded-t-[22px] md:rounded-l-[38px] md:rounded-tr-none bg-white"),
    "table-wrap": ("div", "table-wrap overflow-x-auto"),
}
HOOKS = set(FRAME) | {"custom-scrollbar", "nav-item", "active", "leads-table"}  # the page's own classes on the elements looked at
UTILITY = {  # a Tailwind class of those elements, without its breakpoint -> the property it sets
    "flex": "display", "w-.+": "width", "h-.+": "height", "min-w-.+": "min-width", "min-h-.+": "min-height", "shrink-0": "flex-shrink", "flex-(col|row)": "flex-direction", "flex-1": "flex",
    "items-.+": "align-items", "justify-.+": "justify-content", "bg-.+": "background", "p[xy]-.+": "padding", "mb-.+": "margin", "text-(white|ink)": "color",
    "text-left": "text-align", "rounded-.+": "border-radius", "shadow-.+": "box-shadow", "overflow-[xy]-.+": "overflow", "relative": "position",
}


def family(name):
    """A longhand counts as its shorthand, so the rule's `border-radius` meets the class `rounded-l-[38px]`."""
    return "border-radius" if name.endswith("radius") else next((short for short in ("overflow", "background", "padding", "margin") if name.startswith(short)), name)


def utility_properties(tokens):
    found = set()
    for token in tokens - HOOKS:
        (name,) = [name for pattern, name in UTILITY.items() if re.fullmatch(pattern, token.split(":")[-1])]  # a class the table does not know stops the test
        found.add(name)
    return found


def own_properties(tokens):
    """What the page's own stylesheet sets on an element with these classes; a rule for its ::before or its scrollbar styles another box."""
    found = set()
    for _, selector, name, _ in declarations(""):
        for subject in (re.split(r"[\s>+~]+", part.strip())[-1] for part in selector.split(",")):
            named = set(re.findall(r"\.([\w-]+)", subject))
            if name and named and named <= tokens and "::" not in subject:
                found.add(family(name))
    return found


def test_sidebar_logo_and_main_panel_say_each_size_once_as_a_class_with_its_md_counterpart():
    for hook, (tag, classes) in FRAME.items():
        assert PAGE.count(f'<{tag} class="{classes}"') == 1 == len(re.findall(rf'class="(?:[^"]* )?{hook}[ "]', PAGE)), hook
    # Nothing else on them depends on the width, and each `md:` class stands right after its small-screen partner for the same property.
    assert {hook: [token for token in classes.split() if ":" in token] for hook, (_, classes) in FRAME.items()} == {
        "sidebar": ["md:w-[94px]", "md:flex-col", "md:justify-start", "md:px-0", "md:py-7"],
        "sidebar-logo": ["md:h-12", "md:w-12"],
        "main-panel": ["md:rounded-l-[38px]", "md:rounded-tr-none"],
        "table-wrap": []}
    for hook, pair in (("sidebar", "w-full md:w-[94px]"), ("sidebar-logo", "h-[38px] w-[38px] md:h-12 md:w-12"),
                       ("main-panel", "rounded-t-[22px] md:rounded-l-[38px] md:rounded-tr-none")):
        assert f" {pair} " in FRAME[hook][1]


def test_small_screen_block_holds_only_the_two_rules_no_class_competes_with():
    assert [(selector, " ".join(body.split())) for media, selector, body in RULES if media == SMALL] == [
        (".nav-item.active::before", "left: 50%; top: auto; bottom: -8px; width: 20px; height: 3px; border-radius: 999px; transform: translateX(-50%);"),
        (".leads-table", "min-width: 700px;")]
    # The one block that looks at the width, and Tailwind's `md` is where it is by default (768px): the page's config names no screens.
    config = TAILWIND_CONFIG
    assert [media for media, _, _ in RULES if "width" in media] == [SMALL] * 2 and "screens" not in config


def test_no_property_is_set_both_by_a_tailwind_class_and_by_a_page_rule_on_the_same_element():
    lists = [set(classes.split()) for classes in re.findall(r'class="([^"]*)"', PAGE) if set(classes.split()) & HOOKS]
    assert len(lists) == 9  # sidebar, logo, four links, main panel, table wrapper, table
    for tokens in lists:
        assert not utility_properties(tokens) & own_properties(tokens), sorted(tokens)
    # The two readers see what is there: the rules that are left, and the classes that took over.
    assert own_properties({"main-panel", "custom-scrollbar"}) == {"box-shadow"} and own_properties({"table-wrap"}) == {"view-transition-name"}
    assert own_properties({"leads-table"}) == {"min-width"} and own_properties({"nav-item"}) == {"color"}
    assert {"width"} <= utility_properties(set(FRAME["sidebar"][1].split())) and {"border-radius", "min-width", "overflow"} <= utility_properties(set(FRAME["main-panel"][1].split()))


# Q44b: the block's limit and the small marker follow from other numbers of the page
def test_small_screen_block_ends_below_md_with_no_whole_pixel_between_them():
    (limit,) = {re.fullmatch(r"@media \(max-width: ([\d.]+)px\)", media).group(1) for media, _, _ in RULES if "width" in media}
    # Below `md`, so the block and the `md:` classes never hold together; above the last whole pixel before it, so no width a zoomed browser can have falls between.
    assert MD - 1 < float(limit) < MD


def test_sidebar_becomes_top_navigation_on_mobile_and_keeps_a_desktop_rail():
    app_shell = re.search(r'<div class="(app-shell [^"]*)">', PAGE).group(1).split()
    sidebar = re.search(r'<aside class="(sidebar [^"]*)">', PAGE).group(1).split()
    nav = re.search(r'<nav class="([^"]*)" aria-label="Primary navigation">', PAGE).group(1).split()
    assert {"flex-col", "md:flex-row"} <= set(app_shell)
    assert {"w-full", "flex-row", "justify-between", "md:w-[94px]", "md:flex-col", "items-center"} <= set(sidebar)
    assert {"flex-row", "justify-end", "gap-5", "md:flex-col", "md:gap-8"} <= set(nav)
    assert 'id="overview-nav" href="#overview" class="nav-item active relative"' in PAGE
    assert re.search(r"\.nav-item\.active::before \{[^}]*left: 50%;[^}]*bottom: -8px;[^}]*transform: translateX\(-50%\);", SHEET)


def test_clicking_a_sidebar_link_moves_the_active_highlight():
    node = shutil.which("node")
    if node is None:
        pytest.skip("Node.js is required for the navigation runtime check")
    harness = r"""
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const source = fs.readFileSync(0, 'utf8');
const start = source.indexOf('const NAV_LINK_IDS =');
const end = source.indexOf('function escapeHtml', start);
assert(start >= 0 && end > start);
const ids = ['overview-nav', 'opportunities-nav', 'analytics-nav', 'stack-nav'];
const links = Object.fromEntries(ids.map((id) => {
    const classes = new Set(id === 'overview-nav' ? ['active'] : []);
    const handlers = {};
    return [id, {
        classes,
        handlers,
        classList: { toggle: (name, active) => active ? classes.add(name) : classes.delete(name) },
        addEventListener: (type, handler) => { handlers[type] = handler; }
    }];
}));
vm.runInNewContext(source.slice(start, end), { $: (id) => links[id] });
links['analytics-nav'].handlers.click();
assert.equal(links['analytics-nav'].classes.has('active'), true);
assert.equal(ids.filter((id) => links[id].classes.has('active')).length, 1);
links['stack-nav'].handlers.click();
assert.equal(links['analytics-nav'].classes.has('active'), false);
assert.equal(links['stack-nav'].classes.has('active'), true);
assert.equal(ids.filter((id) => links[id].classes.has('active')).length, 1);
"""
    result = subprocess.run([node, "-e", harness], input=SCRIPT.encode("utf-8"), capture_output=True, check=False)
    assert result.returncode == 0, result.stderr.decode("utf-8", errors="replace")


# Q44a, Q44c: the classes the page's own stylesheet gives a rule to
STYLED = {name for _, selector, _ in RULES if not selector.startswith("@keyframes") for name in re.findall(r"\.([A-Za-z_][\w-]*)", selector)}


# Q44a: no rule for a class that nothing carries
def test_every_class_the_stylesheet_names_is_carried_by_an_element_or_given_by_the_script():
    # Used: a whole word of a `class="..."` attribute below the stylesheet (the markup and the script's row templates; of a `${...}` in it only the
    # quoted texts count), or the class that a `classList.add` or `classList.toggle` gives. A class the script only takes away is carried by nothing.
    used = {token for value in re.findall(r'class="([^"]*)"', PAGE + SCRIPT)
            for token in re.sub(r"\$\{(.*?)\}", lambda inner: " ".join(re.findall(r"'([^']*)'", inner.group(1))), value).split()}
    used |= set(re.findall(r"classList\.(?:add|toggle)\('([\w-]+)'", SCRIPT))
    dead = sorted(STYLED - used)
    assert not dead, f"the page's stylesheet has a rule for a class that nothing carries: {dead}"
    # The readers see every kind: a class of the markup, of the small-screen block, of a script template, of a `${...}` in one, of a classList call.
    # A name inside a `${...}` that is not quoted text is the script's own word, not a class.
    assert {"bg-ink", "skeleton-bar", "row-enter", "toast-shown"} <= STYLED & used and "enter" not in used


# Q44c: no class with two owners
# Names Tailwind has a rule or a meaning for. Its whole list comes from the CDN, so these are the ones that have bitten or would be an easy accident here.
TAILWIND_NAMES = {
    "table-row", "line-clamp-1",  # have bitten (Q44)
    "visible",  # was the toast's state class until Q48b, which is `toast-shown` now
    "table", "table-cell", "table-row-group",  # next to `lead-row`, `leads-table`, `table-wrap`
    "truncate",  # next to the page's clamp (`one-line`)
    "hidden", "invisible", "collapse",  # next to the state classes (`loading`, `synced`, `active`)
    "animate-spin", "animate-pulse", "transition",  # next to the page's own motion (`spin`, `sync-pulse`)
    "ring", "outline",  # next to the focus ring
    "container", "group",  # everyday names; `group` is on the lead row for Tailwind's `group-hover:`
}


def test_the_stylesheet_gives_no_rule_to_a_name_that_is_tailwinds():
    # No exception is left since Q44d.
    assert sorted(STYLED & TAILWIND_NAMES) == []
    # The row's own name, on the row and in both of its rules; that the row and the rules agree is held by the test above, in both directions.
    assert '<tr class="lead-row group${' in SCRIPT and {".lead-row", ".lead-row:hover"} <= {selector for _, selector, _ in RULES}
    # Q44d: the clamp's own name, on its two carriers and in its rule, which is all the page has for it now: the four declarations a one-line clamp takes.
    # Q49: each carrier's class text is held whole, and that there are two of them, counted wherever the name stands in a class text (Q115).
    # A Tailwind class beside `one-line` that undoes the clamp
    # (`truncate`, `flex`, `block`, `overflow-visible`) fails here, with no list of such names to keep. The cost: an honest change of a carrier's
    # classes changes this line on purpose. Not seen here: a class the script gives a carrier (Q114 and Q64c hold those), and a rule of the page's
    # own stylesheet that names a carrier another way (by its id or its tag).
    assert '<p id="top-stack" class="one-line font-display text-2xl font-bold">' in PAGE
    assert 'class="one-line text-sm font-bold text-slate-800 group-hover:text-blue-600">${title}</a>' in SCRIPT
    assert len(re.findall(r'class="[^"]*\bone-line\b', PAGE + SCRIPT)) == 3
    assert [" ".join(body.split()) for _, selector, body in RULES if "one-line" in selector] == ["display: -webkit-box; -webkit-line-clamp: 1; -webkit-box-orient: vertical; overflow: hidden;"]
    # The old names are gone from the whole page, so nothing asks Tailwind for its `table-row` or its `line-clamp-1` either.
    assert "table-row" not in PAGE and "line-clamp-1" not in PAGE


# Q28a: a change of the score filter or of the sort cross-fades the table

def cross_fade():
    helper = re.search(r"function crossFade\(render\) \{(.*?)\n        \}", SCRIPT, re.S).group(1)
    return "\n".join(line for line in helper.splitlines() if not line.strip().startswith("//"))


def test_only_the_score_filter_and_the_sort_go_through_the_one_helper_that_starts_a_view_transition():
    # Named twice in the page, both times in the helper: the test that the browser has it, and the one call.
    assert SCRIPT.count("startViewTransition") == 2 == cross_fade().count("document.startViewTransition")
    listeners = dict(re.findall(r"\$\('([\w-]+)'\)\.addEventListener\('\w+', (.*)\);\n", SCRIPT))
    assert len(listeners) == 7 and listeners["score-filter"] == listeners["sort-select"] == "() => crossFade(applyFilters)"
    # Typing stays instant, page turns keep their row entrance (Q23), and a load renders with no pause before its take-back (Q33); a sync renders through its load.
    assert listeners["search-input"] == "() => applyFilters()" and all("renderTable(true)" in listeners[button] for button in ("prev-page", "next-page"))
    assert SCRIPT.count("crossFade") == 3 and "try { applyFilters(!first); }" in SCRIPT


def test_cross_fade_renders_directly_on_its_three_conditions_exactly_once_and_hears_every_promise():
    code = cross_fade()
    # Direct and at once: no such function, a hidden tab, or reduced motion. The last two are the opt-in test the count-up uses (Q25), written once.
    assert "if (typeof document.startViewTransition === 'function' && !motionOff()) fade = document.startViewTransition(once);" in code
    assert "function motionOff() { return document.visibilityState !== 'visible' || !window.matchMedia('(prefers-reduced-motion: no-preference)').matches; }" in SCRIPT
    assert SCRIPT.count("motionOff()") == 3 and SCRIPT.count("visibilityState") == 1 == SCRIPT.count("matchMedia(")
    assert re.search(r"function countMotion\(\) \{\n\s*if \(motionOff\(\)\) return null;", SCRIPT)
    # Once and with no argument, whatever the browser does. A fade that cannot start is logged, and the direct render sits outside the try, so its own error is not caught here.
    assert "const once = () => { if (ran) return; ran = true; render(); };" in code and code.count("render()") == 1 and code.count("once") == 3
    assert re.search(r"try \{\n\s*if \(typeof [^\n]*\n\s*\} catch \(error\) \{ console\.error\([^;]*\); \}\n\s*if \(!fade\) return once\(\);\n", code)
    # The render's error is written once, from the promise that carries it; the other two are heard and say nothing.
    assert "Promise.resolve(fade.updateCallbackDone).catch((error) => console.error(" in code and code.count("console.error(") == 2
    assert "[fade.ready, fade.finished].forEach((promise) => Promise.resolve(promise).catch(() => {}));" in code


# Q28b: only the table fades, for a time from the tokens

MOTION_BLOCK = f"@media ({OPT_IN})"  # the one block for everybody who allows motion, with no further condition


def test_only_the_table_takes_part_in_a_view_transition_and_only_inside_the_opt_in_block():
    names = sorted((media, selector, value) for media, selector, _, value in declarations("view-transition-name"))
    assert names == [(MOTION_BLOCK, ".table-wrap", "lead-table"), (MOTION_BLOCK, ":root", "none")]
    # Nowhere else: not in an attribute, not from the script. The second `:root` rule holds nothing but the opt-out of the page as a whole.
    assert STYLE_SOURCE.count("view-transition-name") == 2 and "view-transition" not in SCRIPT and "viewTransitionName" not in SCRIPT
    assert [(media, body.strip()) for media, selector, body in RULES if selector == ":root"][1:] == [(MOTION_BLOCK, "view-transition-name: none;")]
    # A name must be unique among the elements on the screen: one selector carries it, and one element carries that class.
    assert len(re.findall(r'class="(?:[^"]* )?table-wrap[ "]', PAGE)) == 1 and "table-wrap" not in SCRIPT
    assert re.search(r'<div class="table-wrap [^"]*">\s*<table class="leads-table ', PAGE)


def test_the_fade_takes_one_duration_and_one_curve_from_the_tokens_on_the_group():
    pseudo = [(media, selector, body.strip()) for media, selector, body in RULES if "view-transition" in selector]
    timing = "animation-duration: var(--motion-fast); animation-timing-function: var(--motion-ease-standard);"
    # The only rule for a part of the transition, tokens only: the old and the new picture inherit it, and the browser's own fade and size change stay as they are.
    assert pseudo == [(MOTION_BLOCK, "::view-transition-group(lead-table)", timing)] and STYLE_SOURCE.count("::view-transition") == 1
    assert STYLE_SOURCE.count("lead-table") == 2 and "object-fit" not in STYLE
    # The token tests (defined, no raw time, movement opt-in) read these two declarations as well.
    assert [name for _, selector, name, _ in MOTION if "view-transition" in selector] == ["animation-duration", "animation-timing-function"]
    root = next(body for _, selector, body in RULES if selector == ":root")
    assert float(re.search(r"--motion-fast:\s*([\d.]+)ms;", root).group(1)) < 200


# Q30: the footer says what the table shows

def test_footer_says_loading_only_while_the_placeholders_are_up():
    skeleton = re.search(r"function showSkeleton\(\) \{(.*?)\n        \}", SCRIPT, re.S).group(1)
    assert "setFooter('Loading opportunities…');" in skeleton
    assert len(re.findall(r"Loading", SCRIPT)) == 1, "no other function may say it"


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
    # S9b: the list check is each page's own, the first thing done with a body. The load stores what the reader of the pages hands back whole, and
    # between that and the store sits the way out for an answer older than the screen (Q36), nothing else.
    assert re.search(r"\n\s*const batch = await response\.json\(\);\n\s*if \(!Array\.isArray\(batch\)\) throw new Error\([^;]*\);\n", page_reader())
    assert re.search(r"const \{ leads, capped \} = await withTimeLimit\(LOAD_LIMIT_MS, fetchLeads\);\n\s*if \(mine < shownLoad\) return true;\n(\s*//.*\n)?\s*allLeads = leads;", attempt)
    assert page_reader().count("response.json()") == 1 and "json()" not in load
    # The start value and the checked answer: nothing else is ever put into the list the page filters.
    assert re.findall(r"\ballLeads\s*=(?!=)\s*([^;]*);", SCRIPT) == ["[]", "leads"]


# Q38: the sync answer is used only as a list

def test_sync_answer_is_refused_before_the_reload_and_before_its_length_is_read_unless_it_is_a_list():
    sync = SCRIPT[SCRIPT.index("async function forceSync("):SCRIPT.index("$('search-input').addEventListener")]
    # The answer is checked before the reload; a successful reload is required before the added toast is allowed.
    assert re.search(r"\n\s*\}\);\n(\s*//.*\n)?\s*if \(!Array\.isArray\(added\)\) throw new Error\([^;]*\);", sync)
    assert "if (!await loadLeads(false)) { showToast('Sync completed, but leads could not be refreshed.'); return; }" in sync
    assert sync.index("try {") < sync.index("Array.isArray(added)") < sync.index("loadLeads(false)") < sync.index("} catch") and sync.count("loadLeads(") == 1
    # Nothing but its length is read from it: what the table stores comes from the reload, which checks its own answer (Q34, Q35).
    assert re.findall(r"\badded\b(?!\.`)(\.\w+|\[)?", sync) == ["", "", ".length", ".length"]


# Q33: the table keeps the last good answer

def test_an_answer_counts_once_shown_and_only_its_own_attempt_takes_the_claim_back():
    assert re.findall(r"\beverLoaded\s*=(?!=)\s*([^;]*);", SCRIPT) == ["false", "true", "before"]
    load = SCRIPT[SCRIPT.index("async function loadLeads("):SCRIPT.index("async function forceSync(")]
    # After the list check and the stats, which throw on a bad answer: read, claim, render, and the take-back if that render throws.
    # The claim is the flag and the number of the load now on the screen (Q36): both are read, set and put back side by side.
    block = re.search(r"allLeads = leads;\n\s*leadsCapped = capped;\n\s*renderStats\(\);\n(.*?)\n\s*\$\('last-updated'\)", load, re.S).group(1)
    code = " ".join(line.strip() for line in block.splitlines() if not line.strip().startswith("//"))
    assert code == "renderChart(); const before = everLoaded; const shownBefore = shownLoad; everLoaded = true; shownLoad = mine; skeletonShown = false; try { applyFilters(!first); } catch (error) { everLoaded = before; shownLoad = shownBefore; throw error; }"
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
    # S9b: each page is checked whole, after the list check and the length check, before one element of it is kept.
    assert re.search(r"\n\s*if \(!Array\.isArray\(batch\)\) throw new Error\([^;]*\);\n\s*if \(batch\.length > PAGE_SIZE\) throw new Error\([^;]*\);\n\s*if \(!batch\.every\(isLead\)\) throw new Error\([^;]*\);\n\s*for \(const lead of batch\) ", page_reader())
    assert SCRIPT.count("function isLead(value) {") == 1 and SCRIPT.count("isLead") == 2
    is_lead = re.search(r"function isLead\(value\) \{(.*?)\n        \}", SCRIPT, re.S).group(1)
    assert "Object.prototype.toString.call(value) === '[object Object]'" in is_lead and "(!value.source || typeof value.source === 'string')" in is_lead
    # Printed fields and tags are text, numbers or booleans (the tags as the readers get them); the score is read last, when it cannot throw.
    assert "const prints = (field) => ['string', 'number', 'boolean'].includes(typeof field);" in is_lead
    assert "[value.title, value.author, value.comfort_score, value.score].every((field) => field == null || prints(field))" in is_lead
    assert "(value.created_at == null || ['string', 'number'].includes(typeof value.created_at))" in is_lead
    assert "(value.url == null || typeof value.url === 'string')" in is_lead
    assert re.search(r"&& techStack\(value\)\.every\(prints\)\n\s*&& Number\.isFinite\(scoreOf\(value\)\) && scoreOf\(value\) >= 0;", is_lead)
    read = set(re.findall(r"\blead\.(\w+)", SCRIPT))
    # S9b reads `id`, as the key of a Set only: any value is a key, and one that equals no other just keeps its lead, so isLead asks nothing of it.
    assert read == {"title", "author", "source", "url", "tech_stack", "comfort_score", "score", "created_at", "id"}, "a new field is read: decide what isLead needs of it"


def test_tag_reader_gives_a_list_for_every_value():
    reader = re.search(r"function techStack\(lead\) \{(.*?)\n        \}", SCRIPT, re.S).group(1)
    assert "if (Array.isArray(lead.tech_stack)) return lead.tech_stack;" in reader and SCRIPT.count("JSON.parse(") == 1
    assert "return Array.isArray(parsed) ? parsed : [parsed]; } catch { return lead.tech_stack ? [lead.tech_stack] : []; }" in reader


def test_invalid_dates_sort_as_epoch_instead_of_returning_nan():
    filters = re.search(r"function applyFilters\(enter = false\) \{(.*?)\n        \}", SCRIPT, re.S).group(1)
    assert "const safeADate = Number.isFinite(aDate) ? aDate : 0;" in filters
    assert "const safeBDate = Number.isFinite(bDate) ? bDate : 0;" in filters
    assert "return sort === 'oldest' ? safeADate - safeBDate : safeBDate - safeADate;" in filters


# Q39: search finds a lead by what its row says

def test_search_text_and_row_take_the_shown_title_and_author_from_the_same_two_functions():
    for name, field, fallback in (("shownTitle", "title", "Untitled opportunity"), ("shownAuthor", "author", "Unknown")):
        # The one reader of the field, holding the one copy of its stand-in text; `||`, so every falsy value shows and searches as that text.
        assert f"function {name}(lead) {{ return lead.{field} || '{fallback}'; }}" in SCRIPT
        assert SCRIPT.count(f"lead.{field}") == 1 == SCRIPT.count(fallback) and SCRIPT.count(f"{name}(") == 3
    search = re.search(r"function applyFilters\(enter = false\) \{(.*?)\n        \}", SCRIPT, re.S).group(1)
    assert "const haystack = `${shownTitle(lead)} ${shownAuthor(lead)} ${lead.source || ''} ${stack}`.toLowerCase();" in search
    table = re.search(r"function renderTable\(enter = false\) \{(.*?)\n        \}", SCRIPT, re.S).group(1)
    assert "const title = escapeHtml(shownTitle(lead));" in table and "<p class=\"mt-1 text-[11px] font-medium text-slate-400\">By <bdi>${escapeHtml(shownAuthor(lead))}</bdi> <span" in table


# S40c: outside text cannot change how the page's own words read

def row_template():
    table = re.search(r"function renderTable\(enter = false\) \{(.*?)\n        \}", SCRIPT, re.S).group(1)
    return table[table.index("return `<tr"):table.index("</tr>`;")]


def test_author_is_isolated_from_the_words_of_its_line_and_still_escaped():
    line = re.search(r'<p class="mt-1 [^"]*">(.*?)</p>', row_template()).group(1)
    assert line == 'By <bdi>${escapeHtml(shownAuthor(lead))}</bdi> <span class="mx-1">·</span> ${formatDate(lead.created_at)}'
    # Markup in the row only: what is searched and what shownAuthor gives hold no element (their own text is pinned under Q39).
    assert SCRIPT.count("bdi") == 2 == row_template().count("bdi")


def test_every_other_piece_of_outside_text_is_the_whole_content_of_a_box_of_its_own():
    row = row_template()
    alone = {"${escapeHtml(sourceBadge(lead))}": "div", "${escapeHtml(lead.source || '—')}": "td", "${escapeHtml(item)}": "span"}
    for piece, tag in alone.items():
        assert row.count(piece) == 1 and re.search(rf"<{tag} [^<>]*>{re.escape(piece)}</{tag}>", row), piece
    assert "${titleLink}" in row and "${viewLink}" in row
    assert 'url === \'#\' ? `<span class="one-line text-sm font-bold text-slate-800 group-hover:text-blue-600">${title}</span>`' in SCRIPT
    assert 'const viewLink = url === \'#\' ? \'\'' in SCRIPT
    assert row.count("escapeHtml(") == 4, "a new piece of outside text is printed: decide whether it shares a line with the page's words"
    # Q103: the row interpolates in these eleven places and in no other: `<td>${lead.source}</td>` as a sixth box, its `escapeHtml` forgotten, passed every line above, which hold each
    # piece where it stands and not that there is no other; what GitHub or a manual lead sends would then be markup in the page. The title and its optional links are prepared above
    # the row; Q21 and the dynamic-href test pin those branches. Read: what stands behind each `${` up to the first `}` or backtick, so the tags' place, which holds a backtick text
    # of its own, gives two entries. Not seen: what a name or a function of the list is made of where no test holds it (`const score = lead.score;`, `+ lead.source` behind `url`'s
    # `escapeHtml(...)`; `escapeHtml` and `formatDate` themselves are Q104's and Q105's below), and what stands behind the tags' inner text up to its `}` (`|| lead.source`).
    # The cost: an honest new column changes the list on purpose, and whoever changes it sees `escapeHtml` in its neighbours.
    assert re.findall(r"\$\{([^`}]*)", row) == [
        "enter ? ' row-enter' : ''", "escapeHtml(sourceBadge(lead))", "titleLink", "escapeHtml(shownAuthor(lead))", "formatDate(lead.created_at)",
        "escapeHtml(lead.source || '—')", "stack.slice(0, 3).map((item) => ", "escapeHtml(item)", "scoreTone(score)", "score", "viewLink",
    ]
    # Q104: and `escapeHtml` is these three lines, once: every piece of outside text of the page goes through it, and the lines above hold that it is called, not what it does. With
    # the pattern as `/[&<>]/g` every test passed, and a lead's link, which stands inside `href="..."`, could close the attribute and open another. The script is never run here, so the
    # function is held by its text, whole: a line before the `return` stops the test too. Not seen: the name given another meaning without the words `function escapeHtml(`
    # (`escapeHtml = ...`, `var escapeHtml = ...`, a `const escapeHtml` inside the rows' callback, a second function written `escapeHtml (`) and a `const String` of the script's own;
    # another function that the rows call instead is Q103's and the older tests', a built-in replaced under it is Q70's and Q70b's.
    # The cost: an honest change to the function stops the test until the text here says so.
    escape = re.search(r"\n        function escapeHtml\(value\) \{\n            (.*?)\n        \}\n", SCRIPT, re.S).group(1)
    assert escape == """return String(value ?? '').replace(/[&<>'"]/g, (char) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', "'": '&#39;', '"': '&quot;' }[char]));""" and SCRIPT.count("function escapeHtml(") == 1
    # Q105: and `formatDate` is these four lines, once: `${formatDate(lead.created_at)}` is the one place of a row that prints a lead's field without `escapeHtml`, which is right as long
    # as the function hands back `'Recently'` or a date it formatted itself, a month's short name and a day. `if (Number.isNaN(date.getTime())) return value;`, written to show what
    # came for a date that cannot be read, passed every test and prints the field as markup. Not seen: the name given another meaning, as Q104's; `Date` and `Intl` replaced are Q70's
    # and Q70b's; a date written raw into the page elsewhere is not this line's (a text joined behind the rows' `.join('')` is the rows' call's, Q100's).
    # The cost: an honest change to the function, a year in the date, stops the test until the text here says so.
    date = re.search(r"\n        function formatDate\(value\) \{\n            (.*?)\n        \}\n", SCRIPT, re.S).group(1)
    assert date.split("\n            ") == [
        "if (!value) return 'Recently';", "const date = new Date(value);", "if (Number.isNaN(date.getTime())) return 'Recently';",
        "return new Intl.DateTimeFormat('en-US', { month: 'short', day: 'numeric' }).format(date);",
    ] and SCRIPT.count("function formatDate(") == 1
    # Q108: and the rows' call begins and ends as it is written, each once: `setRows` gets the rows joined by nothing, and the lines above hold what a row prints, not what the call
    # puts before, between or behind the rows. A row "Newest: ..." with `visible[0].created_at` in it, joined behind `.join('')`, passed every test and is markup in the table; so is
    # `.concat(value)` before the `.join`, a text given to the `.join`, a text joined before `visible.map(`. The end is read from the row's `</tr>`, so nothing fits between the row
    # and the call's end. Not seen: what stands between the call's first line and the row's `return` (Q106's); a second call of `setRows(` is Q100's count.
    # The cost: an honest change to the call stops the test until the text here says so.
    table = re.search(r"function renderTable\(enter = false\) \{(.*?)\n        \}", SCRIPT, re.S).group(1)
    assert table.count("setRows(visible.map((lead) => {\n") == 1 == table.count("</tr>`;\n                }).join(''));\n")
    # Q106: and from the call's first line to the row's `return` the callback is these lines and no other, the four `const` lines to the letter: Q103 holds the names a row prints,
    # not what they are made of. `const score = lead.score;` printed a field as it came, `+ '?ref=' + lead.source` behind `url`'s `escapeHtml(...)` put one into the link, and
    # `if (!score) return lead.source;` handed `setRows` a field through a second `return`; each passed every test. The comment is held by its beginning and as one line, so its words
    # can still be mended and no code fits behind it; the last piece is empty, so the `return` begins its line. `title`'s line is said here a second time on purpose (Q39's test says
    # it is in `table`): the list reads whole. Not seen: what `techStack`, `scoreOf`, `shownTitle` and `safeUrl` do, held or not by their own tests (`scoreOf` is Q107's).
    # The cost: an honest new line there changes the list on purpose.
    head = table[table.find("setRows(visible.map((lead) => {"):].partition("return `<tr")[0].split("\n                    ")
    assert head[:5] == [
        "setRows(visible.map((lead) => {", "const stack = techStack(lead);", "const score = scoreOf(lead);", "const title = escapeHtml(shownTitle(lead));",
        "const url = escapeHtml(safeUrl(lead.url));",
    ]
    assert head[5] == """const titleLink = url === '#' ? `<span class="one-line text-sm font-bold text-slate-800 group-hover:text-blue-600">${title}</span>` : `<a href="${url}" target="_blank" rel="noopener noreferrer" class="one-line text-sm font-bold text-slate-800 group-hover:text-blue-600">${title}</a>`;"""
    assert head[6] == """const viewLink = url === '#' ? '' : `<a href="${url}" target="_blank" rel="noopener noreferrer" class="inline-flex rounded-lg border border-slate-200 px-3 py-1.5 text-xs font-bold text-slate-600 hover:border-slate-900 hover:bg-slate-900 hover:text-white">View</a>`;"""
    assert [piece[:9] if piece.startswith("//") and piece.splitlines() == [piece] else piece for piece in head[7:]] == ["// S40c: ", ""]
    # Q107: and `scoreOf` is this one line, once: `${score}` is the other place of a row that prints without `escapeHtml`, which is right as long as the function hands back a number,
    # and what `Number(...)` gives prints as digits, a point, a sign, an `e`, `NaN` or `Infinity`, none of them markup. With `Number(` and its `)` taken off every test passed (Q106
    # holds `const score = scoreOf(lead);`, not what it gives), and a text sent as a lead's score is printed as it came; so with `|| lead.score` behind the `Number(...)`.
    # Not seen: the name given another meaning, as Q104's; `Number` replaced is Q70's and Q70b's; what `scoreTone(score)` does with the number is not this line's.
    # The cost: an honest change to the function, a score rounded, stops the test until the text here says so.
    assert SCRIPT.count("\n        function scoreOf(lead) { return Number(lead.comfort_score ?? lead.score ?? 0); }\n") == 1 == SCRIPT.count("function scoreOf(")
    # The two inline elements are boxes: the title by the page's own rule, a tag as an item of its flex row.
    assert re.search(r'<a [^<>]*class="one-line [^<>]*>\$\{title\}</a>', SCRIPT)
    assert re.search(r'<span [^<>]*class="one-line [^<>]*>\$\{title\}</span>', SCRIPT)
    assert "display: -webkit-box" in dict((selector, body) for _, selector, body in RULES)[".one-line"]
    assert '<div class="flex flex-wrap gap-1.5">${stack.slice(0, 3).map((item) => `<span ' in row
    # Q118: the score's pill is this tag, whole, and one element of the page carries the name. The page's rule gives `.score-pill` its one width, and the page loads Tailwind too:
    # `min-w-0` beside the name competes with that rule, `hidden` takes the score out of the row, and the name on the box's `<td>` hands it the width unasked; each passed every test.
    # The rule itself is Q119's and the class texts `scoreTone` hands back are Q120's, both below. The cost: a wanted change of the pill's classes means changing this line on purpose.
    assert row.count('<span class="score-pill inline-flex justify-center rounded-full px-2.5 py-1 text-xs font-bold ${scoreTone(score)}">${score}</span>') == 1
    assert len(re.findall(r'class="[^"]*\bscore-pill\b', SCRIPT)) == 1
    # Q119: and the name means one width: one rule of the stylesheet gives a pill its `min-width`, outside any media block, `34px`, and the stylesheet sets nothing else on
    # the pill, so the pills of `7` and `10` are as wide and the column's numbers line up. The rule taken away, `min-width: 0` in it, `display: none;` beside it and a second rule
    # `.lead-row .score-pill { min-width: 0; }` each passed every test. The cost: a wanted new width, or a second property on the pill, changes this line on purpose.
    assert [(media, selector, value) for media, selector, _, value in declarations("min-width") if "score-pill" in selector] == [("", ".score-pill", "34px")]
    assert own_properties({"score-pill"}) == {"min-width"}
    # Q120: and the pill's class text ends in what `scoreTone` hands back, so its texts are the pill's classes too: the function is there once, it has three `return`s, each a
    # text between quotes, and the three texts are these, in their order. `hidden` in the last text, `min-w-0` in the first, a fourth `return` that hands back a name, a text with
    # `+ ' hidden'` behind it and a second `function scoreTone(score) { return 'hidden'; }` each passed every test. Not seen, on purpose: the bands (B5 tests its 0-to-5
    # thresholds); the name given another meaning, as Q104's. The cost: a wanted new colour changes the list on purpose.
    tone = SCRIPT[SCRIPT.index("function scoreTone(score) {"):].partition("\n        }\n")[0]
    assert SCRIPT.count("function scoreTone(") == 1 and tone.count("return") == 3
    assert re.findall(r"return '([^']*)';", tone) == ["bg-emerald-50 text-emerald-700", "bg-amber-50 text-amber-700", "bg-slate-100 text-slate-500"]


def test_score_filter_and_tones_match_the_zero_to_five_scale():
    assert "/ 5</span>" in PAGE
    assert "/ 10" not in PAGE

    score_filter = re.search(r'<select id="score-filter"[^>]*>(.*?)</select>', PAGE, re.S)
    assert score_filter
    assert re.findall(r'<option value="([^"]+)">([^<]+)</option>', score_filter.group(1)) == [
        ("all", "All scores"),
        ("4", "Score 4+"),
        ("5", "Score 5+"),
    ]

    tone = SCRIPT[SCRIPT.index("function scoreTone(score) {"):].partition("\n        }\n")[0]
    assert re.findall(r"if \(score >= (\d+)\)", tone) == ["5", "4"]


# Q43: the source badge never cuts a character in half

def test_source_badge_is_two_whole_characters_of_the_capitals_from_one_function_the_row_escapes():
    # A list of code points is cut, never the text; capitals first, so the badge is at most two characters whatever a capital grows into.
    assert "function sourceBadge(lead) { return Array.from((lead.source || 'L').toUpperCase()).slice(0, 2).join(''); }" in SCRIPT
    assert SCRIPT.count("sourceBadge(") == 2 and ">${escapeHtml(sourceBadge(lead))}</div>" in row_template()
    # The one cut, the one capital and the one stand-in of the script are the function's.
    assert SCRIPT.count(".slice(0, 2)") == 1 == SCRIPT.count(".toUpperCase()") == SCRIPT.count("'L'")


# Q12: the top-stack card counts tags whatever they are named

def test_tags_are_counted_in_a_map_keyed_by_the_text_a_row_prints():
    stats = re.search(r"function renderStats\(\) \{(.*?)\n        \}", SCRIPT, re.S).group(1)
    code = "\n".join(line for line in stats.splitlines() if not line.strip().startswith("//"))
    assert "const stacks = new Map();" in code and not re.search(r"stacks\[|\{\}|Object\.", code)
    # A tag is text before anything is done with it: the raw tag has no name of its own in the function.
    assert ".map(String)).forEach((name) => stacks.set(name, (stacks.get(name) || 0) + 1))" in code
    assert re.findall(r"\bstacks\b(\.\w+)?", code) == ["", ".set", ".get", ""] and not re.findall(r"(?<![\w-])stack(?![\w-])", code)
    # The entries come in the order of first sight and the sort is stable: among equal counts the tag seen first is on top.
    assert "const top = [...stacks].sort((a, b) => b[1] - a[1])[0];" in code
    # The name reaches the card as text, never as HTML.
    assert "$('top-stack').textContent = top ? top[0] : '—';" in code and "innerHTML" not in code


# Q42: the top-stack card counts leads, not occurrences

def test_a_lead_counts_once_for_a_tag_however_often_it_carries_it():
    stats = re.search(r"function renderStats\(\) \{(.*?)\n        \}", SCRIPT, re.S).group(1)
    code = "\n".join(line for line in stats.splitlines() if not line.strip().startswith("//"))
    # One reader of the tags, and what it reads goes into a Set as text (1 and "1" are one tag) before the one place that adds.
    assert "allLeads.forEach((lead) => new Set(techStack(lead).map(String)).forEach((name) => stacks.set(name, (stacks.get(name) || 0) + 1)));" in code
    assert code.count("techStack(") == 1 == code.count("stacks.set(") and len(re.findall(r"\bString\b", code)) == 1
    # The label names what is counted.
    assert "$('top-stack-count').textContent = top ? `${top[1]} lead${top[1] === 1 ? '' : 's'}` : 'No data';" in code


# Q36: the screen never goes back to an older request

OLDER = "if (mine < shownLoad) return true;"  # the one comparison: with the newest answer shown, not with the newest load started
WRITES = re.compile(r"allLeads\s*=|leadsCapped\s*=|renderStats\(|applyFilters\(|renderTable\(|setRows\(|setFooter\(|showToast\(|textContent|innerHTML")


def test_each_load_takes_its_number_when_it_starts_before_anything_is_waited_for():
    load = SCRIPT[SCRIPT.index("async function loadLeads("):SCRIPT.index("async function forceSync(")]
    assert re.findall(r"\bloadsStarted\b[^;]*;", SCRIPT) == ["loadsStarted = 0;", "loadsStarted;"] and SCRIPT.count("++loadsStarted") == 1
    assert "await" not in load[:load.index("const mine = ++loadsStarted;")]
    # The number is read where it was taken, in the two ways out and in the claim, and is never changed.
    assert len(re.findall(r"\bmine\b", SCRIPT)) == 4 and load.count(OLDER) == 2 and load.count("shownLoad = mine;") == 1


def test_a_load_older_than_the_answer_on_the_screen_changes_nothing_and_says_nothing():
    load = SCRIPT[SCRIPT.index("async function loadLeads("):SCRIPT.index("async function forceSync(")]
    attempt, failure = load[load.index("try {"):load.index("} catch (error) {\n")], load[load.index("} catch (error) {\n"):load.index("} finally")]
    # A good answer: every write of the attempt (store, the flag of S9b, stats, rows, time) sits behind the comparison; before it only the first load's placeholders go up.
    assert attempt.count(OLDER) == 1 and WRITES.findall(attempt[:attempt.index(OLDER)]) == [] and "if (first) showSkeleton();" in attempt
    assert len(WRITES.findall(attempt[attempt.index(OLDER):])) == 5
    # A failure: the log line, then the comparison, then the error row and the toast.
    assert re.search(r"\} catch \(error\) \{\n\s*console\.error\([^;]*\);\n\s*" + re.escape(OLDER) + r"\n", failure)
    assert WRITES.findall(failure[:failure.index(OLDER)]) == [] and len(WRITES.findall(failure[failure.index(OLDER):])) == 3
    # Both ways out are inside the try, so the load still ends in the finally and the count of loads out stays true (Q26b).
    assert re.search(r"\} finally \{ trackLoad\(-1\); \}\n        \}\n", load) and (attempt + failure).count("return true;") == 3


def test_error_row_waits_for_the_last_load_out():
    load = SCRIPT[SCRIPT.index("async function loadLeads("):SCRIPT.index("async function forceSync(")]
    failure = load[load.index("} catch (error) {\n"):]
    # In the catch this load still counts as out, so "no other load out" is a count of one. The toast does not wait.
    assert re.search(r"\n\s*if \(!everLoaded && loadsOut === 1\) \{ setRows\([^;]*\); setFooter\([^;]*\); \}\n\s*if \(showError \|\| first\) showToast\(", failure)
    assert failure.index("loadsOut === 1") < failure.index("trackLoad(-1)") and len(re.findall(r"\bloadsOut\b", SCRIPT)) == 4


# Q37: every request has a time limit

def test_every_request_runs_inside_a_time_limit_with_its_signal_on_the_fetch_and_its_body_read_inside():
    # The sync's request is written out in its call. S9b: a load's requests, one per page, are the work of one call: the reader of the pages is that
    # work, gets the call's signal and hands it to every fetch, so the one limit covers all pages together.
    limited = re.findall(r"const (\w+) = await withTimeLimit\((\w+), async \(signal\) => \{\n(.*?)\n\s*\}\);\n", SCRIPT, re.S)
    assert [(result, limit) for result, limit, _ in limited] == [("added", "SYNC_LIMIT_MS")]
    assert "const { leads, capped } = await withTimeLimit(LOAD_LIMIT_MS, fetchLeads);" in SCRIPT and SCRIPT.count("fetchLeads") == 2
    sync_work = limited[0][2]
    sync_lines = [line.strip() for line in sync_work.splitlines()]
    # The signal goes into the fetch, and both the success body and allowlisted error body are read inside the time limit.
    assert re.fullmatch(r"const response = await fetch\(`[^`]*`, \{ [^;]*, signal \}\);", sync_lines[0])
    assert sync_lines[-1] == "return response.json();"
    assert "const body = allowedDetails.length ? await response.json().catch(() => ({})) : {};" in sync_work
    assert sync_work.index("response.json().catch") < sync_work.index("return response.json();")
    page_work = "\n".join(line for line in page_reader().splitlines() if "response" in line)
    page_lines = [line.strip() for line in page_work.splitlines()]
    assert len(page_lines) == 3 and re.fullmatch(r"const response = await fetch\(`[^`]*`, \{ [^;]*, signal \}\);", page_lines[0])
    assert re.fullmatch(r"if \(!response\.ok\) throw new Error\([^;]*\);", page_lines[1]) and page_lines[2] == "const batch = await response.json();"
    # No request and no body read outside those two: the helper is named in its definition and at the two calls, nowhere else. S11d: the sync
    # reads a second body, the one of a 429, in the statement that throws; so three reads in all, two of them the sync's and inside its limit.
    assert SCRIPT.count("fetch(") == 2 and SCRIPT.count(".json()") == 3 and SCRIPT.count("withTimeLimit(") == 3
    assert limited[0][2].count(".json()") == 2 and page_reader().count(".json()") == 1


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


# S9b: the dashboard reads every page of the leads

def page_reader():
    return re.search(r"async function fetchLeads\(signal\) \{\n(.*?)\n        \}\n", SCRIPT, re.S).group(1)


def test_leads_are_read_page_by_page_with_both_parameters_from_the_constants_until_a_page_comes_back_short():
    from app.api.leads import MAX_LIMIT, MAX_OFFSET  # what the API takes: a page size or an offset above these is a 422, and the load would fail

    sizes = {name: int(number) for name, number in re.findall(r"const (PAGE_SIZE|MAX_PAGES) = (\d+);", SCRIPT)}
    assert sizes == {"PAGE_SIZE": 500, "MAX_PAGES": 20} and sizes["PAGE_SIZE"] <= MAX_LIMIT and (sizes["MAX_PAGES"] - 1) * sizes["PAGE_SIZE"] <= MAX_OFFSET
    lines = [line.strip() for line in page_reader().splitlines()]
    # One request per turn of the loop, for the page the turn's number names; no bare number stands in for a constant.
    assert lines[2] == "for (let page = 0; page < MAX_PAGES; page++) {" and not re.search(r"\d{2}", page_reader())
    assert lines[3] == "const response = await fetch(`${API_BASE}/leads/?limit=${PAGE_SIZE}&offset=${page * PAGE_SIZE}`, { headers: { Accept: 'application/json' }, signal });"
    # A page longer than asked for fails the load before anything of it is kept. A short page is the last one: the stop is the last line of the
    # turn, behind the keep; a load that used up its pages says so in what it returns.
    assert lines[7] == "if (batch.length > PAGE_SIZE) throw new Error('API answer is longer than asked for');"
    assert lines[10:] == ["if (batch.length < PAGE_SIZE) return { leads, capped: false };", "}", "return { leads, capped: true };"]
    assert [len(re.findall(rf"\b{name}\b", SCRIPT)) for name in ("PAGE_SIZE", "MAX_PAGES")] == [6, 3] and len(re.findall(r"\breturn\b", page_reader())) == 2 == page_reader().count("await")


def test_a_lead_that_comes_twice_is_kept_once_and_a_lead_without_an_id_is_always_kept():
    reader = page_reader()
    assert "const leads = [];\n            const seen = new Set();\n            for (" in reader
    assert "for (const lead of batch) { if (lead.id == null || !seen.has(lead.id)) leads.push(lead); seen.add(lead.id); }" in reader
    # The one place that keeps a lead and the only reader of an `id`; the set lives for one load.
    assert reader.count("leads.push(") == 1 == SCRIPT.count("leads.push(") and SCRIPT.count("lead.id") == 3 == reader.count("lead.id") and len(re.findall(r"\bseen\b", reader)) == 3


def test_a_load_cut_off_at_its_last_page_says_so_in_fixed_words_and_the_flag_is_set_only_where_the_leads_are_stored():
    assert "const CAPPED_NOTE = ` · the load stopped at its limit of ${(PAGE_SIZE * MAX_PAGES).toLocaleString('en-US')}`;" in SCRIPT
    table = re.search(r"function renderTable\(enter = false\) \{(.*?)\n        \}", SCRIPT, re.S).group(1)
    # Behind the count and behind "nothing found" alike: a search that finds nothing has looked at the newest ones only.
    assert "$('pagination-info').textContent = (filteredLeads.length ? `Showing ${(start + 1).toLocaleString('en-US')}–${Math.min(start + ROWS_PER_PAGE, filteredLeads.length).toLocaleString('en-US')} of ${filteredLeads.length.toLocaleString('en-US')}` : 'No opportunities found') + (leadsCapped ? CAPPED_NOTE : '');" in table
    assert SCRIPT.count("CAPPED_NOTE") == 2 and len(re.findall(r"\bleadsCapped\b", SCRIPT)) == 3
    # The flag tells of the list that is stored: it starts false and is set on the line after the store, from what the reader of the pages said.
    assert re.findall(r"\bleadsCapped\s*=(?!=)\s*([^;]*);", SCRIPT) == ["false", "capped"] and "\n                allLeads = leads;\n                leadsCapped = capped;\n                renderStats();\n" in SCRIPT


def test_capped_load_footer_formats_counts_and_describes_the_limit_without_claiming_lead_count():
    node = shutil.which("node")
    if node is None:
        pytest.skip("Node.js is required for the dashboard runtime check")
    harness = r"""
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const source = fs.readFileSync(0, 'utf8');
const start = source.indexOf('function renderTable(');
const end = source.indexOf('\n        // Q37:', start);
assert(start >= 0 && end > start);
const renderTable = source.slice(start, end);

function footer(count, capped, page = 1) {
    const elements = {
        'pagination-info': { textContent: '' },
        'prev-page': { disabled: false },
        'next-page': { disabled: false }
    };
    const context = {
        skeletonShown: false,
        everLoaded: true,
        currentPage: page,
        filteredLeads: Array.from({ length: count }, (_, id) => ({ id, title: 'Lead', url: null })),
        leadsCapped: capped,
        ROWS_PER_PAGE: 8,
        CAPPED_NOTE: ` · the load stopped at its limit of ${(500 * 20).toLocaleString('en-US')}`,
        techStack: () => [],
        scoreOf: () => 4,
        escapeHtml: (value) => String(value ?? ''),
        safeUrl: () => '#',
        shownTitle: (value) => value.title,
        shownAuthor: () => 'Unknown',
        sourceBadge: () => 'GH',
        formatDate: () => 'Today',
        scoreTone: () => 'score-high',
        setRows: () => {},
        $: (id) => elements[id]
    };
    vm.runInNewContext(`${renderTable}; renderTable();`, context);
    return elements['pagination-info'].textContent;
}

assert.equal(footer(1234, false), 'Showing 1–8 of 1,234');
assert.equal(footer(9981, true), 'Showing 1–8 of 9,981 · the load stopped at its limit of 10,000');
assert.equal(footer(10000, true), 'Showing 1–8 of 10,000 · the load stopped at its limit of 10,000');
assert.equal(footer(10000, true, 126), 'Showing 1,001–1,008 of 10,000 · the load stopped at its limit of 10,000');
assert.equal(footer(10000, true, 1250), 'Showing 9,993–10,000 of 10,000 · the load stopped at its limit of 10,000');
"""
    result = subprocess.run([node, "-e", harness], input=SCRIPT.encode("utf-8"), capture_output=True, check=False)
    assert result.returncode == 0, result.stderr.decode("utf-8", errors="replace")


# S10f: the API's address follows the page

def test_api_address_is_the_one_set_by_hand_then_the_pages_own_below_dashboard_then_the_default():
    (rule,) = re.findall(r"\n\s*const API_BASE = (.*);\n", SCRIPT)
    by_hand, scheme, path, own, default = re.fullmatch(r"(.+?) \|\| \((.+?) && (.+?) \? (.+?) : (.+?)\)", rule).groups()
    # In this order: what was set by hand, as before S10f; the page's own origin, which is the API's when the API served the page; the default.
    assert (by_hand, own, default) == ("window.LEADSENSE_API_URL", "location.origin", "'http://127.0.0.1:8000'")
    # Both must hold for the middle one: a page opened from a file has the origin `null`, and the slash closes the prefix (`/dashboardx/` is not the API's folder).
    assert (scheme, path) == ("['http:', 'https:'].includes(location.protocol)", "location.pathname.startsWith('/dashboard/')")
    # The rule is the only place in the whole page that reads the page's address or names the one set by hand, so the page itself never sets it.
    assert len(re.findall(r"\blocation\b", SCRIPT)) == 3 and SCRIPT.count("LEADSENSE_API_URL") == 1


def test_both_requests_build_their_address_from_the_one_constant_and_the_script_holds_no_other_address():
    assert re.findall(r"fetch\(`(\$\{\w+\}/[\w/]*)", SCRIPT) == ["${API_BASE}/leads/", "${API_BASE}/leads/sync"] and SCRIPT.count("fetch(") == 2
    # Set once and read by the two requests only; the default is the one full address in the script.
    assert len(re.findall(r"\bAPI_BASE\b", SCRIPT)) == 3 and re.findall(r"\w+://[^\s'`]*", SCRIPT) == ["http://127.0.0.1:8000"]


# Q52a: the page's scripts ask the network through those two requests only
# The two local JavaScript sources: build configuration and browser code. Not a request of the page: a link the script builds from a lead's address (`<a href>`) is followed only when the reader clicks it,
# and `safeUrl` holds what it may be (S24). What a text test cannot see: a name put together from pieces (`window['ev' + 'al']`).
INLINE = [TAILWIND_CONFIG, SCRIPT]
COMMENT = re.compile(r"(?m)(^|\s)//.*$")  # from a `//` that begins a line or follows a space to the end of its line; a `//` inside a text is cut too, which Q83 holds
CODE = [COMMENT.sub("", code) for code in INLINE]
ASKS = re.compile(  # the other ways to ask the network or to load something; what builds a loading tag without any text or writes one from pieces of text; the ways to run text as code
    r"\b(?:XMLHttpRequest|WebSocket|EventSource|importScripts|Image|Audio|navigator|eval|Function)\b"  # `navigator`: sendBeacon, serviceWorker; `Function` works without `new`
    r"|fetchLater|WebSocketStream|RTCPeerConnection|WebTransport|customElements|\bnavigation\b"  # Q76, the newer ways: `WebSocket` above ends at the word and `fetchLater` is another word than `fetch` for every line that reads it, so neither was seen; a peer connection asks its `iceServers`; `navigation.navigate` leaves the page; `customElements.define` with `extends: 'script'` makes a loading tag without `createElement`; `navigation` as a word, in comments too (`Navigation` and `navigationBar` are not it). What a browser does with each was not run
    r"|Work(?:er|let)\b|createElement"  # also SharedWorker, and a worklet's `addModule`; createElementNS
    r"|\b(?:write|writeln)\b|insertAdjacentHTML"  # `'<' + 'script ...'` written into the page; the word itself, called or not (`document['write']`), in comments too; `rewrite` is not it
    r"|outerHTML|createContextualFragment|DOMParser|parseFromString|setHTML|parseHTML|execCommand"  # the other writers and readers of markup from a text; `setHTML` and `parseHTML` also with `Unsafe` behind; `execCommand`: its `insertHTML`
    r"|insertRule|addRule|appendRule|cssRules|styleSheets|adoptedStyleSheets|\bsheet\b|CSSStyleSheet|replaceSync|cssText"  # a rule or a sheet from a text, behind Q61's back (`addRule`: the older `insertRule`; `appendRule`: a keyframe; `sheet` as a word, in comments too, `stylesheet` is not it); the script changes style through `classList` only and reads two tokens (`getComputedStyle`), no `.style`
    r"|\.style\b|setProperty|[sS]tyleMap"  # a style value given to an element behind Q61's and Q65's back; `attributeStyleMap` and `computedStyleMap` too; the word `style` itself is held in the test below
    r"|\banimate\b|KeyframeEffect|\bAnimation\b|getAnimations|setKeyframes"  # an animation made or changed by the script: its frames are style values too; the page's motion is CSS, started by classes (Q44); `requestAnimationFrame` is another word
    r"|\b(?:import|open)\s*\("  # a dynamic import; window.open and a request object's open
    r"""|\bset(?:Timeout|Interval)\(\s*['"`]""")  # a timer given text to run
TAGS = {"a", "bdi", "defs", "div", "linearGradient", "p", "polyline", "span", "stop", "td", "tr"}  # none of them loads anything by itself
PATTERNS = [r"/^https?:\/\//i", r"/^([\d.]+)(m?)s$/", r"/^cubic-bezier\(([^)]+)\)$/"]  # the main script's only backslashes (Q69b)
def test_scripts_name_no_way_to_ask_the_network_besides_fetch_and_none_to_run_text_as_code():
    assert INLINE == [TAILWIND_CONFIG, SCRIPT]
    assert not re.search(r"<script>\s*[^<]|<style>", PAGE)
    assert [found.group(0) for code in INLINE for found in ASKS.finditer(code)] == []
    # `fetch` is only ever called, never handed on under another name; S10f holds the two calls and what they ask for.
    assert [re.findall(r"\bfetch\b(?!\()", code) for code in CODE] == [[], ["fetch"]]
    assert "const SYNC_PROVIDER_FAILURE = 'Could not fetch leads from GitHub.';" in SCRIPT
    # Nor does the code say the word `style`: `x['style']`, `const { style } = x` and `setAttribute('style', ...)` pass a list of names and all need it. The cost: the page's code may
    # not say it (comments may; `getComputedStyle` and `stylesheet` are other words). `CODE` cuts at ` //` inside a text too, which hides the rest of that line; so `.style` is in `ASKS`.
    # In any mix of capitals: an HTML page takes attribute and tag names in any letters (`setAttribute('STYLE', ...)`, `querySelector('STYLE')`).
    assert [re.findall(r"(?i)\bstyle\b", code) for code in CODE] == [[], []]
    # Q81: nor the word `head`: `document['head'].lastElementChild.textContent = '@import ...'` and `const { head } = document` name the element that holds the page's sheet without
    # the dot Q78 looks for. The cost: the code may not say it (comments may; `headers`, `thead` and `header` are other words). Q78's `.head` stays in `REACHES`, for the ` //` in a text.
    assert [re.findall(r"(?i)\bhead\b", code) for code in CODE] == [[], []]
    # Q93: nor the word `all`: `const { all } = document`, `Reflect.get(document, 'all')` and a comment between the dot and the word name the list of every element, the `<style>`
    # element in it by its number, without what Q84 looks for. The cost: the code may not say it (comments may; `allLeads` and `Promise.allSettled` are other words, `Promise.all` is not).
    assert [re.findall(r"(?i)\ball\b", code) for code in CODE] == [[], []]
    # Q64a: and the page says two words with `Attribute` in them, in this order, the busy state's `removeAttribute` and `setAttribute` (what each is called with is the busy state's test's and Q110's list): an attribute
    # given by a call is not text in a tag, so the tests of the templates do not read it. `document.body.setAttribute('onmouseover', 'x');` runs its text as code and `setAttribute('background', '//h.example/p.gif')` loads an address; each passed
    # every test, and so did `setAttributeNS`, `toggleAttribute` and `createAttribute` with `setNamedItem`. Not seen: the name put together from pieces that cut the word (`document.body['setAttr' + 'ibute'](...)`; `'set' + 'Attribute'` still says it); `attributes.setNamedItem` with a node taken from another element. The cost: an honest `getAttribute` or `hasAttribute`, or a comment of the page that says such a word, stops the test until the list says so on purpose.
    assert re.findall(r"\w*Attribute\w*", SCRIPT) == ["removeAttribute", "setAttribute"]
    # Q114: and every `classList` of the page is followed by `.add('word')`, `.remove('word')` or `.toggle('word', `, one written-out word of letters, digits, `_` and `-`: Tailwind's script turns a class it has never seen into a rule, and a class
    # can name an address (Q61, Q79 and Q96 refuse such words in the classes the page writes out); a class given from a name is written out nowhere, so no test read it. `$('sync-button').classList.add(note);`, `.toggle(note, true)`, `.replace('bg-mist', note)`
    # and a function saying `$('sync-button').classList.add(lead.source);` each passed every test. Not seen: the class by another way than the word, `.attributes.class.value = note;` (what is left of Q64; `.className` is Q64c's); the word `classList` put together from pieces. The cost: an honest `classList.contains(...)` or `replace(...)`, a second word in one call, or a comment of the page that says `classList`, stops the test until the line says so on purpose.
    assert re.findall(r"classList(?!\.(?:add|remove)\('[\w-]+'\)|\.toggle\('[\w-]+', )", SCRIPT) == []
    # Q64b: and the names beginning with `on` that stand in front of an assignment sign (`=`, `&&=`, `||=`, `??=`), in each script: none in the settings, and the page script's own `once`: a handler given by
    # assignment is neither text in a tag nor an `addEventListener`, and only `onclick` and an assignment through `document`/`window` were refused. `onerror = () => {};`, `onerror = forceSync;` and
    # `$('sync-button').onmouseover = forceSync;` each passed every test. Not seen: the name in brackets (`$('sync-button')['onmouseover'] = ...`); a handler in an object handed to a function. The cost: an honest new name of the script's own that begins with `on` (`const online = ...`) changes the list on purpose.
    assert [re.findall(r"(?<![\w$])(on\w*)\s*(?:&&|\|\||\?\?)?=(?![=>])", code) for code in INLINE] == [[], ["once"]]
    # Q64c: and the page does not say the word `className`: its class changes go through `classList`, which Q114 holds to one written-out word; a class given by assignment is Q114's reason by the other door.
    # `$('sync-button').className = note;` and `$('sync-button').className += ' ' + note;` each passed every test. Not seen: the word put together from pieces (`.attributes.class.value = note;` and `.dataset.note = note;` are Q64d's). The cost: an honest `className` in the script, or the word in a comment of the page, changes the line on purpose.
    assert "className" not in SCRIPT
    # Q64d: and the properties the scripts assign to, the names behind a dot and in front of an assignment sign (`=`, `+=`, `??=` and the like), are these: one in the settings, seven in the page's script. A rule
    # per property was always one name behind (`.ping`, `.target`, `.href`, `.src`, `.background`, `.className`); the list holds them and the ones not thought of. On the button found by `$('sync-button')`,
    # `.formAction = note;`, `.href = note;`, `.dataset.note = note;` and `.attributes.class.value = note;` each passed every test. Not seen: a name of the list on another element (`$('sync-button').textContent = note;`
    # passes: what is written where is Q52's and Q110's); the name in brackets (`['formAction'] = note`). The cost: an honest new property the script assigns to changes the list on purpose. Read in `CODE`: a comment says `.allLeads =`.
    assert [sorted(set(re.findall(r"\.\s*([\w$]+)\s*(?:[-+*/%&|^]|\*\*|<<|>>>?|&&|\|\||\?\?)?=(?![=>])", code))) for code in CODE] == [
        ["exports"], ["disabled", "frame", "innerHTML", "shown", "text", "textContent", "timer"]]


def test_scripts_do_not_clone_load_or_navigate_by_side_effect():
    side_effects = re.compile(r"cloneNode|\.\s*(?:src|href)\s*=(?!=|>)|\.\s*click\s*\(|image-set\s*\(", re.I)
    assert [side_effects.findall(code) for code in CODE] == [[], []]


def test_text_the_scripts_write_into_the_page_holds_only_the_known_tags_and_no_address_to_load():
    # Read the sources whole: `//` inside a template is text, not a comment.
    assert [set(re.findall(r"<([A-Za-z][\w-]*)", code)) for code in INLINE] == [set(), TAGS]
    # `url(#name)` points at something in the same drawing, as the chart's fill does; any other `url(` would be fetched.
    # Q96: read wherever no letter stands before it, so `safeUrl(` is another word and `_url(` and `2url(` are not: a class handed to Tailwind's script writes a space as `_`
    # (`classList.add('[background-image:_url(//h/p.gif)]')`), which a word's beginning (`\b`) took for a letter of the word.
    # Q79: nor Q61's other words, which name an address without `url(`: a class handed to Tailwind's script (`classList.add('[background-image:image-set("//h/p.gif"_1x)]')`)
    # and a value of its settings (`backgroundImage: { far: 'image-set("//h/p.gif" 1x)' }`) may each become a rule, and `'@import "//h/x.css"'` is one. Read in `INLINE`, so the
    # cost: no comment may say one of the three either. Not seen: `image(` and `src(` (Q66), as in the stylesheet and the markup.
    assert [re.findall(r"(?i)(?<![A-Za-z])url\((?!#).{0,30}|image-set\(|@import|@font-face", code) for code in INLINE] == [[], []]
    # Q69a: nor does Tailwind's settings script hold a backslash, which spells any of those words so that the line above reads another: `backgroundImage: { hero: 'u\x72l(//h/p.gif)' }`
    # with `class="bg-hero"` loads the picture, and so do `\u0075rl(` and, by number, `u\162l(`. Read in `INLINE`, so the cost: no text, no pattern and no comment of that script
    # may hold one. The page's own script has some in its patterns today and is Q69b's.
    assert "\\" not in INLINE[0]
    # Q97: nor a `(` or a backtick: the settings are data and call nothing, so `fetch('//h/x')`, the same call written with a backtick text and no bracket, and a text decoded when the
    # script runs (`hero: atob('dXJs...')`, `decodeURIComponent('url%28...')`) all stop here; the two tests that count `fetch(` read the page's own script only. Comments are read too.
    # The cost: a value of the settings written with a bracket (`rgb(...)`, `calc(...)`) stops the test until it is allowed on purpose; today's colours are all written with `#`.
    assert "(" not in INLINE[0] and "`" not in INLINE[0]
    # Q98: and one `=`, which is the module export assignment: a second statement that sets something reaches into the build configuration. After
    # `String.prototype.replace = String.prototype.toString;` its `escapeHtml` hands a lead's text on as it came, after `RegExp.prototype.test = value => true;` its `safeUrl` lets every
    # address through (both read, not run in a browser). An arrow and a comparison need the sign too. The cost: a comment or a text of the settings that holds `=` stops the test.
    assert INLINE[0].count("=") == 1
    assert TAILWIND_CONFIG.count("module.exports") == 1 and "tailwind.config" not in PAGE
    # Q69b: nor the page's own script outside its three patterns, each held as it is written: `x['\x73tyle']` and `x.\u0073tyle` spell `style` unread there too. A list of the letters
    # behind the backslash would not do: before a sign with no meaning of its own it stands for that sign, so `'st\yle'` is `style` and `'url\(//h/p.gif)'` is `url(`, with a
    # backslash the patterns use. Read in `INLINE`, comments too. The cost: a new pattern with a backslash, or a change to one of the three, stops the test until `PATTERNS` says so.
    assert "\\" not in re.sub("|".join(map(re.escape, PATTERNS)), "", INLINE[1])
    # Q70: nor does the page reach a prototype but once: `Array.prototype.includes = () => true;` replaces a built-in's method under every line held to the letter (the sync's `catch`
    # would show any 429's `cause`), and so do `[].__proto__`, `Object.getPrototypeOf([])` and `Reflect`. The one `prototype` is `isLead`'s, held by S9b's test. Not seen: the word put
    # together from pieces (`Array['proto' + 'type']`), as Q52a says of its names. The cost: a comment or a text of the page that says one of the words stops the test; a second honest use changes the count on purpose.
    assert SCRIPT.count("prototype") == 1 and not re.search(r"__proto__|PrototypeOf|Reflect", SCRIPT)
    # Q70b: nor do the scripts set a property of a built-in, which names no `prototype`: `console.error = (label, error) => { document.body.innerHTML = error.cause; };` brings an answer's
    # text to the page as markup, `JSON.parse = ...` and `window['fetch'] = ...` change what every held line means. Read: `=` behind a property of a name that begins with a capital (every built-in class, `JSON`, `Math`)
    # or of `console`, `window`, `document`, `globalThis`, `self`; `Object.defineProperty`, `defineProperties` and `Object.assign` by their words. Q70d: `&&=`, `||=` and `??=` are read too, they replace as `=` does. Not seen: `+=` and the other arithmetic signs (they leave a text or a number, never a function)
    # and a built-in behind a name of the script's own (`const c = console; c.error = ...`). The cost: an honest line that sets a property through one of these names (`document.title = ...`, a constant of the script's own, which begins with a capital too),
    # or a comment or text of the page holding the word `assign`, stops the test until it is allowed on purpose; the script sets what it sets through `$('id')` and its own names today.
    assert not any(re.search(r"\b(?:[A-Z]\w*|console|window|document|globalThis|self)\s*(?:\.\s*\w+|\[[^\]]*\])+\s*(?:&&|\|\||\?\?)?=(?![=>])", code) for code in INLINE) and not re.search(r"definePropert|\bassign\b", SCRIPT)
    # Q70c: and the page says `innerHTML` three times, its three writers: the chart's drawing, `setRows` and the skeleton rows (Q24's test holds what the two of the table's body write). A fourth
    # writer stops here, also one by `+=` (`document.body.innerHTML += ...`), which Q70b's line does not read. Not seen: the word in pieces (`x['inner' + 'HTML']`); `outerHTML` and the like are `ASKS`'s.
    # The cost: a comment or a text of the page that says the word stops the test; a fourth honest writer changes the count on purpose.
    assert SCRIPT.count("innerHTML") == 3
    # Q100: and `setRows(` four times, the function's own line and its three calls: a new function that hands `setRows` a text made from an answer writes it into the table's body as
    # markup and says the word above not at all. The three: the row of a failed load, a fixed text (the tests of Q24, Q30, Q33 and Q36 hold where it stands and its beginning, Q109 below holds the text whole), and the two of `renderTable`,
    # the rows, whose fields go through `escapeHtml` and `safeUrl` (S40c's, Q39's and Q43's tests, the two of the `href`), and the row for no match, a fixed text, which Q101 holds below.
    # Q102: and the name itself five times, with its bracket or without, the four and the page's own comment above the function: `.then(setRows)` behind a fetch, written without a
    # thought of markup, writes whatever was answered into the table's body and adds no bracket; so do `const put = setRows;`, `setRows.call(`, `setRows (`, `setRows?.(` and
    # `window['setRows'](`, each a sixth name or a bracket less.
    # Not seen: the name in pieces (`window['set' + 'Rows'](answer)`);
    # the page's comment mended to say the name no longer and a new `.then(setRows)` in the same change, which leaves five; two calls made one and a new caller in the same change, which leaves four.
    # The cost: a comment or a text of the page that says `setRows` stops the test, a second comment that names the function too; an honest fifth caller changes both counts on purpose.
    assert SCRIPT.count("setRows") == 5 and SCRIPT.count("setRows(") == 4
    # Q101: and the row for no match is one backtick text as it stands, with no `${` and no `+` in it: `No matching opportunities for ${$('search-input').value}` is a line written to be
    # helpful, and it writes what was typed or pasted into the search field into the table's body as markup; no older test held the row. The text behind a name (`setRows(none)`) or from
    # a call stops here too, what such a name holds is not read. Not seen: a second row for no match in a branch of its own, which is a fifth `setRows(` and Q100's.
    # The cost: an honest change that brings a value into the row stops the test until the row is allowed on purpose, and the value must then go through `escapeHtml`.
    none = re.search(r"if \(!visible\.length\) \{\n\s*setRows\((.*?)\);\n\s*\} else \{", SCRIPT, re.S).group(1)
    assert re.fullmatch(r"`[^`+]*`", none) and "${" not in none
    # Q109: and the row of a failed load is this one text in single quotes, to the letter, once, the one call of `setRows` that is handed such a text: with
    # `...Start FastAPI and refresh. ' + error.message + '</td></tr>'`, written to show the reason, every test passed (the older ones hold where the call stands, its beginning and, between
    # two `[^;]*`, its words), and an error's message is not the page's own text: for an answer that is not JSON a browser's message can quote a piece of what was answered, which is then
    # markup in the table's body. `setFooter(...)` on the same line of the page writes with `textContent`, so what it gets is text and not markup: left.
    # What `setRows` does with the text before it writes it is Q110's; a writer of the row that goes around `setRows` is Q70c's, `ASKS`'s and Q111's.
    # The cost: an honest change to the row's words or classes stops the test until the text here says so.
    assert SCRIPT.count("""setRows('<tr><td colspan="5" class="px-5 py-14 text-center text-sm font-semibold text-rose-500">Backend unavailable. Start FastAPI and refresh.</td></tr>');""") == 1 == SCRIPT.count("setRows('")


# Q83: a ` //` inside a text of the scripts hides no code
# `CODE` cuts at a ` //` inside a text too: in `const u = ' //'; document['head']...` all that follows the text is code to a browser and is gone
# for the three lines above that read `CODE` (`fetch` only called, the word `style`, the word `head`). So on each line that is cut, what stands
# before the cut is read: its complete texts taken out, no quote sign is left, which means that no text was open where the cut began. Counting
# the signs would not do: in `const u = "'" + ' //'; ...` each stands an even number of times before the cut. For cut lines only: held on every
# line, the rule would stop `escapeHtml`'s pattern `/[&<>'"]/g`, whose quote signs stand outside a text. The cost: such a pattern on a line with a comment stops the test.
# A ` //` in a pattern (`/[ //]/`) is Q87's, a backtick text that runs over a line's end is Q85's, a `/* ... */` comment is Q86's, and code
# behind a comment after a line separator, where a line ends for a browser and not for `COMMENT`, is Q88's: all further down in the test.
TEXT = re.compile(r"""'(?:[^'\\\n]|\\.)*'|"(?:[^"\\\n]|\\.)*"|`(?:[^`\\\n]|\\.)*`""")  # a complete text on one line, in each of the three quote signs


def test_no_comment_cut_from_a_line_of_the_scripts_begins_inside_a_text():
    # Each cut of `COMMENT`, found as `CODE` finds it, with its line up to the `//`. Some of today's have code before the cut, none of them a text.
    befores = [code[code.rfind("\n", 0, cut.end(1)) + 1:cut.end(1)] for code in INLINE for cut in COMMENT.finditer(code)]
    assert any(before.strip() for before in befores) and [before for before in befores if re.search(r"""['"`]""", TEXT.sub("", before))] == []
    # Q87: nor is a pattern open there: in `const p = /[ //]/; const { head } = document;` the cut begins inside the pattern, with no quote sign before it, and takes the code behind
    # it. A pattern is written on one line and begins with a `/`, so before each cut, the complete texts taken out, no `/` is left. The cost: a pattern or a division on a line with
    # a comment stops the test, and so does a second `//` on such a line (`x//y // ...`); the comment then goes on a line of its own. A `/` that goes out with a "text" is Q91's.
    assert [before for before in befores if "/" in TEXT.sub("", before)] == []
    # Q91: nor does a backtick stand before a cut, the line read as it is written: a backtick text can hold code in `${ }`, and `TEXT` takes it for plain text up to the next backtick.
    # In ``const t = `${ "`" + /"[ //]/.source }`; const { head } = document;`` it takes out `` `${ "` `` and `" + /"`, so neither a quote sign nor a `/` is left before the cut, which
    # begins in a pattern. The cost: a backtick text on a line with a comment stops the test; the comment then goes on a line of its own.
    assert [before for before in befores if "`" in before] == []
    # Q92b: a backtick in a script comment can make the quote-removal step treat later comment text as code.
    assert [cut.group(0) for code in INLINE for cut in COMMENT.finditer(code) if "`" in cut.group(0)] == []
    # Q85: nor does a backtick text run over a line's end: after ``const t = `abc`` the line `` // x`; const { head } = document;`` is cut from its first sign, so nothing stands
    # before the cut. On every line of `CODE`, the complete texts taken out, no backtick is left; a line that puts a value in with `${` holds too. The cost: every backtick text is
    # written on one line, and no pattern holds a backtick. A `'` or `"` text that goes on behind a backslash at the line's end is Q89's, the next line.
    assert [line for code in CODE for line in code.split("\n") if "`" in TEXT.sub("", line)] == []
    # Q89: nor does a `'` or `"` text: it goes on over a line's end only behind a backslash, as in `const t = 'abc\` before the line ` //'; const { head } = document;`. So no line
    # ends in one, spaces at the end left out. Read with the comments, which a cut could hide it in: the cost is that no line of the scripts, a comment's too, ends in a backslash.
    assert [line for code in INLINE for line in code.split("\n") if line.rstrip().endswith("\\")] == []
    # Q86: nor do the scripts hold a `/* ... */` comment, which `COMMENT` and `TEXT` do not know. In `/* //*/ const { head } = document;` the cut begins inside it, with no quote sign
    # before it, and takes the code behind the `*/`; and a quote sign inside one opens a text for `TEXT` only: after ``/* ' */ y = `abc'`` the backtick text runs over the line's end
    # unseen. Read with the comments. The cost: the page's scripts are commented with `//` only, and no text, pattern or `//` comment of theirs holds `/*` either.
    assert [code.count("/*") for code in INLINE] == [0, 0]
    # Q88: nor does the page hold a line separator that only a browser sees: for its script a line also ends at U+2028 and at U+2029, for `COMMENT` at a line feed only, so code
    # written behind a `//` comment and one of the two signs would run and be part of the comment for `CODE`. Held on the whole page. A carriage return needs no line here: `read_text`
    # hands it on as a line feed, so the comment ends for `COMMENT` where it does for a browser. The cost: none today; a text of the page that needs one of the signs writes it as an escape.
    assert [PAGE.count(sign) for sign in "\u2028\u2029"] == [0, 0]


# Q52b: what the page's markup asks for by address
# The page without the bodies of its two inline scripts and of its stylesheet; their tags stay, and so does the whole tag of Tailwind's script.
# What the scripts write into the page is Q52a's. Not seen here: an address in an attribute of another name (`ping`, `background`, a `content`).
MARKUP = PAGE
# No word boundary in front, so `imagesrcset`, `formaction` and `xlink:href` are read too; the value with quotes, without, or in single ones.
ADDRESSED = re.compile(r"""(?i)(src|href|srcset|action|poster|data)\s*=\s*("[^"]*"|'[^']*'|[^\s>]*)""")
LOADS = [
    '<link rel="stylesheet" href="./tailwind.css">',
    '<link rel="stylesheet" href="./styles.css">',
    '<script src="./app.js" defer></script>',
]


def addresses(text):
    """(attribute, value) of whatever `text` names by address. A bare `#name` is a place in the page itself and asks for nothing."""
    found = [(name.lower(), value.strip("\"'")) for name, value in ADDRESSED.findall(text)]
    return [(name, value) for name, value in found if not re.fullmatch(r"#[\w-]*", value)]


def test_markup_asks_only_for_local_scripts_and_stylesheets():
    assert addresses(MARKUP) == [("href", "./tailwind.css"), ("href", "./styles.css"), ("src", "./app.js")]
    assert [MARKUP.count(tag) for tag in LOADS] == [1, 1, 1]
    assert all((FRONTEND / name).is_file() for name in ("tailwind.css", "styles.css", "app.js"))
    assert "https://" not in MARKUP


# Q52c: the attributes the script's templates write
# An attribute on a tag of Q52a's list can do what a tag cannot: `ping` on a link asks the network at a click, a handler (`onerror`) runs text as code.
# None of these does, and none begins with `on`. Their values are not held here (the links' `href` is S24's, their `rel` is Q59's).
ATTRIBUTES = {"aria-hidden", "class", "colspan", "href", "rel", "target",  # rows and links
              "fill", "id", "offset", "points", "stop-color", "stop-opacity", "stroke", "stroke-linecap", "stroke-linejoin", "stroke-width", "x1", "x2", "y1", "y2"}  # the chart


def test_tags_the_page_script_writes_carry_only_the_known_attributes_and_no_inline_handler():
    # Inside each tag every `="..."` is dropped and each word left is a name. So a new attribute stops the test until it is put on the list on
    # purpose, and so does one written another way (no value, no quotes, single quotes, a `${...}`): what is left of it is no name of the list.
    insides = re.findall(r"<[A-Za-z][\w-]*([^<>]*)>", CODE[1])
    assert {word for inside in insides for word in re.sub(r'="[^"]*"', "", inside).replace("/", " ").split()} == ATTRIBUTES
    # The list cannot be widened to a handler without this line saying what it is.
    assert not [name for name in ATTRIBUTES if name.lower().startswith("on")]


# Q52d: the tags the page's markup has
# An opening tag: its name as the page spells it, then what stands inside it. Neither holds `<` or `>`, so the reader's tag ends where a browser's does.
TAG = re.compile(r"<([A-Za-z][^\s/<>]*)([^<>]*)>")
# Inside a tag: a name after white space, alone or with its value in double quotes, in single ones or bare. Read this way, a value is never taken for a name.
ATTRIBUTE = re.compile(r"""\s+([^\s"'=<>/]+)(?:\s*=\s*(?:"[^"]*"|'[^']*'|[^\s"'=<>`]+))?""")
MARKUP_TAGS = {  # none of them loads or sends anything without an address, and the addresses are Q52b's
    "html", "head", "meta", "title", "script", "link", "body",
    "a", "article", "aside", "button", "div", "h1", "h2", "header", "input", "label", "main", "nav", "option", "p", "section", "select", "span",
    "table", "tbody", "th", "thead", "tr", "svg", "circle", "path", "rect",
}


def markup_tags():
    """(name, what stands inside) of each opening tag of MARKUP. The reader for this page's way of writing, not an HTML parser: it stops at any other.

    A closing tag has no name here. Comments are not known: `<!` up to the next `>` is skipped like the doctype, and a tag written inside a comment
    is read like any other, because a browser ends a comment in more ways than `-->`.
    """
    tags = TAG.findall(MARKUP)
    rest = re.sub(r"<[!/][^<>]*>", "", TAG.sub("", MARKUP))
    assert "<" not in rest and ">" not in rest, "a `<` or `>` that is no tag's: in a text, in a value or in a comment; the reader cannot tell where that tag ends"
    odd = [f"<{name}{inside}>" for name, inside in tags if not re.fullmatch(rf"(?:{ATTRIBUTE.pattern})*\s*/?", inside)]
    assert not odd, f"what stands inside is not names and values one after the other: {odd}"
    return tags


def test_markup_has_only_the_known_tags_in_the_pages_own_spelling():
    # A tag that is new stops the test until it is put on the list on purpose: the ones that load or send by themselves (`img`, `iframe`, `object`,
    # `embed`, `video`, `form`, `base`) and the ones nobody thought of. A name in capitals is the same tag to a browser and is not on the list.
    assert {name for name, _ in markup_tags()} == MARKUP_TAGS


# Q47: the logo has an accessible name, and dashboard numbers use one locale
def test_sidebar_logo_has_an_image_role_and_stats_fix_their_number_locale():
    logo = next(inside for name, inside in markup_tags() if name == "div" and 'class="sidebar-logo ' in inside)
    logo_attributes = attributes(logo)
    assert logo_attributes.get("role") == "img" and logo_attributes.get("aria-label") == "LeadSense logo"
    stats = re.search(r"function renderStats\(\) \{(.*?)\n        \}", SCRIPT, re.S).group(1)
    assert "Math.round(number).toLocaleString('en-US')" in stats and not re.search(r"\.toLocaleString\(\)", SCRIPT)


# Q60: no inline handler in the markup
def test_no_tag_of_the_markup_carries_an_inline_handler():
    # A handler (`onload`, `onerror`, `onfocus`) runs its text as code, where none of the tests of the scripts reads. The names are what is left
    # inside a tag without the values, so a class or a label may begin with `on`; a handler does in any case, with or without quotes or a value.
    names = [name for _, inside in markup_tags() for name in ATTRIBUTE.findall(inside)]
    assert {"class", "aria-label", "src", "href"} <= set(names) and not [name for name in names if name.lower().startswith("on")]


# Q62: the `meta` tags of the markup
# What stands inside each, whole: no other test holds what the viewport or the colour says, and held whole they need no clause of their own.
METAS = [' charset="UTF-8"', ' name="viewport" content="width=device-width, initial-scale=1.0"', ' name="theme-color" content="#17191c"']


def test_meta_tags_are_the_three_of_today_in_the_head_and_none_has_http_equiv():
    metas = [inside for name, inside in markup_tags() if name.lower() == "meta"]
    head = MARKUP[MARKUP.index("<head>"):MARKUP.index("</head>")]
    assert metas == METAS and [head.count(f"<meta{inside}>") for inside in METAS] == [1, 1, 1]
    # `http-equiv="refresh"` sends the page to another address without a script, and the same attribute can set a content security policy.
    assert not [name for inside in METAS for name in ATTRIBUTE.findall(inside) if name.lower() == "http-equiv"]


# Q63: the attribute names of the markup
# Q52b reads six names for an address; one in an attribute of another name (`background`, `ping`, `manifest`, a `style`) went unseen. None of these
# is such a name, none begins with `on` (Q60 holds that by itself) and `style` is not among them. Which tag carries a name, and its value, are not held.
MARKUP_ATTRIBUTES = {
    "charset", "content", "href", "lang", "name", "rel", "src", "defer",  # local assets and the sidebar's links
    "aria-hidden", "aria-label", "class", "for", "id", "placeholder", "role", "title", "type", "value",
    "cx", "cy", "d", "fill", "height", "preserveAspectRatio", "r", "rx", "stroke", "stroke-linecap", "stroke-linejoin", "stroke-width", "viewBox", "width", "x", "y",  # the drawings
}


def test_markup_carries_only_the_known_attributes_in_the_pages_own_spelling():
    # A name that is new stops the test until it is put on the list on purpose, and so does one in capitals, which is the same name to a browser.
    assert {name for _, inside in markup_tags() for name in ATTRIBUTE.findall(inside)} == MARKUP_ATTRIBUTES


# Q59: a link that opens a lead's page tells that page nothing
def attributes(inside):
    """Name (in small letters) -> value of what stands inside a tag, as `ATTRIBUTE` reads it. Of a name written twice the first counts, as in a browser."""
    pairs = [found.group(0).partition("=") for found in ATTRIBUTE.finditer(inside)]
    return {name.strip().lower(): value.strip().strip("\"'") for name, _, value in reversed(pairs)}


def test_every_tag_with_a_target_opens_a_new_tab_and_says_noopener_noreferrer_and_every_link_the_script_writes_has_one():
    # Both places a tag can stand: the markup, and the text the script writes (its tags as Q52c reads them, which holds that each attribute there
    # is `name="..."`). The address of a lead is outside text: the page it opens gets no way back to this window and is not told where the click came from.
    written = [attributes(inside) for inside in re.findall(r"<[A-Za-z][\w-]*([^<>]*)>", CODE[1])]
    targeted = [tag for tag in [attributes(inside) for _, inside in markup_tags()] + written if "target" in tag]
    assert targeted and all(tag["target"] == "_blank" and {"noopener", "noreferrer"} <= set(tag.get("rel", "").split()) for tag in targeted)
    # A link without a `target` would open the lead's page in this window and need no `rel` at all: the script writes none.
    links = [tag for tag in written if "href" in tag]
    assert links and all("target" in tag for tag in links)


# Q61: the page's own stylesheet loads nothing by address
# Read with its comments, not as `STYLE`. `STYLE` cuts from `/*` to `*/` wherever they stand, and a browser does not when the mark stands in a
# string: `content: "/*"; background: url(//h/p.gif); quotes: "*/"` loads the picture and would be cut out whole. The price: a comment that
# says one of these words stops the test too. The stylesheet has no `url(#name)` of its own today, so none is let through.
SHEET = STYLE_SOURCE


def test_the_pages_own_stylesheet_loads_nothing_by_address():
    # `image-set(` loads from a bare string, without `url(`; `@font-face` is the one place for a `src`. `image()` and `src()` are also refused:
    # the former is specified as an image source, and the latter is a proposed URL function. A backslash can spell any word otherwise.
    assert "--motion-fast" in SHEET and re.findall(r"(?i)url\(|image-set\(|@import|@font-face|\\|(?<![\w-])(?:image|src)\s*\(", SHEET) == []


# Q65: no value of the markup loads by address
# A value can name an address in the stylesheet's way, where Q52b's six attributes do not look: `class="bg-[url(//h/p.gif)]"`, which Tailwind's
# script turns into a rule, or `fill="url(//h/x.svg#p)"` on a shape. `MARKUP` is read as text, so its comment and its visible text count too, and
# one that says `url(` stops the test. Not seen here: a character reference in a value (`url&#40;`, Q68), the body of a `<script>` or `<style>`
# tag that has an attribute (Q67), and `image(`, `src(`, `cross-fade(` (Q66).
def test_no_value_of_the_markup_names_an_address_in_the_stylesheets_way():
    # The drawing is there, so the markup was read. Every `url(` is refused: the markup has no `url(#name)` today (the chart's is in the text the
    # script writes, which is Q52a's). No backslash either: `u\rl(` is `url(` to a browser, and the markup needs none.
    assert 'id="pipeline-chart"' in MARKUP and re.findall(r"(?i)url\(|image-set\(|\\|(?<![\w-])(?:image|src)\s*\(", MARKUP) == []


# Q68: no character reference in the markup
# A browser turns `&#40;`, `&lpar;` or `&#117;` in a value into its character before it reads the value, so `fill="url&#40;//h/x.svg#p)"` is `url(`
# to it and not to Q65. The markup's two `&` of today are held as they are spelled, with the sign after the name: both go on with `=`, which no
# reference does, and a browser reads some old names without their `;`. The cost: a visible text that needs `&amp;` stops the test until it is listed.
def test_the_markup_has_no_character_references():
    assert re.findall(r"&\w*.?", MARKUP) == []


# S11d/S11h: only the API's fixed 429 sentences and fixed 502 sentence may be shown
# Not held here: the same sentence twice in the toast (Q31), and that the route answers with the named sentences (the security tests). That the
# toast takes text and never markup is Q48a's.
def test_sync_shows_only_fixed_api_sentences_and_never_untrusted_error_details():
    from app.api.leads import SYNC_RATE_LIMITED, SYNC_TOO_SOON  # the cooldown's sentence and the rate limit's as the API says them: the page's copies cannot drift away unseen

    # The list is those two sentences in that order (S11h: the rate limit's joined, which got the backend-is-down sentence before), each of the kind that needs no escaping
    # inside the script's quotes and each once in the script; the list is set once and read once, by the catch.
    refusals = [SYNC_TOO_SOON, SYNC_RATE_LIMITED]
    assert all(re.fullmatch(r"[\w .]+", sentence) for sentence in refusals) and re.findall(r"\n\s*const SYNC_REFUSALS = (.*?);", SCRIPT) == ["['" + "', '".join(refusals) + "']"]
    assert len(re.findall(r"\bSYNC_REFUSALS\b", SCRIPT)) == 3 and [SCRIPT.count(sentence) for sentence in refusals] == [1, 1]
    assert re.findall(r"\n\s*const SYNC_PROVIDER_FAILURE = '([^']+)';", SCRIPT) == ["Could not fetch leads from GitHub."]
    sync = SCRIPT[SCRIPT.index("async function forceSync("):SCRIPT.index("$('search-input').addEventListener")]
    # Only 429 and 502 bodies are read, in the time-limited work; a malformed or unlisted detail falls back to the generic page message.
    assert "const allowedDetails = response.status === 429 ? SYNC_REFUSALS : response.status === 502 ? [SYNC_PROVIDER_FAILURE] : [];" in sync
    assert "const body = allowedDetails.length ? await response.json().catch(() => ({})) : {};" in sync
    assert "const detail = body?.detail;" in sync and "cause: allowedDetails.includes(detail) ? detail : null" in sync
    assert sync.count("response.json().catch(() => ({}))") == 1
    # The one way to the page: only one of the fixed sentences, else the page's own sentence. Error text and other response details never reach the toast.
    assert "} catch (error) { console.error('Sync error:', error); showToast([...SYNC_REFUSALS, SYNC_PROVIDER_FAILURE].includes(error.cause) ? error.cause : 'Sync failed. Check that the backend is running.'); }" in sync
    assert sync.count("showToast(") == 3 and sync.count("error.cause") == 2 and sync.count("error.message") == 0 and SCRIPT.count(".detail") == 1


def test_sync_feedback_uses_allowlisted_details_and_requires_a_successful_reload():
    node = shutil.which("node")
    if node is None:
        pytest.skip("Node.js is required for the dashboard runtime check")
    harness = r"""
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const source = fs.readFileSync(0, 'utf8');
const start = source.indexOf('async function forceSync(');
const end = source.indexOf("$('search-input').addEventListener");
assert(start >= 0 && end > start);
const syncFunction = source.slice(start, end);
const loadStart = source.indexOf('async function loadLeads(');
const loadEnd = source.indexOf('// Q26:', loadStart);
assert(loadStart >= 0 && loadEnd > loadStart);
const loadFunction = source.slice(loadStart, loadEnd);

async function run({ status = 200, ok = true, detail, reload = true } = {}) {
    const feedback = [];
    let jsonCalls = 0;
    const span = { textContent: '' };
    const classes = new Set();
    const button = {
        classList: { add: (name) => classes.add(name), remove: (name) => classes.delete(name) },
        querySelector: () => span,
        disabled: false
    };
    const context = {
        $: () => button,
        clearTimeout: () => {},
        setTimeout: () => 1,
        withTimeLimit: async (_ms, work) => work({}),
        fetch: async () => ({
            ok,
            status,
            json: async () => {
                jsonCalls += 1;
                return ok ? [{ id: 1 }] : { detail };
            }
        }),
        loadLeads: async (showError) => {
            assert.equal(showError, false);
            return reload;
        },
        showToast: (message) => feedback.push(message),
        showSynced: () => feedback.push('synced'),
        SYNC_LIMIT_MS: 20000,
        API_BASE: 'http://127.0.0.1:8000',
        SYNC_REFUSALS: ['Sync was started a moment ago. Try again shortly.', 'GitHub rate limit reached. Try again later.'],
        SYNC_PROVIDER_FAILURE: 'Could not fetch leads from GitHub.',
        syncedTimer: null,
        console: { error: () => {} }
    };
    await vm.runInNewContext(`${syncFunction}; forceSync();`, context);
    return { feedback, jsonCalls, classes, button, span };
}

async function runLoad({ fails = false, everLoaded = false, shownLoad = 0 } = {}) {
    const elements = {
        'refresh-button': { classList: { toggle: () => {} } },
        'last-updated': { textContent: '' }
    };
    const context = {
        firstLoad: false,
        loadsStarted: 0,
        loadsOut: 0,
        shownLoad,
        everLoaded,
        skeletonShown: false,
        LOAD_LIMIT_MS: 10000,
        trackLoad: (change) => { context.loadsOut += change; },
        $: (id) => elements[id] || { textContent: '' },
        withTimeLimit: async (_ms, work) => work({}),
        fetchLeads: async () => {
            if (fails) throw new Error('test failure');
            return { leads: [], capped: false };
        },
        showSkeleton: () => {},
        renderStats: () => {},
        renderChart: () => {},
        applyFilters: () => {},
        setRows: () => {},
        setFooter: () => {},
        showToast: () => {},
        console: { error: () => {} }
    };
    const result = await vm.runInNewContext(`${loadFunction}; loadLeads(false);`, context);
    assert.equal(context.loadsOut, 0);
    return result;
}

(async () => {
    assert.equal(await runLoad(), true);
    assert.equal(await runLoad({ fails: true }), false);
    assert.equal(await runLoad({ fails: true, everLoaded: true, shownLoad: 2 }), true);

    let result = await run({ status: 429, ok: false, detail: 'GitHub rate limit reached. Try again later.' });
    assert.deepEqual(result.feedback, ['GitHub rate limit reached. Try again later.']);
    assert.equal(result.jsonCalls, 1);

    result = await run({ status: 429, ok: false, detail: ['GitHub rate limit reached. Try again later.'] });
    assert.deepEqual(result.feedback, ['Sync failed. Check that the backend is running.']);

    result = await run({
        status: 429,
        ok: false,
        detail: { toString: () => 'GitHub rate limit reached. Try again later.' }
    });
    assert.deepEqual(result.feedback, ['Sync failed. Check that the backend is running.']);

    result = await run({ status: 502, ok: false, detail: 'Could not fetch leads from GitHub.' });
    assert.deepEqual(result.feedback, ['Could not fetch leads from GitHub.']);

    result = await run({ status: 502, ok: false, detail: 'private upstream response' });
    assert.deepEqual(result.feedback, ['Sync failed. Check that the backend is running.']);

    result = await run({ status: 403, ok: false, detail: 'private authorization response' });
    assert.deepEqual(result.feedback, ['Sync failed. Check that the backend is running.']);
    assert.equal(result.jsonCalls, 0);

    result = await run({ reload: false });
    assert.deepEqual(result.feedback, ['Sync completed, but leads could not be refreshed.']);
    assert.equal(result.classes.has('synced'), false);
    assert.equal(result.button.disabled, false);

    result = await run();
    assert.deepEqual(result.feedback, ['1 new opportunity added.', 'synced']);
    assert.equal(result.button.disabled, false);
})().catch((error) => {
    console.error(error);
    process.exitCode = 1;
});
"""
    result = subprocess.run([node, "-e", harness], input=SCRIPT.encode("utf-8"), capture_output=True, check=False)
    assert result.returncode == 0, result.stderr.decode("utf-8", errors="replace")


# Q67: the script and style tags of the whole page
# Every other reader finds the scripts and the stylesheet by the bare tags only: `INLINE` and `CODE` by `<script>`, `SHEET` and `STYLE` by
# `<style>`, and `MARKUP` cuts the bodies of bare pairs. A tag written any other way (`<script id="x">`, `<style media="all">`, `<script >`,
# `<SCRIPT>`) has a body that none of them reads, and all that Q52a and Q61 forbid could stand in it. So each tag is held as it is written,
# from its `<` to the next `>`, in any case.
BLOCK = re.compile(r"(?i)<(/?)(?:script|style)[^>]*>")


def test_dashboard_has_one_external_script_and_no_inline_code_tags():
    opening, closing = ([found.group(0) for found in BLOCK.finditer(PAGE) if found.group(1) == slash] for slash in ("", "/"))
    assert opening == ['<script src="./app.js" defer>']
    assert closing == ["</script>"]
    assert not BLOCK.findall(CODE[1]) and not BLOCK.findall(CODE[0])


def test_dashboard_has_no_remote_assets_or_inline_style_or_script():
    assert not re.search(r'<script(?:\s[^>]*)?>\s*[^<]', PAGE)
    assert "<style>" not in PAGE and "https://" not in PAGE
    assert addresses(PAGE) == [("href", "./tailwind.css"), ("href", "./styles.css"), ("src", "./app.js")]


def test_tailwind_is_prebuilt_for_local_use():
    assert ".flex" in TAILWIND_CSS
    assert ".md\\:flex-row" in TAILWIND_CSS
    assert ".bg-ink" in TAILWIND_CSS


# Q78: the page's script does not reach the `<style>` element by its place
# The text of that element is a sheet too: `document.head.lastElementChild.textContent = '@import ...'` gives it a rule and says none of Q52a's
# names, nor the word `style`. How the script reaches an element today: `$` (its one `getElementById`) by an id of the markup,
# `button.querySelector('span')` twice for the sync button's label, and `document.documentElement` twice, which only `getComputedStyle` reads.
# It has no `querySelectorAll`, no `getElementsBy...`, no `cloneNode`, no `importNode` and no `.head`; Tailwind's settings reach nothing.
# Q82: nor does it walk from an element to its neighbours, as `document.documentElement.firstElementChild.lastElementChild` and
# `document.body.previousElementSibling.lastElementChild` do from elements every script holds. The thirteen names of that walk are in `REACHES`:
# the first and the last child and the sibling before and after (each with `Element` and without), `children`, `childNodes`, `parentNode`,
# `parentElement`, `closest`. `children` and `closest` as whole words: `grandchildren`, `replaceChildren` and `closestScore` are other words.
# The cost: no text and no comment of the scripts may say one of the two.
# Seen here, in comments too: `.head` behind anything (`button.ownerDocument.head`), any other `querySelector`, a list of elements, a copy of one,
# and each name of the walk, behind a dot or not (`x['parentNode']`). `head` not behind a dot (`document['head']`) is Q81's, in Q52a's first test.
# Q84: nor does it find an element by its number, by a path or by a point, which needs none of those names: `document.all[9]`, a tree walker
# (`document.createTreeWalker(...)`, then `nextNode()` and `currentNode`), `document.evaluate('/html/*[1]/*[last()]', ...)`. Eight more names in
# `REACHES`: `all` behind a dot or as the text that opens a bracket (`document['all']`; the comments say the plain word, so that one stays free),
# `createTreeWalker`, `createNodeIterator`, `nextNode`, `currentNode`, `evaluate` as a whole word (`evaluated` is another), `elementFromPoint` and
# `elementsFromPoint`. The cost: no text and no comment of the scripts may say `evaluate`, nor `.all`.
# `all` neither right behind a dot nor as a bracket's text (`const { all } = document`, `Reflect.get(document, 'all')`, a comment between the dot and
# the word) is Q93's, in Q52a's first test, as `head` is Q81's.
# Q94: nor does it make a range, which needs no name of a walk and no number: `range.selectNode(document.scripts[0])` holds the head as its
# `startContainer`, and `setStart` with `deleteContents` then deletes the `<style>` element by its place. Three more names in `REACHES`: `createRange`,
# `Range` with its capital (`new Range()`) and `getSelection`, which hands out a range too.
# Q95: `Range` without the word's ends, so inside a longer name too: `document.caretRangeFromPoint(0, 0)` gives a range from a point, `getRangeAt`
# one from a selection reached another way, and `StaticRange` is one. The cost: no name, no text and no comment of the scripts may hold `Range`
# (`dateRange`, `inRange`), nor say `getSelection`; `range` in small letters and `arrangeRows` stay free.
# Not seen: a name put together from pieces (`x['first' + 'Child']`, `'a' + 'll'`), and a loop over `document`'s properties.
REACHES = re.compile(r"getElementsBy|cloneNode|importNode|\.\s*head\b"
                     r"|(?:first|last)(?:Element)?Child|(?:previous|next)(?:Element)?Sibling|\bchildren\b|childNodes|parentNode|parentElement|\bclosest\b"
                     r"""|\.\s*all\b|\[\s*['"`]all\b|createTreeWalker|createNodeIterator|nextNode|currentNode|\bevaluate\b|elements?FromPoint"""
                     r"|createRange|Range|getSelection")


def test_scripts_reach_by_a_selector_only_the_sync_buttons_label_and_name_no_head_no_list_of_elements_and_no_copy_of_one():
    # Each `querySelector` with what stands before it and the eight characters behind: a third one, another argument, `querySelectorAll` and
    # the name handed on without a call all read otherwise.
    assert [re.findall(r"[\w.]*querySelector.{0,8}", code) for code in INLINE] == [[], ["button.querySelector('span')"] * 2]
    assert [REACHES.findall(code) for code in INLINE] == [[], []]

