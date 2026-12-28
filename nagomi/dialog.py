"""Where the look is chosen. Every click is seen at once in the open windows. Cancel brings the old look back."""
from aqt import mw
from aqt.qt import (QButtonGroup, QCheckBox, QColor, QDialog, QDialogButtonBox, QFont, QFontComboBox, QGridLayout, QHBoxLayout, QLabel,
                    QPainter, QPen, QRadioButton, QRectF, QSize, QSpinBox, Qt, QVBoxLayout, QWidget, pyqtSignal)
from aqt.theme import Theme, theme_manager

from . import change, colours, palettes, settings, styles

SERIF = ["Shippori Mincho", "Noto Serif CJK JP", "Noto Serif", "serif"]
ROWS = ("Mining", 12, 48), ("Grammar", 4, 0), ("Kanji", 0, 21)
opened = None


class Picture(QWidget):
    """A small drawing of the deck list in one design and one theme."""

    clicked = pyqtSignal()

    def __init__(self, name, small=False):
        super().__init__()
        self.name, self.small, self.design, self.theme, self.chosen, self.over = name, small, "", "", False, False
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.setFixedSize(self.sizeHint())

    def sizeHint(self):
        return QSize(136, 100) if self.small else QSize(136, 118)

    def enterEvent(self, _):
        self.over = True
        self.update()

    def leaveEvent(self, _):
        self.over = False
        self.update()

    def mousePressEvent(self, _):
        self.clicked.emit()

    def keyPressEvent(self, event):
        if event.key() in (Qt.Key.Key_Space, Qt.Key.Key_Return, Qt.Key.Key_Enter):
            self.clicked.emit()
        else:
            super().keyPressEvent(event)

    def paintEvent(self, _):
        dark = theme_manager.night_mode
        c = {name: QColor(value) for name, value in colours(self.theme, dark).items() if value.startswith("#")}
        now = {name: QColor(value) for name, value in colours(settings["theme"], dark).items() if value.startswith("#")}
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        box = QRectF(2, 2, self.width() - 4, self.height() - 24)
        p.setBrush(c["CANVAS"])
        p.setPen(QPen(now["FG_LINK"] if self.chosen else now["BORDER_STRONG" if self.over or self.hasFocus() else "BORDER"], 2.4 if self.chosen else 1))
        p.drawRoundedRect(box, 8, 8)
        getattr(self, self.design)(p, c, box.adjusted(10, 8, -10, -8))
        font = QFont(self.font())
        font.setBold(self.chosen)
        p.setFont(font)
        p.setPen(now["FG"] if self.chosen else now["FG_SUBTLE"])
        p.drawText(QRectF(0, self.height() - 21, self.width(), 21), Qt.AlignmentFlag.AlignCenter, self.name)

    # Every design is a toolbar above three decks.

    def write(self, p, c, x, y, width, name, new, due, serif=False, pill=False):
        font = QFont()
        font.setPixelSize(9)
        if serif:
            font.setFamilies(SERIF)
        p.setFont(font)
        p.setPen(c["FG"])
        middle = Qt.AlignmentFlag.AlignVCenter
        p.drawText(QRectF(x, y, width, 13), middle, name)
        for count, right, state in ((new, width - 26, "STATE_NEW"), (due, width, "STATE_REVIEW")):
            if pill and count:
                fill = QColor(c[state])
                fill.setAlphaF(.18)
                p.setBrush(fill)
                p.setPen(Qt.PenStyle.NoPen)
                p.drawRoundedRect(QRectF(x + right - 17, y + 1, 18, 11), 5.5, 5.5)
            p.setPen(c[state] if count else c["FG_FAINT"])
            p.drawText(QRectF(x + right - 20, y, 17 if pill else 20, 13), middle | Qt.AlignmentFlag.AlignRight, str(count))

    def dots(self, p, colour, x, y, width=11, gap=5, count=3):
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(colour)
        for i in range(count):
            p.drawRoundedRect(QRectF(x + i * (width + gap), y, width, 3), 1.5, 1.5)

    def sheet(self, p, c, b):
        p.setPen(QPen(c["BORDER_SUBTLE"], 1))
        p.setBrush(c["CANVAS_ELEVATED"])
        p.drawRoundedRect(QRectF(b.center().x() - 30, b.top(), 60, 10), 5, 5)
        top = b.top() + 16
        height = b.bottom() - top
        p.drawRoundedRect(QRectF(b.left(), top, b.width(), height), 6, 6)
        self.dots(p, c["FG_SUBTLE"], b.center().x() - 21, b.top() + 3.5)
        step = height / 3
        for i, row in enumerate(ROWS):
            self.write(p, c, b.left() + 8, top + i * step + (step - 13) / 2, b.width() - 16, *row)

    def line(self, p, c, b):
        self.dots(p, c["FG_SUBTLE"], b.center().x() - 21, b.top() + 2)
        top, step = b.top() + 11, (b.height() - 11) / 3
        p.setBrush(Qt.BrushStyle.NoBrush)
        for i, row in enumerate(ROWS):
            p.setPen(QPen(c["BORDER_SUBTLE"], 1))
            p.drawLine(int(b.left()), int(top + i * step), int(b.right()), int(top + i * step))
            self.write(p, c, b.left() + 4, top + i * step + (step - 13) / 2, b.width() - 8, *row)

    def dense(self, p, c, b):
        b = b.adjusted(-9, -7, 9, 7)
        p.fillRect(QRectF(b.left(), b.top() + 3, b.width(), 9), c["CANVAS_ELEVATED"])
        self.dots(p, c["FG_SUBTLE"], b.left() + 6, b.top() + 5)
        top, step = b.top() + 13, 14
        for i, row in enumerate((*ROWS, ("Listening", 0, 7), ("Names", 2, 0))[:4 if self.small else 5]):
            p.setPen(QPen(c["BORDER_SUBTLE"], 1))
            p.drawLine(int(b.left()), int(top + i * step), int(b.right()), int(top + i * step))
            self.write(p, c, b.left() + 6, top + i * step + 1, b.width() - 12, *row)

    def paper(self, p, c, b):
        self.dots(p, c["FG_SUBTLE"], b.center().x() - 21, b.top() + 1)
        p.setPen(QPen(c["BORDER"], 1))
        for y in (8, 10):
            p.drawLine(int(b.left() - 9), int(b.top() + y), int(b.right() + 9), int(b.top() + y))
        top, step = b.top() + 16, (b.height() - 17) / 3
        for i, row in enumerate(ROWS):
            p.setPen(QPen(c["FG"] if i == 0 else c["BORDER_SUBTLE"], 1.6 if i == 0 else 1))
            p.drawLine(int(b.left()), int(top + i * step), int(b.right()), int(top + i * step))
            self.write(p, c, b.left() + 4, top + i * step + (step - 13) / 2, b.width() - 8, *row, serif=True)

    def tiles(self, p, c, b):
        self.dots(p, c["CANVAS_ELEVATED"].darker(108) if not theme_manager.night_mode else c["BORDER_SUBTLE"], b.center().x() - 27, b.top() + 1, 14, 6)
        top = b.top() + 10
        step = (b.height() - 8) / 3
        for i, row in enumerate(ROWS):
            p.setPen(Qt.PenStyle.NoPen)
            p.setBrush(c["CANVAS_ELEVATED"])
            p.drawRoundedRect(QRectF(b.left(), top + i * step, b.width(), step - 3), 5, 5)
            self.write(p, c, b.left() + 7, top + i * step + (step - 16) / 2, b.width() - 13, *row, pill=True)


class Look(QDialog):
    def __init__(self):
        super().__init__(mw)
        self.setWindowTitle("Look of Anki")
        self.before, self.mode = dict(settings), mw.pm.theme()
        self.now = dict(settings)
        whole = QVBoxLayout(self)
        whole.setSpacing(12)

        row = QHBoxLayout()
        self.designs = {}
        for key, (name, about, _) in styles.DESIGNS.items():
            picture = self.designs[key] = Picture(name)
            picture.setToolTip(about)
            picture.setAccessibleName(f"{name}: {about}")
            picture.clicked.connect(lambda key=key: self.choose_design(key))
            row.addWidget(picture)
        whole.addLayout(row)

        head = QHBoxLayout()
        self.title = QLabel()
        self.every = QCheckBox("Show the themes of all designs")
        self.every.toggled.connect(self.arrange)
        head.addWidget(self.title)
        head.addStretch()
        head.addWidget(self.every)
        whole.addLayout(head)

        self.grid = QGridLayout()
        self.themes = {}
        for key in palettes.THEMES:
            picture = self.themes[key] = Picture(key.split("/")[1], small=True)
            picture.setAccessibleName(picture.name)
            picture.clicked.connect(lambda key=key: self.choose(theme=key))
        whole.addLayout(self.grid)

        row = QHBoxLayout()
        self.modes = QButtonGroup(self)
        for label, mode in (("Like the system", Theme.FOLLOW_SYSTEM), ("Light", Theme.LIGHT), ("Dark", Theme.DARK)):
            button = QRadioButton(label)
            button.setChecked(self.mode == mode)
            self.modes.addButton(button, mode.value)
            row.addWidget(button)
        self.modes.idClicked.connect(self.choose_mode)
        row.addStretch()
        self.own = QCheckBox("Font")
        self.own.setToolTip("For the pages of Anki. Cards keep theirs.")
        self.own.setChecked(bool(settings["font"]))
        self.fonts = QFontComboBox()
        self.fonts.setMaximumWidth(210)
        self.fonts.setEnabled(bool(settings["font"]))
        if settings["font"]:
            self.fonts.setCurrentFont(QFont(settings["font"]))
        self.own.toggled.connect(self.choose_font)
        self.fonts.currentFontChanged.connect(self.choose_font)
        self.size = QSpinBox()
        self.size.setRange(9, 32)
        self.size.setSuffix(" px")
        self.size.setValue(int(settings["size"]))
        self.size.valueChanged.connect(lambda size: self.choose(size=size))
        self.motion = QCheckBox("Animations")
        self.motion.setChecked(settings["motion"])
        self.motion.toggled.connect(lambda on: self.choose(motion=on))
        for widget in (self.own, self.fonts, self.size, self.motion):
            row.addWidget(widget)
        whole.addLayout(row)

        buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel)
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        whole.addWidget(buttons)
        self.arrange()

    def arrange(self, *_):
        """Shows the pictures that belong to the choice."""
        design, theme = self.now["design"], self.now["theme"]
        self.title.setText(f"Themes for {styles.DESIGNS[design][0]}")
        for key, picture in self.designs.items():
            # The others are shown with the first theme that was made for them.
            picture.design, picture.chosen = key, key == design
            picture.theme = theme if key == design else next(t for t in palettes.THEMES if t.startswith(key + "/"))
            picture.update()
        place = 0
        for key, picture in self.themes.items():
            self.grid.removeWidget(picture)
            shown = self.every.isChecked() or key.startswith(design + "/") or key == theme
            picture.setVisible(shown)
            if shown:
                self.grid.addWidget(picture, place // 5, place % 5)
                place += 1
            picture.design, picture.theme, picture.chosen = design, key, key == theme
            picture.update()
        self.layout().setSizeConstraint(self.layout().SizeConstraint.SetFixedSize)

    def choose(self, **new):
        self.now.update(new)
        change(self.now)
        self.arrange()

    def choose_design(self, design):
        theme = self.now["theme"]
        if not self.every.isChecked():
            theme = next(t for t in palettes.THEMES if t.startswith(design + "/"))
        self.choose(design=design, theme=theme)

    def choose_mode(self, value):
        mw.set_theme(Theme(value))
        self.arrange()

    def choose_font(self, *_):
        self.fonts.setEnabled(self.own.isChecked())
        self.choose(font=self.fonts.currentFont().family() if self.own.isChecked() else "")

    def accept(self):
        mw.addonManager.writeConfig(__name__, dict(settings))
        super().accept()

    def reject(self):
        if mw.pm.theme() != self.mode:
            mw.set_theme(self.mode)
        if dict(settings) != self.before:
            change(self.before)
        super().reject()


def show():
    global opened
    if opened and opened.isVisible():
        opened.activateWindow()
        return
    opened = Look()
    opened.show()
