"""Everything that is text can be read, in all themes and both modes:  python3 tests/test_palettes.py"""
import importlib.util
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]


def load(path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


make, palettes, styles = load(ROOT / "tools/make_palettes.py"), load(ROOT / "nagomi/palettes.py"), load(ROOT / "nagomi/styles.py")
wrong, least = [], {}


def see(what, theme, text, ground, need):
    value = make.contrast(text, ground)
    least[what] = min(least.get(what, 99), value)
    if value < need:
        wrong.append(f"{theme}: {what} has {value:.2f}, needs {need}")


for theme, sides in palettes.THEMES.items():
    for dark in 0, 1:
        name, c = f"{theme} {'dark' if dark else 'light'}", dict(zip(palettes.NAMES, sides[dark].split(), strict=True))
        hover, on, accent = sides[2 + dark].split()
        for ground in c["CANVAS"], c["CANVAS_ELEVATED"], hover:
            see("text", name, c["FG"], ground, 7)
            for state in "STATE_NEW", "STATE_LEARN", "STATE_REVIEW", "FG_LINK":
                see(state, name, c[state], ground, 4.45)
        for ground in c["CANVAS"], c["CANVAS_ELEVATED"]:
            see("soft text", name, c["FG_SUBTLE"], ground, 4.45)
        see("text on the study button", name, on, accent, 4.5)
        see("white on Anki's main buttons", name, "#ffffff", c["BUTTON_PRIMARY_BG"], 4.5)
        alpha, row = float(re.search(r"([\d.]+)\)$", c["SELECTED_BG"])[1]), c["CANVAS_CODE"]
        for _ in range(3):
            row = make.mix(row, accent, alpha)
        see("a chosen card in the list", name, c["FG"], row, 5)
        for value in c.values():
            assert re.fullmatch(r"#[0-9a-f]{6}|rgba\(\d+,\d+,\d+,[\d.]+\)", value), (name, value)

for design in styles.DESIGNS:
    assert sum(t.startswith(design + "/") for t in palettes.THEMES) == 5, design
    for kind, css in styles.pages(design).items():
        assert css.count("{") == css.count("}"), (design, kind)
        used = set(re.findall(r"var\(--([a-z-]+)\)", css))
        known = {n.lower().replace("_", "-") for n in palettes.NAMES} | {"n-hover", "n-on", "n-tint", "border-radius-large", "transition"}
        assert used <= known, (design, kind, used - known)

for what, value in least.items():
    print(f"{what:32} at least {value:.2f}")
print(*wrong, sep="\n")
print(len(palettes.THEMES), "themes,", len(wrong), "problems")
sys.exit(bool(wrong))
