"""Pictures for the README, from an empty collection with made-up decks.

    python3 tests/lab.py tests/pictures.py --empty --addon nagomi [--addon ../anki-kanji-map/kanji_map]
"""
import importlib
import os
import pathlib
import random
import time

from aqt import mw
from aqt.qt import QEventLoop, QImage, QPainter, QTimer
from aqt.theme import Theme

ROOT = pathlib.Path(__file__).resolve().parents[1]


def wait(ms):
    loop = QEventLoop()
    QTimer.singleShot(ms, loop.quit)
    loop.exec()


def fill():
    """Decks with the numbers of somebody who studies: kanji from the map's own list, or letters without it."""
    chance, day = random.Random(4), int(time.time()) // 86400
    lists = ROOT.parent / "anki-kanji-map/kanji_map/web/lists.json"
    import json
    levels = next(l for l in json.loads(lists.read_text()) if l[0] == "jlpt")[3] if lists.exists() else [["", "日本語"]] * 5
    model = mw.col.models.by_name("Basic")
    for (_, chars), (deck, share) in zip(levels, (("Japanese::Core", .97), ("Japanese::Core", .9), ("Japanese::Mining", .6), ("Japanese::Mining", .28), ("Japanese::Grammar", .06))):
        target = mw.col.decks.id(deck)
        for char in chars:
            if chance.random() > share + .05:
                continue
            note = mw.col.new_note(model)
            note["Front"] = char
            note.tags = [chance.choice(["films", "novels", "class"])]
            mw.col.add_note(note, target)
            if chance.random() < share:
                days = max(1, int(chance.expovariate(1 / (420 * share))))
                card = note.cards()[0]
                mw.col.db.execute("update cards set type=2, queue=2, ivl=?, due=? where id=?", days, mw.col.sched.today + (0 if chance.random() < .04 else days), card.id)
                for back in range(2):
                    mw.col.db.execute("insert or ignore into revlog values (?,?,-1,3,?,?,2500,5000,1)", (day - int(chance.random() * 700) - 1) * 86400000 + chance.randrange(80000000), card.id, days, days)
    for name, count in (("Geography", 14), ("Music theory", 6)):
        for i in range(count):
            note = mw.col.new_note(model)
            note["Front"] = f"{name} {i + 1}"
            mw.col.add_note(note, mw.col.decks.id(name))
    mw.col.decks.select(mw.col.decks.id("Japanese::Mining"))
    for deck in mw.col.decks.all():
        if deck["name"] in ("Japanese",):
            deck["collapsed"] = False
            mw.col.decks.save(deck)


def shoot():
    (ROOT / "pictures").mkdir(exist_ok=True)
    nagomi = importlib.import_module("nagomi")
    fill()
    mw.set_theme(Theme.DARK)
    mw.resize(620, 470)
    mw.moveToState("deckBrowser")
    wait(1500)
    shots = []
    for design in nagomi.styles.DESIGNS:
        for dark in (1, 0):
            mw.set_theme(Theme.DARK if dark else Theme.LIGHT)
            nagomi.change(dict(nagomi.DEFAULTS, design=design, theme=next(t for t in nagomi.palettes.THEMES if t.startswith(design))))
            wait(500)
            shots.append(mw.grab().toImage())
    # Dark ones in the first row, light ones in the second.
    one = shots[0]
    w, h = one.width(), one.height()
    sheet = QImage(w * 5 + 80, h * 2 + 20, QImage.Format.Format_ARGB32)
    sheet.fill(0)
    paint = QPainter(sheet)
    for i, shot in enumerate(shots):
        paint.drawImage(i // 2 * (w + 20), i % 2 * (h + 20), shot)
    paint.end()
    sheet.scaledToWidth(2400, mode=__import__("aqt.qt", fromlist=["Qt"]).Qt.TransformationMode.SmoothTransformation).save(str(ROOT / "pictures/designs.png"))
    try:
        kanji = importlib.import_module("kanji_map")
    except ImportError:
        return
    mw.set_theme(Theme.DARK)
    nagomi.change(dict(nagomi.DEFAULTS))
    mw.addonManager.writeConfig("kanji_map", dict(kanji.DEFAULTS, group="jlpt"))
    kanji.show()
    kanji.window.resize(1180, 760)
    wait(3500)
    to = ROOT.parent / "anki-kanji-map/pictures"
    to.mkdir(exist_ok=True)
    kanji.window.grab().save(str(to / "map.png"))


def go():
    try:
        shoot()
        print("LAB ok   pictures", flush=True)
    except Exception:
        import traceback
        print("LAB FAIL", traceback.format_exc(), flush=True)
    os._exit(0)


QTimer.singleShot(1200, go)
