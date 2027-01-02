"""Nagomi: five clean designs for Anki, each with five themes in light and dark.

How it stays fast and out of the way:
- Anki's own colour table is changed once. Anki's windows and the add-ons that ask Anki for its colours follow by themselves.
- Pages get one short text that is ready beforehand. Nothing is read from the disk or the network when a page opens.
- No code of Anki is replaced, no page is rebuilt, and cards keep the look of their note type.
"""
import json

from aqt import colors, gui_hooks, mw, props
from aqt.browser.previewer import Previewer
from aqt.clayout import CardLayout
from aqt.deckbrowser import DeckBrowser, DeckBrowserBottomBar
from aqt.overview import Overview, OverviewBottomBar
from aqt.reviewer import Reviewer, ReviewerBottomBar
from aqt.theme import theme_manager
from aqt.toolbar import BottomToolbar, TopToolbar

from . import palettes, styles

KINDS = {TopToolbar: "toolbar", DeckBrowser: "decks", Overview: "overview", DeckBrowserBottomBar: "bottom",
         OverviewBottomBar: "bottom", BottomToolbar: "bottom", ReviewerBottomBar: "answer"}
DEFAULTS = {"design": "sheet", "theme": "sheet/Catppuccin", "font": "", "size": 15, "motion": True}

settings = {}
heads = {}  # what goes into the head of each kind of page
inject = ""  # the same for the pages that build themselves


def colours(theme, dark):
    return dict(zip(palettes.NAMES, palettes.THEMES[theme][dark].split()))


# Anki's newer pages are made with Bootstrap, which has names of its own for some of the colours.
BOOTSTRAP = {"body-bg": "CANVAS", "body-color": "FG", "emphasis-color": "FG", "secondary-color": "FG_SUBTLE", "tertiary-color": "FG_DISABLED",
             "secondary-bg": "CANVAS_ELEVATED", "tertiary-bg": "CANVAS_ELEVATED", "border-color": "BORDER_SUBTLE", "primary": "FG_LINK",
             "link-color": "FG_LINK", "link-hover-color": "FG_LINK"}


def variables(theme, dark):
    """The colours as the pages of Anki call them, and three of our own."""
    table, (hover, on, accent) = colours(theme, dark), palettes.THEMES[theme][2 + dark].split()
    named = "".join(f"--{name.lower().replace('_', '-')}:{value};" for name, value in table.items())
    for name, ours in BOOTSTRAP.items():
        value = table[ours]
        named += f"--bs-{name}:{value};--bs-{name}-rgb:{int(value[1:3], 16)},{int(value[3:5], 16)},{int(value[5:], 16)};"
    tint = f"color-mix(in srgb,{accent} {20 if dark else 14}%,{table['CANVAS_ELEVATED']})"
    return f"{named}--n-hover:{hover};--n-on:{on};--n-tint:{tint};accent-color:{accent};color-scheme:{'dark' if dark else 'light'}"


def quoted(font):
    return '"' + font.replace("\\", "").replace('"', "") + '",sans-serif'


def prepare(chosen):
    """Writes the texts for the pages. This is all the work there is, and it is done once."""
    global inject
    settings.clear()
    settings.update(DEFAULTS, **{k: v for k, v in (chosen or {}).items() if k in DEFAULTS})
    if settings["design"] not in styles.DESIGNS:
        settings["design"] = DEFAULTS["design"]
    if settings["theme"] not in palettes.THEMES:
        settings["theme"] = next(t for t in palettes.THEMES if t.startswith(settings["design"] + "/"))
    theme, (small, medium, large) = settings["theme"], styles.DESIGNS[settings["design"]][2]
    speed = (120, 200, 300) if settings["motion"] else (0, 0, 0)
    size = min(max(int(settings["size"] or 15), 9), 32)
    shape = (f"--border-radius:{small}px;--border-radius-medium:{medium}px;--border-radius-large:{large}px;"
             f"--transition:{speed[0]}ms;--transition-medium:{speed[1]}ms;--transition-slow:{speed[2]}ms;")
    # Whoever has told Anki to reduce motion gets none.
    still = "body.reduce-motion{--transition:0ms;--transition-medium:0ms;--transition-slow:0ms}"
    cards = f"{styles.BARS}{still}:root:root{{{shape}{variables(theme, 0)}}}:root:root.night-mode{{{shape}{variables(theme, 1)}}}"
    everywhere = (f"{cards}:root:root{{--font-size:{size}px}}"
                  ":root:root .form-check-input:checked{background-color:var(--button-primary-bg);border-color:var(--button-primary-bg)}")
    if settings["font"]:
        everywhere += f"html:root,:root button{{font-family:{quoted(settings['font'])}}}"
    pages = styles.pages(settings["design"])
    heads.clear()
    heads[None] = f"<style id=nagomi>{everywhere}</style>"
    # Cards bring their own typeface and size. The mark is no class, so that the scripts of a card never find it.
    heads["card"] = f"<style id=nagomi data-only-colours>{cards}</style>"
    for kind, css in pages.items():
        heads[kind] = f"{heads[None]}<style id=nagomi-page data-kind={kind}>{css}</style>"
    inject = f"""(()=>{{if(!document.head)return;const all={json.dumps(everywhere)},cards={json.dumps(cards)},pages={json.dumps(pages)};
let s=document.getElementById("nagomi");if(!s){{s=document.createElement("style");s.id="nagomi";document.head.append(s)}}
s.textContent="onlyColours" in s.dataset?cards:all;
const p=document.getElementById("nagomi-page");if(p)p.textContent=pages[p.dataset.kind]}})()"""
    # Anki draws its windows from these tables.
    for dark, mode in enumerate(("light", "dark")):
        for name, value in colours(theme, dark).items():
            if hasattr(colors, name):
                getattr(colors, name)[mode] = value.replace(",", ", ")
        for name, value in (("BORDER_RADIUS", small), ("BORDER_RADIUS_MEDIUM", medium), ("BORDER_RADIUS_LARGE", min(large, 16))):
            getattr(props, name)[mode] = f"{value}px"


def restyle():
    """Has Anki draw its windows again, with the colours that are in the tables now."""
    theme_manager.night_mode = theme_manager.night_mode  # also tells the old statistics
    for step in "_apply_palette", "_apply_style":
        # Names that a later Anki may change. Then its windows keep their colours until the mode is switched, and all else works.
        getattr(theme_manager, step, lambda _: None)(mw.app)
    gui_hooks.theme_did_change()


def change(chosen):
    """Another look while Anki is open. The pages stay where they are."""
    from aqt.webview import AnkiWebView
    prepare(chosen)
    restyle()
    for widget in mw.app.allWidgets():
        if isinstance(widget, AnkiWebView):
            widget.eval(inject)
    mw.toolbar.web.adjustHeightToFit()
    if mw.state != "review":
        mw.bottomWeb.adjustHeightToFit()


def on_page(content, context):
    kind = KINDS.get(type(context))
    if not kind and isinstance(context, (Reviewer, Previewer, CardLayout)):
        kind = "card"
    content.head += heads[kind]


def on_own_page(web):
    web.eval(inject)
    # Anki before 25 can say this before the page is there, and what is added then is lost. So once more when it has loaded.
    if not getattr(web, "nagomi_waits", False):
        web.nagomi_waits = True
        page = web.page()
        page.loadFinished.connect(lambda _: page.runJavaScript(inject))


def on_style(style):
    # Boxes to tick stay boxes: with the round corners of some designs they would look like the round buttons of a choice.
    # Anki leaves four points around the names in its menu bar.
    return style + f"QMenuBar{{padding:3px 6px}}QMenuBar::item{{padding:5px 11px}}QCheckBox::indicator,QMenu::indicator:non-exclusive{{border-radius:{min(styles.DESIGNS[settings['design']][2][0], 4)}px}}"


def open_settings():
    from .dialog import show
    show()


prepare(mw.addonManager.getConfig(__name__))
gui_hooks.style_did_init.append(on_style)
restyle()
gui_hooks.webview_will_set_content.append(on_page)
gui_hooks.webview_did_inject_style_into_page.append(on_own_page)
mw.addonManager.setConfigAction(__name__, open_settings)
mw.form.menuTools.addAction("Look of Anki…").triggered.connect(open_settings)
