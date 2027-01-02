# Nagomi

Five clean designs for Anki, each with five themes in light and dark.

![The deck list in the five designs](pictures/designs.png)

| Design | What it is | Its themes |
| --- | --- | --- |
| Sheet | Soft cards on a calm ground | Catppuccin, Cloud, Matcha, Sakura, Lagoon |
| Line | Text and hairlines, nothing else | Ink, Nord, Clay, Moss, Plum |
| Dense | A full-width table for many decks | Graphite, Tokyo Night, Gruvbox, Solarized, Phosphor |
| Paper | Printed page with a serif face | Sumi, Indigo, Manuscript, Celadon, Dusk |
| Tiles | Every deck its own tile, counts in colour | Rosé Pine, Everforest, Dracula, Ramune, Yuzu |

**Tools, Look of Anki…** opens the settings. Every click is seen at once in the open windows, Cancel brings the old look back.
With "Show the themes of all designs" any theme goes with any design.

## Install

Download `nagomi.ankiaddon` from the [latest release](https://github.com/delfostdev/anki-nagomi/releases/latest) and open it: Anki asks once and
installs it. You can also choose it under **Tools, Add-ons, Install from file**. Then restart Anki. It needs Anki 23.10 or newer.

From the source: `./install.sh [Anki folder]`. Without a folder it is the usual one on Linux, `~/.local/share/Anki2`.
 Other add-ons that change the whole look (Anki Redesign, ReColor) have to be switched off.

## How it stays fast and out of the way

- Anki's own table of colours is changed once, at the start. Anki's windows, and add-ons that ask Anki for its colours, follow by themselves.
- Each page gets one text that is ready beforehand. Nothing is read from the disk when a page opens.
- No code of Anki is replaced and no page is rebuilt. That is why it gets along with other add-ons.
- Cards keep the look of their note type. Only the ground, bars and buttons around them change.
- "Reduce motion" in Anki's preferences switches all movement off.

## Change a theme

A theme is a few colours in `tools/make_palettes.py`. The rest is worked out from them, and text is moved until it can be read:

    python3 tools/make_palettes.py    # writes nagomi/palettes.py
    python3 tests/test_palettes.py    # contrast of all themes

To try everything inside a copy of an Anki folder, in a hidden desktop (Linux with KDE):

    python3 tests/lab.py tests/in_anki.py --addon nagomi --profile "User 1"

## Licence and credits

AGPL-3.0-or-later, like Anki. These themes are made after well-known palettes, all under free licences:
[Catppuccin](https://github.com/catppuccin/catppuccin), [Nord](https://www.nordtheme.com), [Tokyo Night](https://github.com/folke/tokyonight.nvim),
[Gruvbox](https://github.com/morhetz/gruvbox), [Solarized](https://ethanschoonover.com/solarized), [Rosé Pine](https://rosepinetheme.com),
[Everforest](https://github.com/sainnhe/everforest) and [Dracula](https://draculatheme.com). The other themes are its own.
