#!/usr/bin/env python3
"""Runs a script inside a copy of an Anki folder, in a hidden desktop. The real Anki may stay open and is only read.

    python3 tests/lab.py tests/in_anki.py --addon nagomi --off 1959668791

The copy has no sync, no updates and another port for AnkiConnect, and it is made anew each time (with --keep it stays).
Lines of the script that begin with LAB are shown. A script must not write to sys.stderr: Anki opens an error window for
that, which nobody would close. Needs kwin_wayland, dbus-run-session and systemd-run.
"""
import argparse
import json
import os
import pathlib
import pickle
import shutil
import signal
import sqlite3
import subprocess
import sys
import time

NEED_A_PORT = {"1045800357", "580654285"}  # local audio servers: the real Anki has their ports
ANKICONNECT = "2055492159"
RUNNER = '''# Runs the script named in LAB_SCRIPT once Anki is up.
import os, traceback
from aqt import gui_hooks, mw
def go():
    path = os.environ["LAB_SCRIPT"]
    try:
        exec(compile(open(path).read(), path, "exec"), {"__name__": "lab", "__file__": path, "mw": mw})
    except BaseException:
        print("LAB script failed\\n" + traceback.format_exc(), flush=True)
        os._exit(1)
gui_hooks.main_window_did_init.append(go)
'''


def copy_database(source, target):
    old, new = sqlite3.connect(f"file:{source}?mode=ro", uri=True, timeout=1), sqlite3.connect(target)
    try:
        old.execute("select 1 from sqlite_master").fetchone()
    except sqlite3.OperationalError:
        # An open Anki keeps others out. Its files as they are at this moment are good enough for a test.
        old.close()
        new.close()
        for end in "", "-wal":
            if os.path.exists(f"{source}{end}"):
                shutil.copy(f"{source}{end}", f"{target}{end}")
        return sqlite3.connect(target)
    old.backup(new)
    old.close()
    return new


def make(real, profile, base, addons, off, empty):
    shutil.rmtree(base, ignore_errors=True)
    (base / profile / "collection.media").mkdir(parents=True)
    if not empty:
        copy_database(real / profile / "collection.anki2", base / profile / "collection.anki2").close()
    prefs = copy_database(real / "prefs21.db", base / "prefs21.db")
    prefs.execute("delete from profiles where name not in ('_global', ?)", (profile,))
    for name, data in prefs.execute("select name, cast(data as blob) from profiles").fetchall():
        data = pickle.loads(data)
        data.update({"updates": False, "check_for_updates": False, "check_for_addon_updates": False} if name == "_global"
                    else {"syncKey": None, "syncUser": None, "autoSync": False, "syncMedia": False})
        prefs.execute("update profiles set data = ? where name = ?", (pickle.dumps(data, protocol=4), name))
    prefs.commit()
    prefs.close()
    to = base / "addons21"
    to.mkdir()
    own = {pathlib.Path(a).resolve() for a in addons}
    for folder in () if empty else (real / "addons21").iterdir():
        if folder.is_dir() and folder.name not in NEED_A_PORT | {a.name for a in own}:
            subprocess.run(["cp", "-r", "--reflink=auto", folder, to], check=True)
    for folder in own:
        shutil.copytree(folder, to / folder.name, ignore=shutil.ignore_patterns("__pycache__"))
    for name in off:
        meta = to / name / "meta.json"
        if meta.parent.exists():
            meta.write_text(json.dumps((json.loads(meta.read_text()) if meta.exists() else {}) | {"disabled": True}))
    connect = to / ANKICONNECT
    if connect.exists():
        meta = json.loads((connect / "meta.json").read_text())
        meta["config"] = json.loads((connect / "config.json").read_text()) | meta.get("config", {}) | {"webBindPort": 18765}
        (connect / "meta.json").write_text(json.dumps(meta))
    (to / "zz_lab").mkdir()
    (to / "zz_lab" / "__init__.py").write_text(RUNNER)


def run(script, profile, base, seconds):
    name, log = f"anki-lab-{os.getpid()}", base.parent / "log.txt"
    inside = f"ANKI_SINGLE_INSTANCE_KEY={name} WAYLAND_DISPLAY={name} QT_QPA_PLATFORM=wayland anki -b '{base}' -p '{profile}'; touch '{base}/ended'"
    command = ["systemd-run", "--user", "--scope", "--quiet", "--collect", f"--unit={name}", "-p", "MemoryMax=4G", "dbus-run-session", "--",
               "kwin_wayland", "--virtual", "--width", "1400", "--height", "950", "--no-lockscreen", "--socket", name, "--exit-with-session", f'sh -c "{inside}"']
    with open(log, "wb") as out:
        lab = subprocess.Popen(command, stdout=out, stderr=out, env=os.environ | {"LAB_SCRIPT": str(script.resolve())}, start_new_session=True)
    end = time.time() + seconds
    while lab.poll() is None and time.time() < end and not (base / "ended").exists():
        time.sleep(.1)
    late = time.time() >= end
    subprocess.run(["systemctl", "--user", "stop", f"{name}.scope"], capture_output=True)
    if lab.poll() is None:
        os.killpg(lab.pid, signal.SIGKILL)
    lines = [line for line in log.read_text(errors="replace").splitlines() if line.startswith(("LAB", "JS error"))]
    print("\n".join(lines))
    if late:
        print(f"Not finished after {seconds} seconds. The log: {log}")
    return late or not lines or any(line.startswith(("LAB FAIL", "LAB script failed", "JS error")) for line in lines)


if __name__ == "__main__":
    options = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    options.add_argument("script", type=pathlib.Path)
    options.add_argument("--anki", type=pathlib.Path, default=pathlib.Path(os.environ.get("ANKI_BASE") or pathlib.Path.home() / ".local/share/Anki2"), help="the folder to copy")
    options.add_argument("--profile", default="User 1")
    options.add_argument("--addon", action="append", default=[], metavar="FOLDER", help="an add-on to put in, in place of the installed one")
    options.add_argument("--off", action="append", default=[], metavar="NAME", help="an add-on to switch off in the copy")
    options.add_argument("--empty", action="store_true", help="a new collection, and no other add-ons")
    options.add_argument("--seconds", type=int, default=75)
    options.add_argument("--keep", action="store_true", help="leave the copy where it is")
    o = options.parse_args()
    work = pathlib.Path.home() / ".cache/anki-addon-lab"
    work.mkdir(parents=True, exist_ok=True)
    make(o.anki, o.profile, work / "base", o.addon, o.off, o.empty)
    bad = run(o.script, o.profile, work / "base", o.seconds)
    if not o.keep:
        shutil.rmtree(work / "base")
    sys.exit(bad)
