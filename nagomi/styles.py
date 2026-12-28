"""What the five designs look like. Only the pages that Anki draws itself get more than colours."""

SERIF = "'Shippori Mincho','Noto Serif CJK JP','Noto Serif JP','Hiragino Mincho ProN','Yu Mincho','Noto Serif',serif"

# Name, one line about it, and how round corners are: small things, containers, buttons.
DESIGNS = {
    "sheet": ("Sheet", "Soft cards on a calm ground", (8, 14, 10)),
    "line": ("Line", "Text and hairlines, nothing else", (4, 4, 4)),
    "dense": ("Dense", "A full-width table for many decks", (2, 2, 2)),
    "paper": ("Paper", "Printed page with a serif face", (2, 2, 2)),
    "tiles": ("Tiles", "Every deck its own tile, counts in colour", (10, 14, 999)),
}

# ---- The same in every design ----

# For every page, cards too. These are the selectors of Anki, so whatever is stronger than Anki's bars stays stronger than ours.
BARS = "".join(f"html body:not(.isMac)::-webkit-scrollbar-thumb{state},html body:not(.isMac) *::-webkit-scrollbar-thumb{state}{{border:{edge}px solid transparent;background-clip:padding-box;border-radius:9px}}"
               for state, edge in (("", 3), (":hover", 2), (":active", 2)))

TOOLBAR = """
.header{padding:8px 14px;align-items:center;transition:none}
body{margin:0}
.toolbar{display:flex;box-shadow:none!important;border:0;background:none;transition:background-color var(--transition),border-color var(--transition)}
.hitem{font-weight:600;color:var(--fg);border:0;background:none;box-shadow:none!important;text-decoration:none;padding:6px 14px}
.hitem:hover{border:0;color:var(--fg);background:var(--n-hover)}
.hitem:active{background:var(--border-subtle)}
.flat .hitem:not(:hover){background:none}
"""

# A row looks like a button under the pointer, and Anki opens a deck only by its name. So the name covers the whole row.
DECKS = """
body{margin:1.6em 1.2em 1em}
center>table{background:none;box-shadow:none;border:0;padding:0;font-variant-numeric:tabular-nums}
center>table:hover{box-shadow:none}
th{color:var(--fg-subtle);font-weight:500;font-size:.87em;border:0;padding:4px 12px 8px}
tr.top-level-drag-row td{font-size:3px;line-height:7px;padding:0}
tr.deck td{border:0;padding:8px 12px;border-radius:0}
tr.deck td:not(.decktd,.opts){text-align:end}
tr.deck{position:relative;cursor:pointer}
a.deck::after{content:"";position:absolute;inset:0}
.collapse,.opts a{position:relative;z-index:1}
td.decktd{max-width:calc(100vw - 330px);text-overflow:ellipsis}
a.deck,a.deck:hover{text-decoration:none}
a.deck.filtered{color:var(--fg-link)!important}
tr:hover:not(.top-level-drag-row) td,.current td{background:none}
.collapse{color:var(--fg-subtle);width:1.15em}
.zero-count{color:var(--fg-faint)}
.new-count,.learn-count,.review-count{font-weight:600}
.gears{visibility:visible!important;opacity:.45;padding:0;vertical-align:middle}
.gears:hover{opacity:.9}
#studiedToday{margin:1.8em 0 1.4em;color:var(--fg-subtle)}
"""

OVERVIEW = """
h3{font-size:1.5em;font-weight:650;margin:.9em 0 .7em;letter-spacing:-.005em}
center>table{background:none;border:0;width:auto;min-width:min(420px,92vw);box-shadow:none;font-variant-numeric:tabular-nums}
center>table table td:first-child{color:var(--fg-subtle);padding-inline-end:1.4em}
center>table table td:last-child{text-align:end}
.descfont{max-width:38em;margin:auto;line-height:1.55}
#study{background:var(--fg-link);color:var(--n-on);border:0;box-shadow:none!important;font-weight:650;font-size:1.02em;padding:10px 22px}
#study:hover{background:color-mix(in srgb,var(--fg-link) 86%,var(--fg));border:0}
"""

BOTTOM = """
#outer{border-top:1px solid var(--border-subtle)}
#header{padding:7px}
button{font-weight:550;padding:7px 14px;margin:0 4px;color:var(--fg);background:var(--button-bg);border:1px solid var(--border-subtle);border-radius:var(--border-radius-large);box-shadow:none}
button:hover{background:var(--button-gradient-start);border-color:var(--border);box-shadow:none}
button:active{background:var(--border-subtle);box-shadow:none}
button:focus{border-color:var(--border-focus)}
"""

ANSWER = BOTTOM + """
button{margin:9px 5px;min-width:64px}
#ansbut{min-width:168px}
.nobold,.stattxt{color:var(--fg-subtle);font-weight:500;font-size:.82em;font-variant-numeric:tabular-nums}
button[data-ease]{min-width:86px}
button[data-ease="1"]{color:var(--state-learn)}
button[data-ease="2"]{color:var(--state-buried)}
button[data-ease="3"]{color:var(--state-review)}
button[data-ease="4"]{color:var(--state-new)}
button[data-ease] :not(.nobold,.stattxt,.nobold *,.stattxt *){color:inherit!important}
"""

# ---- Sheet ----

SHEET = {
    "toolbar": """
.toolbar{background:var(--canvas-elevated);border:1px solid var(--border-subtle);border-radius:14px;padding:3px;gap:2px}
.hitem,.hitem:first-child,.hitem:last-child{border-radius:10px;padding:6px 15px}
.flat .toolbar{background:none;border-color:transparent}
""",
    "decks": """
center>table{background:var(--canvas-elevated);border:1px solid var(--border-subtle);border-radius:16px;padding:10px 10px 12px;box-shadow:0 1px 2px #0000000a,0 10px 28px -18px #00000040}
tr.deck td{padding:9px 12px}
tr.deck:hover td{background:var(--n-hover)}
tr.deck td:first-child{border-radius:10px 0 0 10px}
tr.deck td:last-child{border-radius:0 10px 10px 0}
tr.current a.deck{font-weight:600}
""",
    "overview": """
center>table{background:var(--canvas-elevated);border:1px solid var(--border-subtle);border-radius:16px;padding:14px 12px;box-shadow:0 1px 2px #0000000a,0 10px 28px -18px #00000040}
#study{border-radius:12px}
""",
    "bottom": "#outer{border-top-color:transparent}",
}

# ---- Line ----

LINE = {
    "toolbar": """
.header{padding:0 14px;border-bottom:1px solid var(--border-subtle)}
.toolbar{gap:4px}
.hitem,.hitem:first-child,.hitem:last-child{font-weight:500;color:var(--fg-subtle);padding:11px 13px 9px;border-bottom:2px solid transparent}
.hitem:hover{background:none;color:var(--fg);border-bottom:2px solid var(--fg-link)}
""",
    "decks": """
center>table{width:min(700px,100%)}
th{border-bottom:1px solid var(--border)}
tr.deck td{padding:11px 12px;border-bottom:1px solid var(--border-subtle)}
tr.deck:hover a.deck{color:var(--fg-link)}
tr.current td:first-child{box-shadow:inset 2px 0 var(--fg-link)}
.new-count,.learn-count,.review-count{font-weight:500}
""",
    "overview": """
h3{font-weight:600}
center>table{border-block:1px solid var(--border-subtle);padding:12px 0}
#study{border-radius:4px}
""",
    "bottom": """
button{background:none;border-color:transparent;font-weight:500}
button:hover{background:var(--n-hover);border-color:transparent}
#ansbut{border-color:var(--border)}
""",
}

# ---- Dense ----

DENSE = {
    "toolbar": """
.header{grid-template-columns:auto 1fr auto;padding:0;background:var(--canvas-elevated);border-bottom:1px solid var(--border)}
.toolbar{justify-self:start}
.hitem,.hitem:first-child,.hitem:last-child{font-weight:500;padding:7px 14px;border-inline-end:1px solid var(--border-subtle)}
.flat .header{background:none}
""",
    "decks": """
body{margin:0 0 1em}
center>table{width:100%;border-spacing:0}
th,tr.deck td{padding:5px 12px;border-bottom:1px solid var(--border-subtle)}
th{background:var(--canvas-elevated);padding-block:5px;position:sticky;top:0;z-index:1;border-bottom-color:var(--border)}
th.count,tr.deck td:not(.decktd,.opts){border-inline-start:1px solid var(--border-subtle);width:5.5em}
tr.top-level-drag-row td{line-height:3px}
tr.deck:hover td{background:var(--n-hover)}
tr.current td{background:var(--n-tint)}
.new-count,.learn-count,.review-count{font-weight:500}
td.decktd{max-width:none}
#studiedToday{margin:1.2em 0}
""",
    "overview": """
h3{font-size:1.25em}
center>table{border:1px solid var(--border);padding:8px}
#study{border-radius:2px;padding:7px 18px}
""",
    "bottom": """
#outer{background:var(--canvas-elevated);border-top-color:var(--border)}
#header{padding:5px}
button{padding:4px 12px;font-weight:500}
#ansbut{min-width:150px}
""",
}

# ---- Paper ----

PAPER = {
    "toolbar": f"""
.header{{padding:0 14px;border-bottom:3px double var(--border)}}
.hitem,.hitem:first-child,.hitem:last-child{{font:500 1.04em {SERIF};padding:10px 15px 9px}}
.hitem:hover{{background:none;color:var(--fg-link)}}
""",
    "decks": f"""
center>table{{width:min(720px,100%);border-top:2px solid var(--fg);border-bottom:1px solid var(--fg)}}
th{{font:500 .92em {SERIF};padding:8px 12px;border-bottom:1px solid var(--border-strong)}}
tr.deck td{{padding:10px 12px;border-bottom:1px solid var(--border-subtle)}}
a.deck{{font:500 1.1em {SERIF}}}
tr.deck:hover a.deck{{color:var(--fg-link)}}
tr.current a.deck{{background:linear-gradient(transparent 62%,var(--n-tint) 62%)}}
.new-count,.learn-count,.review-count{{font-weight:500}}
#studiedToday{{font-family:{SERIF}}}
""",
    "overview": f"""
h3{{font:600 1.75em {SERIF};margin-top:1em}}
center>table{{border-top:2px solid var(--fg);border-bottom:1px solid var(--fg);padding:12px 6px}}
center>table table td:first-child{{font-family:{SERIF}}}
#study{{font-family:{SERIF};border-radius:2px}}
""",
    "bottom": f"""
#outer{{border-top:1px solid var(--border)}}
button{{font:500 1em {SERIF};background:none;border-color:transparent}}
button:hover{{background:none;border-color:transparent;color:var(--fg-link);text-decoration:underline;text-underline-offset:4px}}
#ansbut{{border-color:var(--border-strong)}}
""",
}

# ---- Tiles ----

TILES = {
    "toolbar": """
.toolbar{gap:6px}
.hitem,.hitem:first-child,.hitem:last-child{border-radius:999px;padding:6px 16px;background:var(--canvas-elevated)}
.hitem:hover{background:var(--n-tint)}
""",
    "decks": """
center>table{width:min(740px,100%);border-spacing:0 7px}
th{padding-bottom:0}
tr.deck td{background:var(--canvas-elevated);padding:10px 12px}
tr.deck td:first-child{border-radius:14px 0 0 14px;padding-inline-start:16px}
tr.deck td:last-child{border-radius:0 14px 14px 0}
tr.deck:hover td{background:var(--n-hover)}
tr.current td{background:var(--n-tint)}
.new-count,.learn-count,.review-count{display:inline-block;min-width:1.8em;text-align:center;padding:2px 9px;border-radius:999px}
.new-count{background:color-mix(in srgb,var(--state-new) 15%,transparent)}
.learn-count{background:color-mix(in srgb,var(--state-learn) 15%,transparent)}
.review-count{background:color-mix(in srgb,var(--state-review) 15%,transparent)}
.zero-count{display:inline-block;padding:2px 12px}
.current .zero-count{color:var(--fg-disabled)}
""",
    "overview": """
center>table{background:var(--canvas-elevated);border-radius:18px;padding:16px 14px}
#study{border-radius:999px;padding:11px 26px}
""",
    "bottom": """
#outer{border-top-color:transparent}
button{border-color:transparent;padding:7px 17px}
button:hover{background:var(--n-tint);border-color:transparent}
button[data-ease="1"]{background:color-mix(in srgb,var(--state-learn) 14%,transparent)}
button[data-ease="2"]{background:color-mix(in srgb,var(--state-buried) 14%,transparent)}
button[data-ease="3"]{background:color-mix(in srgb,var(--state-review) 14%,transparent)}
button[data-ease="4"]{background:color-mix(in srgb,var(--state-new) 14%,transparent)}
#ansbut{background:var(--fg-link);color:var(--n-on)}
#ansbut:hover{background:color-mix(in srgb,var(--fg-link) 86%,var(--fg))}
""",
}

LOOKS = {"sheet": SHEET, "line": LINE, "dense": DENSE, "paper": PAPER, "tiles": TILES}


def pages(design):
    """The style of every kind of page. Three times :root is more than any rule of Anki has, so the order never matters."""
    look = LOOKS[design]
    parts = {"toolbar": TOOLBAR + look["toolbar"], "decks": DECKS + look["decks"], "overview": OVERVIEW + look["overview"],
             "bottom": BOTTOM + look["bottom"], "answer": ANSWER + look["bottom"]}
    return {kind: ":root:root:root{" + css.replace("\n", "") + "}" for kind, css in parts.items()}
