"""Tries the designs inside a running TEST copy of Anki, which it ends afterwards. Never with a real profile.

Load it from a small add-on of the test copy. Decks named SentenceMining (with due cards) are expected there.
"""
import importlib
import json
import os
import time
import traceback

from aqt import dialogs, gui_hooks, mw
from aqt.qt import QApplication, QCheckBox, QEventLoop, QTimer
from aqt.theme import Theme

passed = failed = 0


def wait(ms):
    loop = QEventLoop()
    QTimer.singleShot(ms, loop.quit)
    loop.exec()


def js(web, code, seconds=4):
    loop, out = QEventLoop(), []
    web.page().runJavaScript(code, lambda r: (out.append(r), loop.quit()))
    QTimer.singleShot(seconds * 1000, loop.quit)
    loop.exec()
    return out[0] if out else None


def check(name, good, more=""):
    global passed, failed
    passed, failed = passed + bool(good), failed + (not good)
    print("LAB", "ok  " if good else "FAIL", name, more, flush=True)


def go(state, ready):
    if state != "deckBrowser":
        mw.col.decks.select(mw.col.decks.id("SentenceMining"))
    mw.moveToState(state)
    end = time.time() + 6
    while time.time() < end and not js(mw.web, f"document.readyState=='complete'&&!!document.querySelector('{ready}')"):
        wait(30)
    wait(150)


def run():
    n = importlib.import_module("nagomi")
    mw.resize(900, 700)
    var = lambda web, name: js(web, f"getComputedStyle(document.body).getPropertyValue('--{name}').trim()")
    ids = lambda web: js(web, "[...document.querySelectorAll('style[id^=nagomi]')].map(s=>s.id+' '+(s.dataset.kind||('onlyColours' in s.dataset?'only colours':''))).join(', ')")
    pages = {"deck list": ("deckBrowser", "tr.deck", "decks"), "deck": ("overview", "#study", "overview")}
    for name, (state, ready, kind) in pages.items():
        go(state, ready)
        check(f"{name}: styled once", ids(mw.web) == f"nagomi , nagomi-page {kind}", ids(mw.web))
    check("toolbar and bottom bar: styled once", ids(mw.toolbar.web) == "nagomi , nagomi-page toolbar" and ids(mw.bottomWeb) == "nagomi , nagomi-page bottom", ids(mw.bottomWeb))

    # A click anywhere on a deck opens it, in every design, and the sign for its options stays what it is
    go("deckBrowser", "tr.deck")
    hit = lambda where: js(mw.web, "[...document.querySelectorAll('tr.deck')].map(t=>{const r=t.getBoundingClientRect(),o=t.querySelector('.opts a').getBoundingClientRect(),"
                           f"e=document.elementFromPoint({where});return e&&e.closest('a')?.className||e?.closest('a')?.parentElement.className||'nothing'}}).join()")
    wrong, hidden = [], []
    for design in n.styles.DESIGNS:
        n.change(dict(n.settings, design=design, theme=next(t for t in n.palettes.THEMES if t.startswith(design))))
        if not js(mw.web, "[...document.querySelectorAll('tr.deck .gears')].every(g=>getComputedStyle(g).visibility=='visible'&&g.getBoundingClientRect().width>0)"):
            hidden.append(design)
        for where, wanted in (("r.right-r.width*.35,r.top+r.height/2", "deck"), ("r.left+r.width*.4,r.top+3", "deck"), ("o.left+o.width/2,o.top+o.height/2", "opts")):
            if not all(wanted in one for one in hit(where).split(",")):
                wrong.append((design, where, hit(where)))
    check("a click anywhere on a deck opens it", not wrong, wrong)
    check("every deck shows the sign for its options", not hidden, hidden)
    n.change(dict(n.DEFAULTS))
    from aqt.qt import QEvent, QMouseEvent, QPointF, Qt
    x, y = js(mw.web, "(()=>{const r=document.querySelector('tr.deck').getBoundingClientRect();return [r.right-r.width*.35,r.top+r.height/2]})()")
    at = QPointF(x * mw.web.zoomFactor(), y * mw.web.zoomFactor())
    target = mw.web.focusProxy()
    for kind, held in ((QEvent.Type.MouseButtonPress, Qt.MouseButton.LeftButton), (QEvent.Type.MouseButtonRelease, Qt.MouseButton.NoButton)):
        QApplication.sendEvent(target, QMouseEvent(kind, at, QPointF(target.mapToGlobal(at.toPoint())), Qt.MouseButton.LeftButton, held, Qt.KeyboardModifier.NoModifier))
    wait(1500)
    check("and Anki goes there", mw.state == "overview", mw.state)
    go("deckBrowser", "tr.deck")
    mw.grab().save(os.path.expanduser("~/.cache/anki-addon-lab/nagomi.png"))

    # All designs and themes, without a new page
    mw.set_theme(Theme.DARK)
    js(mw.web, "window.same=1")
    wrong, times = [], []
    for dark in (1, 0):
        mw.set_theme(Theme.DARK if dark else Theme.LIGHT)
        for key in n.palettes.THEMES:
            t = time.perf_counter()
            n.change(dict(n.settings, design=key.split("/")[0], theme=key))
            times.append((time.perf_counter() - t) * 1000)
            wanted = n.colours(key, dark)
            for web in (mw.web, mw.toolbar.web, mw.bottomWeb):
                if var(web, "canvas") != wanted["CANVAS"] or var(web, "fg") != wanted["FG"]:
                    wrong.append((key, dark, var(web, "canvas"), wanted["CANVAS"]))
    check("25 themes, light and dark, in every page at once", not wrong and js(mw.web, "window.same") == 1, wrong[:3] or f"{sorted(times)[len(times) // 2]:.0f} ms each")
    wrong = []
    for a in n.styles.DESIGNS:
        for b in ("line/Ink", "tiles/Dracula"):
            n.change(dict(n.settings, design=a, theme=b))
            if var(mw.web, "canvas") != n.colours(b, 0)["CANVAS"] or var(mw.web, "border-radius") != f"{n.styles.DESIGNS[a][2][0]}px":
                wrong.append((a, b))
    check("any theme goes with any design", not wrong, wrong)
    mw.set_theme(Theme.DARK)
    n.change(dict(n.DEFAULTS))

    # Movement
    check("no movement when Anki is told to reduce it", mw.pm.reduce_motion() and var(mw.web, "transition") == "0ms", var(mw.web, "transition"))

    # Review: the card is left alone, and the toolbar fits after a change
    go("review", "#qa")
    mw.reviewer._showAnswer()
    wait(400)
    card = lambda: js(mw.web, "(()=>{const c=document.querySelector('.card'),s=getComputedStyle(c),q=getComputedStyle(document.querySelector('#qa'));return [s.fontFamily,s.fontSize,s.backgroundColor,s.color,q.fontSize].join('|')})()")
    before = card()
    check("scripts of a card find the card, and it is dark", js(mw.web, "document.querySelector('.card')===document.body") and "rgb(28, 33, 39)" in before, before)
    check("cards: only colours, no typeface, no size", ids(mw.web) == "nagomi only colours", ids(mw.web))
    wrong = []
    for key in ("dense/Gruvbox", "paper/Sumi", "tiles/Yuzu", "line/Ink", "sheet/Catppuccin"):
        n.change(dict(n.settings, design=key.split("/")[0], theme=key, font="Noto Serif", size=22))
        wait(200)
        height = js(mw.toolbar.web, "document.querySelector('.header').offsetHeight")
        if card() != before or abs(mw.toolbar.web.height() - height) > 1:
            wrong.append((key, card(), mw.toolbar.web.height(), height))
    check("the card stays as it is in every design, and the toolbar fits", not wrong, wrong or before[:60])
    js(mw.web, "document.querySelector('#nagomi').remove()")
    after = card()
    check("without the add-on the card looks the same", after == before, "" if after == before else f"{before} -> {after}; {js(mw.web, 'document.body.className')}")
    n.change(dict(n.DEFAULTS))
    go("deckBrowser", "tr.deck")

    # The settings window
    from nagomi import dialog
    written = []
    write, mw.addonManager.writeConfig = mw.addonManager.writeConfig, lambda name, config: written.append(config)
    dialog.show()
    w = dialog.opened
    w.designs["paper"].clicked.emit()
    w.themes["paper/Celadon"].clicked.emit()
    w.size.setValue(18)
    w.choose_mode(Theme.LIGHT.value)
    wait(150)
    check("the settings window changes everything at once", var(mw.web, "canvas") == n.colours("paper/Celadon", 0)["CANVAS"] and var(mw.web, "font-size") == "18px")
    w.reject()
    wait(150)
    check("Cancel brings the old look back, and writes nothing", n.settings == n.DEFAULTS and mw.pm.theme() == Theme.DARK and var(mw.web, "canvas") == n.colours("sheet/Catppuccin", 1)["CANVAS"] and not written)
    dialog.show()
    dialog.opened.designs["tiles"].clicked.emit()
    dialog.opened.accept()
    check("OK keeps it", written == [dict(n.DEFAULTS, design="tiles", theme="tiles/Rosé Pine")], written)
    mw.addonManager.writeConfig = write
    n.change(dict(n.DEFAULTS))

    # Wrong settings
    for config in (None, {}, {"design": "x", "theme": "y", "size": None, "z": 1}, {"design": "line", "theme": "gone/Theme"}, {"size": 900, "font": 'A"</style>'}):
        n.prepare(config)
        check(f"starts with {json.dumps(config)}", n.settings["design"] in n.styles.DESIGNS and n.settings["theme"] in n.palettes.THEMES and "</style><" not in n.heads[None][:-8])
    n.change(dict(n.DEFAULTS))

    # Windows of Anki that build their own pages
    a = dialogs.open("AddCards", mw)
    wait(1500)
    check("the editor has the colours", var(a.editor.web, "canvas") == n.colours("sheet/Catppuccin", 1)["CANVAS"], ids(a.editor.web))
    a.close()
    p = dialogs.open("Preferences", mw)
    wait(400)
    box = p.findChild(QCheckBox)
    check("boxes to tick are not round", "QCheckBox::indicator,QMenu::indicator:non-exclusive{border-radius:4px}" in QApplication.instance().styleSheet() and box is not None)
    p.close()
    check("in the hooks once", sum(f is n.on_page for f in getattr(gui_hooks.webview_will_set_content, "_hooks", [])) == 1)


def go_():
    try:
        run()
    except Exception:
        check("no error in the test itself", False, "\n" + traceback.format_exc())
    print("LAB", passed, "passed,", failed, "failed", flush=True)
    try:
        mw.col.close()
    finally:
        os._exit(0)


if mw:
    QTimer.singleShot(1200, go_)
