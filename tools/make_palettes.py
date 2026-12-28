#!/usr/bin/env python3
"""Makes nagomi/palettes.py: every colour of every theme, worked out once so that Anki never has to.

A theme gives a few colours for light and dark. The rest follows from them, and every colour that is read as text is
moved until it stands out enough from what it is on. Run it after changing a theme:  python3 tools/make_palettes.py
"""
import math
import pathlib

OUT = pathlib.Path(__file__).resolve().parents[1] / "nagomi" / "palettes.py"


# ---- Colour arithmetic (OKLCH, in which equal steps look equal) ----

def rgb(h):
    h = h.lstrip("#")
    return [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]


def linear(c):
    return c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4


def gamma(c):
    return 12.92 * c if c <= .0031308 else 1.055 * c ** (1 / 2.4) - .055


def to_lch(h):
    r, g, b = map(linear, rgb(h))
    l, m, s = (x ** (1 / 3) for x in (.4122214708 * r + .5363325363 * g + .0514459929 * b,
                                      .2119034982 * r + .6806995451 * g + .1073969566 * b,
                                      .0883024619 * r + .2817188376 * g + .6299787005 * b))
    L = .2104542553 * l + .793617785 * m - .0040720468 * s
    A = 1.9779984951 * l - 2.428592205 * m + .4505937099 * s
    B = .0259040371 * l + .7827717662 * m - .808675766 * s
    return L, math.hypot(A, B), math.degrees(math.atan2(B, A)) % 360


def raw(L, C, H):
    a, b = C * math.cos(math.radians(H)), C * math.sin(math.radians(H))
    l, m, s = (x ** 3 for x in (L + .3963377774 * a + .2158037573 * b, L - .1055613458 * a - .0638541728 * b,
                                L - .0894841775 * a - 1.291485548 * b))
    return (4.0767416621 * l - 3.3077115913 * m + .2309699292 * s, -1.2684380046 * l + 2.6097574011 * m - .3413193965 * s,
            -.0041960863 * l - .7034186147 * m + 1.707614701 * s)


def lch(L, C, H):
    """The colour, with less chroma where a screen cannot show it."""
    L = min(max(L, 0), 1)
    while C > 0 and not all(-.0005 <= c <= 1.0005 for c in raw(L, C, H)):
        C -= .002
    return "#" + "".join(f"{round(255 * gamma(min(max(c, 0), 1))):02x}" for c in raw(L, max(C, 0), H))


def mix(a, b, share):
    """share of b in a, as light mixes."""
    return "#" + "".join(f"{round(255 * (x + (y - x) * share)):02x}" for x, y in zip(rgb(a), rgb(b)))


def contrast(a, b):
    x, y = sorted((sum(w * linear(c) for w, c in zip((.2126, .7152, .0722), rgb(h))) for h in (a, b)), reverse=True)
    return (x + .05) / (y + .05)


def readable(colour, grounds, least):
    """The colour, darker or lighter until it can be read on all of them."""
    L, C, H = to_lch(colour)
    down = to_lch(grounds[0])[0] > .6
    while min(contrast(colour, g) for g in grounds) < least and 0 < L < 1:
        L += -.005 if down else .005
        colour = lch(L, C, H)
    return colour


def clear(h, alpha):
    r, g, b = (round(255 * c) for c in rgb(h))
    return f"rgba({r}, {g}, {b}, {alpha})"


# ---- Themes: canvas, raised, fg, soft text, line, accent, new, learn, review ----

def own(hue, tint, accent, chroma=.13, deep=.19, paper=.975, states=(250, 28, 150)):
    """A theme of its own: a tinted grey, an accent of another hue, and three states that lean towards the tint."""
    light = [lch(paper, tint, hue), lch(min(paper + .02, 1), tint * .35, hue), lch(.27, tint * 1.6 + .008, hue), lch(.5, tint * 1.6 + .01, hue),
             lch(paper - .075, tint * 1.5, hue), lch(.52, chroma, accent)] + [lch(.52, .13, h) for h in states]
    dark = [lch(deep, tint * 1.3 + .003, hue), lch(deep + .045, tint * 1.5 + .004, hue), lch(.93, tint * .8, hue), lch(.71, tint * 1.6 + .006, hue),
            lch(deep + .1, tint * 1.7 + .005, hue), lch(.77, chroma * .85, accent)] + [lch(.77, .105, h) for h in states]
    return " ".join(light), " ".join(dark)


THEMES = {
    "sheet": {
        "Catppuccin": ("#eff1f5 #ffffff #4c4f69 #6c6f85 #dce0e8 #8839ef #1e66f5 #d20f39 #40a02b",
                       "#1e1e2e #29293c #cdd6f4 #a6adc8 #3a3b50 #cba6f7 #89b4fa #f38ba8 #a6e3a1"),
        "Cloud": own(255, .006, 255, .15),
        "Matcha": own(130, .013, 140, .11),
        "Sakura": own(5, .012, 5, .14),
        "Lagoon": own(215, .012, 200, .1, deep=.2),
    },
    "line": {
        "Ink": ("#ffffff #ffffff #171717 #6b6b6b #e4e4e4 #171717 #1f5fd0 #c0392b #1c7c3c",
                "#121212 #1b1b1b #ededed #9c9c9c #2c2c2c #ededed #8ab4f8 #f28b82 #81c995"),
        "Nord": ("#eceff4 #f8f9fb #2e3440 #5b667a #d8dee9 #5e81ac #5e81ac #bf616a #5d7f45",
                 "#2e3440 #3b4252 #eceff4 #aeb8ca #434c5e #88c0d0 #81a1c1 #d98a92 #a3be8c"),
        "Clay": own(55, .008, 40, .13),
        "Moss": own(115, .01, 125, .1),
        "Plum": own(320, .009, 335, .13),
    },
    "dense": {
        "Graphite": own(260, .003, 255, .14, deep=.2),
        "Tokyo Night": ("#e6e7ed #f3f4f8 #343b58 #5a607c #d0d3e0 #2959aa #2959aa #b4324c #33635c",
                        "#1a1b26 #24283b #c0caf5 #9aa5ce #343a55 #7aa2f7 #7dcfff #f7768e #9ece6a"),
        "Gruvbox": ("#fbf1c7 #fdf6d9 #3c3836 #665c54 #e6d8ad #af3a03 #076678 #9d0006 #79740e",
                    "#282828 #32302f #ebdbb2 #bdae93 #45403d #fe8019 #83a598 #fb4934 #b8bb26"),
        "Solarized": ("#fdf6e3 #fffbf0 #46565c #657b83 #e8e1cc #268bd2 #268bd2 #dc322f #6c7a00",
                      "#002b36 #073642 #c3cfcf #93a1a1 #17454f #2aa198 #4aa3df #e8615e #9fb000"),
        "Phosphor": own(150, .006, 150, .14, deep=.17),
    },
    "paper": {
        "Sumi": ("#f7f5f0 #fdfcf9 #22201d #6a655c #dcd7cb #b5342a #2a5a8c #b5342a #4b6b2f",
                 "#1b1a18 #262422 #ece7dc #a8a196 #3a3733 #e8776a #8fb4d9 #e8776a #a9c285"),
        "Indigo": ("#f3f5f7 #fcfdfe #1c2a3e #586679 #d3dae3 #1f4e8c #1f4e8c #a83a3a #3b6d4c",
                   "#141b27 #1d2634 #e3e8ef #9caabd #2e3a4c #8db3e6 #8db3e6 #e58f8f #93c4a3"),
        "Manuscript": ("#fffdf8 #ffffff #2b2320 #75655d #ecd5c6 #a5502c #35618a #a5502c #55702f",
                       "#211b18 #2c2521 #f0e6df #b3a297 #4a3a31 #e59a75 #9dbddb #e59a75 #b0c48b"),
        "Celadon": own(170, .012, 175, .085, paper=.97),
        "Dusk": own(290, .012, 285, .12, paper=.965, deep=.21),
    },
    "tiles": {
        "Rosé Pine": ("#faf4ed #fffaf3 #464261 #6e6a86 #ebdfd8 #907aa9 #286983 #b4637a #a8660a",
                      "#191724 #26233a #e0def4 #a8a3c4 #353148 #c4a7e7 #9ccfd8 #eb6f92 #f6c177"),
        "Everforest": ("#fdf6e3 #fffbef #4b585f #6c7a7e #e8e2cc #8da101 #3a94c5 #d6403d #6f8300",
                       "#2d353b #343f44 #d3c6aa #a5ada0 #475258 #a7c080 #7fbbb3 #e67e80 #a7c080"),
        "Dracula": ("#f6f6fb #ffffff #282a36 #5b6078 #dedfeb #7c4fd0 #1b7fa3 #c93a5a #1d8a3c",
                    "#282a36 #343746 #f8f8f2 #aeb3cc #44475a #bd93f9 #8be9fd #ff6e6e #50fa7b"),
        "Ramune": own(220, .012, 235, .13, states=(235, 10, 165)),
        "Yuzu": own(95, .016, 75, .12, states=(245, 32, 135)),
    },
}


def theme(seeds, dark):
    canvas, raised, fg, soft, line, accent, new, learn, review = seeds.split()
    grounds = [canvas, raised]
    hover = mix(raised if raised != canvas else canvas, fg, .055 if not dark else .075)
    fg, soft = readable(fg, grounds + [hover], 7), readable(soft, grounds, 4.5)
    new, learn, review = (readable(c, grounds + [hover], 4.5) for c in (new, learn, review))
    link = readable(accent, grounds + [hover], 4.5)
    # Text on the main button is white or nearly black, whichever is easier to read there.
    on = max("#ffffff", mix(canvas if dark else fg, "#000000", .35), key=lambda c: contrast(c, link))
    # Anki itself always writes white on its main buttons.
    main = readable(link, ["#ffffff"], 4.6) if contrast(link, "#ffffff") < 4.6 else link
    faint, disabled = mix(canvas, soft, .55), mix(canvas, soft, .72)
    edge, strong = mix(line, soft, .3), mix(line, soft, .75)
    code = mix(canvas, "#000000", .16) if dark else raised
    button = mix(raised, fg, .045) if dark else raised
    # Anki's list of cards paints a chosen row three times over itself. Together it may only be so strong.
    strength = next(x / 100 for x in range(45, 5, -1) if contrast(mix(code, link, x / 100), fg) >= 5.5)
    chosen = round(1 - (1 - strength) ** (1 / 3), 3)
    amber, yellow = ("#f2b56b", "#f0d77b") if dark else ("#b86a00", "#8f7400")
    flags = ("#ff7b72 #ffa94d #69c779 #6ea8fe #ee8bdc #4fc9bd #b794f6" if dark else "#dc3838 #d97706 #2b9348 #2f6fde #c93fb0 #128c82 #8748d8").split()
    colours = {
        "FG": fg, "FG_SUBTLE": soft, "FG_DISABLED": disabled, "FG_FAINT": faint, "FG_LINK": link,
        "CANVAS": canvas, "CANVAS_ELEVATED": raised, "CANVAS_INSET": code if dark else raised, "CANVAS_OVERLAY": raised, "CANVAS_CODE": code,
        "CANVAS_GLASS": clear(raised, .4), "BORDER": edge, "BORDER_SUBTLE": line, "BORDER_STRONG": strong, "BORDER_FOCUS": link,
        "BUTTON_BG": button, "BUTTON_GRADIENT_START": mix(button, fg, .05), "BUTTON_GRADIENT_END": mix(button, fg, .05),
        "BUTTON_HOVER_BORDER": edge, "BUTTON_DISABLED": clear(line, .5), "BUTTON_PRIMARY_BG": main,
        "BUTTON_PRIMARY_GRADIENT_START": mix(main, "#000000", .1), "BUTTON_PRIMARY_GRADIENT_END": mix(main, "#000000", .1), "BUTTON_PRIMARY_DISABLED": mix(main, canvas, .5),
        "SCROLLBAR_BG": mix(line, soft, .15), "SCROLLBAR_BG_HOVER": mix(line, soft, .45), "SCROLLBAR_BG_ACTIVE": mix(line, soft, .7),
        "SHADOW": mix(canvas, "#000000", .3) if dark else mix(line, soft, .25), "SHADOW_INSET": mix(canvas, "#000000", .35) if dark else soft,
        "SHADOW_SUBTLE": line if dark else soft, "SHADOW_FOCUS": link, "ACCENT_CARD": new, "ACCENT_NOTE": review, "ACCENT_DANGER": learn,
        **{f"FLAG_{i + 1}": c for i, c in enumerate(flags)},
        "STATE_NEW": new, "STATE_LEARN": learn, "STATE_REVIEW": review, "STATE_BURIED": amber, "STATE_SUSPENDED": yellow, "STATE_MARKED": flags[6],
        "HIGHLIGHT_BG": clear(link, .32), "HIGHLIGHT_FG": fg, "SELECTED_BG": clear(link, chosen), "SELECTED_FG": fg,
    }
    return colours, {"hover": hover, "on": on, "accent": link}


def main():
    names, made, extra = None, {}, {}
    for design, themes in THEMES.items():
        for name, (light, dark) in themes.items():
            key = f"{design}/{name}"
            both = [theme(light, False), theme(dark, True)]
            names = names or list(both[0][0])
            made[key] = [" ".join(c[n].replace(", ", ",") for n in names) for c, _ in both]
            extra[key] = [" ".join((e["hover"], e["on"], e["accent"])) for _, e in both]
    lines = ['"""Made by tools/make_palettes.py. Change the themes there, not here."""', f"NAMES = {' '.join(names)!r}.split()", "",
             "# design/theme: the colours for light and for dark, in the order of the names,",
             "# then for both: what is under the pointer, text on the main button, the accent."]
    lines.append("THEMES = {")
    for key in made:
        lines += [f"    {key!r}: (", *(f"        {t!r}," for t in made[key] + extra[key]), "    ),"]
    lines.append("}")
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(len(made), "themes,", len(names), "colours each")


if __name__ == "__main__":
    main()
