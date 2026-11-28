"""Text checks on the dashboard page; nothing here runs a browser.

S24: only http(s) links (behaviour was checked in Node). Q22: motion rules of the page's own <style> block.
Q23: lead rows get their entrance class only on renders that bring fresh rows.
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
