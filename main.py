import json
import os
import sys
from PyQt5.QtCore import Qt, QProcess, QRect, QRegularExpression, QSize, QTimer
from PyQt5.QtGui import (
    QColor,
    QFont,
    QIcon,
    QKeySequence,
    QPainter,
    QSyntaxHighlighter,
    QTextCharFormat,
    QTextCursor,
    QTextFormat,
)
from PyQt5.QtWidgets import (
    QAction,
    QApplication,
    QCheckBox,
    QColorDialog,
    QComboBox,
    QDialog,
    QFileDialog,
    QFrame,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMainWindow,
    QMessageBox,
    QPlainTextEdit,
    QProgressBar,
    QPushButton,
    QShortcut,
    QSlider,
    QSpinBox,
    QSplitter,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)

CONFIG_FILE = os.path.join(os.path.expanduser("~"), ".open_editor_config.json")

THEMES = {
    "Skyblue Classic": {
        "is_dark": False,
        "bg_main": "skyblue",
        "bg_panel": "#E0F2FE",
        "bg_editor": "skyblue",
        "bg_gutter": "#7DD3FC",
        "bg_line": "#BAE6FD",
        "fg_main": "#000000",
        "fg_muted": "#1E293B",
        "border": "#0284C7",
        "btn_bg": "#E0F2FE",
        "btn_hover": "#BAE6FD",
        "accent": "#0284C7",
        "keyword": "#082F49",
        "builtin": "#1D4ED8",
        "string": "#14532D",
        "comment": "#334155",
        "number": "#9A3412",
    },
    "Daylight Crisp": {
        "is_dark": False,
        "bg_main": "#F1F5F9",
        "bg_panel": "#FFFFFF",
        "bg_editor": "#FFFFFF",
        "bg_gutter": "#E2E8F0",
        "bg_line": "#EFF6FF",
        "fg_main": "#0F172A",
        "fg_muted": "#475569",
        "border": "#CBD5E1",
        "btn_bg": "#E2E8F0",
        "btn_hover": "#CBD5E1",
        "accent": "#2563EB",
        "keyword": "#7C3AED",
        "builtin": "#0369A1",
        "string": "#059669",
        "comment": "#64748B",
        "number": "#D97706",
    },
    "Sunset Amber": {
        "is_dark": False,
        "bg_main": "#FEF3C7",
        "bg_panel": "#FFFBEB",
        "bg_editor": "#FFFBEB",
        "bg_gutter": "#FDE68A",
        "bg_line": "#FEF08A",
        "fg_main": "#1C1917",
        "fg_muted": "#57534E",
        "border": "#D97706",
        "btn_bg": "#FDE68A",
        "btn_hover": "#FCD34D",
        "accent": "#B45309",
        "keyword": "#9A3412",
        "builtin": "#1D4ED8",
        "string": "#15803D",
        "comment": "#78716C",
        "number": "#BE123C",
    },
    "Midnight Neon": {
        "is_dark": True,
        "bg_main": "#0B0F19",
        "bg_panel": "#111827",
        "bg_editor": "#0F172A",
        "bg_gutter": "#090D16",
        "bg_line": "#1E293B",
        "fg_main": "#F8FAFC",
        "fg_muted": "#94A3B8",
        "border": "#1F2937",
        "btn_bg": "#1E293B",
        "btn_hover": "#334155",
        "accent": "#06B6D4",
        "keyword": "#C084FC",
        "builtin": "#38BDF8",
        "string": "#4ADE80",
        "comment": "#64748B",
        "number": "#FB923C",
    },
    "Nord Slate": {
        "is_dark": True,
        "bg_main": "#242933",
        "bg_panel": "#2E3440",
        "bg_editor": "#2E3440",
        "bg_gutter": "#272C36",
        "bg_line": "#3B4252",
        "fg_main": "#ECEFF4",
        "fg_muted": "#A3B1CC",
        "border": "#434C5E",
        "btn_bg": "#3B4252",
        "btn_hover": "#4C566A",
        "accent": "#88C0D0",
        "keyword": "#81A1C1",
        "builtin": "#88C0D0",
        "string": "#A3BE8C",
        "comment": "#616E88",
        "number": "#D08770",
    },
    "OLED Obsidian": {
        "is_dark": True,
        "bg_main": "#000000",
        "bg_panel": "#09090B",
        "bg_editor": "#050505",
        "bg_gutter": "#000000",
        "bg_line": "#18181B",
        "fg_main": "#FAFAFA",
        "fg_muted": "#A1A1AA",
        "border": "#27272A",
        "btn_bg": "#18181B",
        "btn_hover": "#27272A",
        "accent": "#F472B6",
        "keyword": "#F472B6",
        "builtin": "#60A5FA",
        "string": "#34D399",
        "comment": "#71717A",
        "number": "#FBBF24",
    },
}

DEFAULT_SETTINGS = {
    "theme": "Skyblue Classic",
    "font_family": "calibri",
    "font_size": 15,
    "bold": True,
    "italic": True,
    "bg_color": "skyblue",
    "fg_color": "#000000",
    "opacity": 100,
    "word_wrap": True,
    "auto_save": False,
    "show_lines": True,
    "dev_highlight": True,
    "auto_pairs": True,
    "auto_indent": True,
    "focus_mode": False,
}


class CreatorDialog(QDialog):
    """باکس نمایش اطلاعات سازنده برنامه."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Creator - OPEN")
        self.setFixedSize(410, 240)
        self._build_ui()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(10)

        lbl_badge = QLabel("OPEN STUDIO")
        lbl_badge.setStyleSheet("color: #0284C7; font-size: 12px; font-weight: bold;")

        lbl_creator = QLabel("Created by Hossein Kariminejad")
        lbl_creator.setFont(QFont("calibri", 18, QFont.Bold))
        lbl_creator.setStyleSheet("color: #0F172A;")

        lbl_desc = QLabel(
            "Customizable Code & Note Editor with Interactive Terminal,\n"
            "Multi-Theme Support (Dark & Light), Snippets & Focus Mode."
        )
        lbl_desc.setStyleSheet("color: #334155; font-size: 12px;")

        btn_close = QPushButton("Close")
        btn_close.setStyleSheet(
            "background-color: #0284C7; color: white; border: none; border-radius: 6px; padding: 7px 16px;"
        )
        btn_close.clicked.connect(self.accept)

        layout.addWidget(lbl_badge)
        layout.addWidget(lbl_creator)
        layout.addWidget(lbl_desc)
        layout.addStretch()

        row = QHBoxLayout()
        row.addStretch()
        row.addWidget(btn_close)
        layout.addLayout(row)


class InteractiveTerminal(QPlainTextEdit):
    """ترمینال تعاملی متصل به QProcess برای پاسخ دادن به input()."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.process = None
        self.input_start_pos = 0
        self.accepting_input = False
        self.setFont(QFont("Consolas", 11))

    def attach_process(self, process):
        self.process = process
        self.accepting_input = True
        self.input_start_pos = self.document().characterCount() - 1
        self._move_cursor_to_end()
        self.setFocus()

    def detach_process(self):
        self.accepting_input = False
        self.process = None

    def append_output(self, text):
        self._move_cursor_to_end()
        cursor = self.textCursor()
        cursor.insertText(text)
        self.input_start_pos = self.document().characterCount() - 1
        self._move_cursor_to_end()
        self.ensureCursorVisible()

    def _move_cursor_to_end(self):
        c = self.textCursor()
        c.movePosition(QTextCursor.End)
        self.setTextCursor(c)

    def keyPressEvent(self, event):
        if not self.accepting_input or not self.process or self.process.state() == QProcess.NotRunning:
            return

        cursor = self.textCursor()
        pos = cursor.position()

        if event.key() in (Qt.Key_Return, Qt.Key_Enter):
            doc_len = self.document().characterCount() - 1
            start = min(self.input_start_pos, doc_len)
            read_cur = self.textCursor()
            read_cur.setPosition(start)
            read_cur.setPosition(doc_len, QTextCursor.KeepAnchor)
            user_input = read_cur.selectedText().replace("\u2029", "")

            self._move_cursor_to_end()
            super().keyPressEvent(event)
            self.process.write((user_input + "\n").encode("utf-8"))
            self.input_start_pos = self.document().characterCount() - 1
            self._move_cursor_to_end()
            return

        if event.key() == Qt.Key_Backspace:
            if pos <= self.input_start_pos and not cursor.hasSelection():
                return
            if cursor.hasSelection() and cursor.selectionStart() < self.input_start_pos:
                return

        if event.key() == Qt.Key_Left and pos <= self.input_start_pos:
            return

        if pos < self.input_start_pos and event.text():
            self._move_cursor_to_end()

        super().keyPressEvent(event)


class SimplePythonHighlighter(QSyntaxHighlighter):
    """هایلایت سینتاکس پایتون هماهنگ با تم."""

    def __init__(self, document, palette):
        super().__init__(document)
        self.rules = []
        self.update_palette(palette)

    def update_palette(self, p):
        self.rules = []

        kw_fmt = QTextCharFormat()
        kw_fmt.setForeground(QColor(p["keyword"]))
        kw_fmt.setFontWeight(QFont.Bold)
        keywords = [
            "def", "class", "import", "from", "return", "if", "elif", "else",
            "for", "while", "try", "except", "finally", "with", "as", "pass",
            "break", "continue", "True", "False", "None", "and", "or", "not", "in",
            "async", "await", "lambda", "yield",
        ]
        for kw in keywords:
            self.rules.append((QRegularExpression(rf"\b{kw}\b"), kw_fmt))

        builtin_fmt = QTextCharFormat()
        builtin_fmt.setForeground(QColor(p["builtin"]))
        builtins = ["print", "len", "range", "open", "int", "str", "float", "list", "dict", "set", "type", "input"]
        for b in builtins:
            self.rules.append((QRegularExpression(rf"\b{b}\b"), builtin_fmt))

        str_fmt = QTextCharFormat()
        str_fmt.setForeground(QColor(p["string"]))
        self.rules.append((QRegularExpression(r'"[^"\\]*(\\.[^"\\]*)*"'), str_fmt))
        self.rules.append((QRegularExpression(r"'[^'\\]*(\\.[^'\\]*)*'"), str_fmt))

        comment_fmt = QTextCharFormat()
        comment_fmt.setForeground(QColor(p["comment"]))
        comment_fmt.setFontItalic(True)
        self.rules.append((QRegularExpression(r"#[^\n]*"), comment_fmt))

        num_fmt = QTextCharFormat()
        num_fmt.setForeground(QColor(p["number"]))
        self.rules.append((QRegularExpression(r"\b\d+(\.\d+)?\b"), num_fmt))

        self.rehighlight()

    def highlightBlock(self, text):
        for pattern, fmt in self.rules:
            it = pattern.globalMatch(text)
            while it.hasNext():
                match = it.next()
                self.setFormat(match.capturedStart(), match.capturedLength(), fmt)


class LineNumberArea(QWidget):
    def __init__(self, editor):
        super().__init__(editor)
        self.editor = editor

    def sizeHint(self):
        return QSize(self.editor.line_number_area_width(), 0)

    def paintEvent(self, event):
        self.editor.line_number_area_paint_event(event)


class EditorArea(QPlainTextEdit):
    PAIRS = {"(": ")", "[": "]", "{": "}", '"': '"', "'": "'"}

    def __init__(self, parent=None):
        super().__init__(parent)
        self.show_line_numbers = True
        self.dev_highlight = True
        self.auto_pairs = True
        self.auto_indent = True
        self.bg_color = "skyblue"
        self.fg_color = "#000000"
        self.gutter_color = "#7DD3FC"
        self.line_color = "#BAE6FD"
        self.accent_color = "#0284C7"

        self.line_number_area = LineNumberArea(self)
        self.highlighter = SimplePythonHighlighter(self.document(), THEMES["Skyblue Classic"])

        self.blockCountChanged.connect(self.update_line_number_area_width)
        self.updateRequest.connect(self.update_line_number_area)
        self.cursorPositionChanged.connect(self.highlight_current_line)

        self.apply_editor_style(DEFAULT_SETTINGS)

    def line_number_area_width(self):
        if not self.show_line_numbers:
            return 0
        digits = max(2, len(str(max(1, self.blockCount()))))
        return 14 + self.fontMetrics().horizontalAdvance("9") * digits

    def update_line_number_area_width(self, _):
        self.setViewportMargins(self.line_number_area_width(), 0, 0, 0)

    def update_line_number_area(self, rect, dy):
        if dy:
            self.line_number_area.scroll(0, dy)
        else:
            self.line_number_area.update(0, rect.y(), self.line_number_area.width(), rect.height())

        if rect.contains(self.viewport().rect()):
            self.update_line_number_area_width(0)

    def resizeEvent(self, event):
        super().resizeEvent(event)
        cr = self.contentsRect()
        self.line_number_area.setGeometry(
            QRect(cr.left(), cr.top(), self.line_number_area_width(), cr.height())
        )

    def line_number_area_paint_event(self, event):
        if not self.show_line_numbers:
            return
        painter = QPainter(self.line_number_area)
        painter.fillRect(event.rect(), QColor(self.gutter_color))

        current_block = self.textCursor().blockNumber()
        block = self.firstVisibleBlock()
        block_number = block.blockNumber()
        top = round(self.blockBoundingGeometry(block).translated(self.contentOffset()).top())
        bottom = top + round(self.blockBoundingRect(block).height())

        while block.isValid() and top <= event.rect().bottom():
            if block.isVisible() and bottom >= event.rect().top():
                is_cur = block_number == current_block
                painter.setPen(QColor(self.accent_color) if is_cur else QColor(self.fg_color))
                f = QFont(self.font())
                f.setBold(is_cur or self.font().bold())
                painter.setFont(f)
                painter.drawText(
                    0,
                    top,
                    self.line_number_area.width() - 6,
                    self.fontMetrics().height(),
                    Qt.AlignRight,
                    str(block_number + 1),
                )
            block = block.next()
            top = bottom
            bottom = top + round(self.blockBoundingRect(block).height())
            block_number += 1

    def highlight_current_line(self):
        extra = []
        if not self.isReadOnly():
            sel = QTextEdit.ExtraSelection()
            sel.format.setBackground(QColor(self.line_color))
            sel.format.setProperty(QTextFormat.FullWidthSelection, True)
            sel.cursor = self.textCursor()
            sel.cursor.clearSelection()
            extra.append(sel)
        self.setExtraSelections(extra)

    def duplicate_current_line(self):
        cursor = self.textCursor()
        cursor.beginEditBlock()
        cursor.select(QTextCursor.LineUnderCursor)
        line_text = cursor.selectedText()
        cursor.movePosition(QTextCursor.EndOfLine)
        cursor.insertText("\n" + line_text)
        cursor.endEditBlock()

    def toggle_comment_selection(self):
        cursor = self.textCursor()
        start = cursor.selectionStart()
        end = cursor.selectionEnd()

        start_block = self.document().findBlock(start)
        end_block = self.document().findBlock(end)

        cursor.beginEditBlock()
        block = start_block
        while block.isValid() and block.blockNumber() <= end_block.blockNumber():
            c = QTextCursor(block)
            text = block.text()
            stripped = text.lstrip(" ")
            indent_len = len(text) - len(stripped)
            if stripped.startswith("# "):
                c.setPosition(block.position() + indent_len)
                c.movePosition(QTextCursor.Right, QTextCursor.KeepAnchor, 2)
                c.removeSelectedText()
            elif stripped.startswith("#"):
                c.setPosition(block.position() + indent_len)
                c.movePosition(QTextCursor.Right, QTextCursor.KeepAnchor, 1)
                c.removeSelectedText()
            else:
                c.setPosition(block.position() + indent_len)
                c.insertText("# ")
            if block == end_block:
                break
            block = block.next()
        cursor.endEditBlock()

    def keyPressEvent(self, event):
        if event.key() == Qt.Key_Tab and self.dev_highlight:
            self.insertPlainText("    ")
            return

        if event.key() in (Qt.Key_Return, Qt.Key_Enter) and self.auto_indent:
            cursor = self.textCursor()
            line_text = cursor.block().text()[: cursor.positionInBlock()]
            indent = "".join(ch for ch in line_text if ch in (" ", "\t"))
            extra_indent = "    " if line_text.rstrip().endswith(":") else ""
            super().keyPressEvent(event)
            self.insertPlainText(indent + extra_indent)
            return

        text = event.text()
        if self.auto_pairs and text in self.PAIRS:
            closing = self.PAIRS[text]
            cursor = self.textCursor()
            next_char = self.document().characterAt(cursor.position())
            if text in ('"', "'") and next_char == text:
                cursor.movePosition(QTextCursor.Right)
                self.setTextCursor(cursor)
                return
            super().keyPressEvent(event)
            self.insertPlainText(closing)
            c = self.textCursor()
            c.movePosition(QTextCursor.Left)
            self.setTextCursor(c)
            return

        super().keyPressEvent(event)

    def apply_editor_style(self, settings):
        theme_data = THEMES.get(settings.get("theme", "Skyblue Classic"), THEMES["Skyblue Classic"])
        self.bg_color = settings["bg_color"]
        self.fg_color = settings["fg_color"]
        self.gutter_color = theme_data["bg_gutter"]
        self.line_color = theme_data["bg_line"]
        self.accent_color = theme_data["accent"]
        self.show_line_numbers = settings["show_lines"]
        self.dev_highlight = settings["dev_highlight"]
        self.auto_pairs = settings["auto_pairs"]
        self.auto_indent = settings["auto_indent"]

        font = QFont(settings["font_family"], settings["font_size"])
        font.setBold(settings["bold"])
        font.setItalic(settings["italic"])
        self.setFont(font)

        self.setLineWrapMode(
            QPlainTextEdit.WidgetWidth if settings.get("word_wrap", True) else QPlainTextEdit.NoWrap
        )

        self.setStyleSheet(
            f"""
            QPlainTextEdit {{
                background-color: {self.bg_color};
                color: {self.fg_color};
                border: none;
                padding: 8px;
            }}
            """
        )
        if self.dev_highlight:
            self.highlighter.update_palette(theme_data)
            self.highlighter.setDocument(self.document())
        else:
            self.highlighter.setDocument(None)

        self.line_number_area.setVisible(self.show_line_numbers)
        self.update_line_number_area_width(0)
        self.line_number_area.update()
        self.highlight_current_line()


class CustomizeDialog(QDialog):
    """پنجره شخصی‌سازی پیشرفته با تم‌های دارک و لایت و تنظیمات متنوع."""

    def __init__(self, settings, parent=None):
        super().__init__(parent)
        self.settings = settings.copy()
        self.setWindowTitle("Customize - OPEN")
        self.resize(390, 510)
        self._build_ui()

    def _build_ui(self):
        layout = QVBoxLayout(self)

        # انتخاب تم آماده (Dark & Light)
        row_theme = QHBoxLayout()
        row_theme.addWidget(QLabel("Theme:"))
        self.combo_theme = QComboBox()
        self.combo_theme.addItems(list(THEMES.keys()))
        self.combo_theme.setCurrentText(self.settings.get("theme", "Skyblue Classic"))
        self.combo_theme.currentTextChanged.connect(self._on_theme_selected)
        row_theme.addWidget(self.combo_theme)
        layout.addLayout(row_theme)

        # فونت و اندازه
        row_font = QHBoxLayout()
        row_font.addWidget(QLabel("Font:"))
        self.combo_font = QComboBox()
        self.combo_font.addItems(["calibri", "Consolas", "Segoe UI", "Arial", "Fira Code", "JetBrains Mono"])
        self.combo_font.setCurrentText(self.settings["font_family"])
        row_font.addWidget(self.combo_font)
        layout.addLayout(row_font)

        row_size = QHBoxLayout()
        row_size.addWidget(QLabel("Font Size:"))
        self.spin_size = QSpinBox()
        self.spin_size.setRange(10, 32)
        self.spin_size.setValue(self.settings["font_size"])
        row_size.addWidget(self.spin_size)
        layout.addLayout(row_size)

        # شفافیت پنجره
        row_op = QHBoxLayout()
        self.lbl_opacity = QLabel(f"Opacity: {self.settings.get('opacity', 100)}%")
        self.slider_opacity = QSlider(Qt.Horizontal)
        self.slider_opacity.setRange(60, 100)
        self.slider_opacity.setValue(self.settings.get("opacity", 100))
        self.slider_opacity.valueChanged.connect(
            lambda v: self.lbl_opacity.setText(f"Opacity: {v}%")
        )
        row_op.addWidget(self.lbl_opacity)
        row_op.addWidget(self.slider_opacity)
        layout.addLayout(row_op)

        self.chk_bold = QCheckBox("Bold")
        self.chk_bold.setChecked(self.settings["bold"])
        layout.addWidget(self.chk_bold)

        self.chk_italic = QCheckBox("Italic")
        self.chk_italic.setChecked(self.settings["italic"])
        layout.addWidget(self.chk_italic)

        self.chk_wrap = QCheckBox("Word Wrap")
        self.chk_wrap.setChecked(self.settings.get("word_wrap", True))
        layout.addWidget(self.chk_wrap)

        self.chk_autosave = QCheckBox("Auto-Save (Every 30s when saved)")
        self.chk_autosave.setChecked(self.settings.get("auto_save", False))
        layout.addWidget(self.chk_autosave)

        self.chk_lines = QCheckBox("Show Line Numbers")
        self.chk_lines.setChecked(self.settings["show_lines"])
        layout.addWidget(self.chk_lines)

        self.chk_highlight = QCheckBox("Python Syntax Highlight")
        self.chk_highlight.setChecked(self.settings["dev_highlight"])
        layout.addWidget(self.chk_highlight)

        self.chk_pairs = QCheckBox("Auto-Close Brackets & Quotes")
        self.chk_pairs.setChecked(self.settings["auto_pairs"])
        layout.addWidget(self.chk_pairs)

        self.chk_indent = QCheckBox("Smart Auto-Indent")
        self.chk_indent.setChecked(self.settings["auto_indent"])
        layout.addWidget(self.chk_indent)

        btn_bg = QPushButton("Custom Background Color")
        btn_bg.clicked.connect(self._pick_bg)
        layout.addWidget(btn_bg)

        btn_fg = QPushButton("Custom Text Color")
        btn_fg.clicked.connect(self._pick_fg)
        layout.addWidget(btn_fg)

        btns = QHBoxLayout()
        btn_reset = QPushButton("Reset (Skyblue)")
        btn_reset.clicked.connect(self._reset)
        btn_ok = QPushButton("Apply")
        btn_ok.clicked.connect(self._save_and_close)
        btns.addWidget(btn_reset)
        btns.addWidget(btn_ok)
        layout.addLayout(btns)

    def _on_theme_selected(self, theme_name):
        t = THEMES.get(theme_name)
        if t:
            self.settings["theme"] = theme_name
            self.settings["bg_color"] = t["bg_editor"]
            self.settings["fg_color"] = t["fg_main"]

    def _pick_bg(self):
        color = QColorDialog.getColor(QColor(self.settings["bg_color"]), self, "Background Color")
        if color.isValid():
            self.settings["bg_color"] = color.name()

    def _pick_fg(self):
        color = QColorDialog.getColor(QColor(self.settings["fg_color"]), self, "Text Color")
        if color.isValid():
            self.settings["fg_color"] = color.name()

    def _reset(self):
        self.settings = DEFAULT_SETTINGS.copy()
        self.combo_theme.setCurrentText(self.settings["theme"])
        self.combo_font.setCurrentText(self.settings["font_family"])
        self.spin_size.setValue(self.settings["font_size"])
        self.slider_opacity.setValue(self.settings["opacity"])
        self.chk_bold.setChecked(self.settings["bold"])
        self.chk_italic.setChecked(self.settings["italic"])
        self.chk_wrap.setChecked(self.settings["word_wrap"])
        self.chk_autosave.setChecked(self.settings["auto_save"])
        self.chk_lines.setChecked(self.settings["show_lines"])
        self.chk_highlight.setChecked(self.settings["dev_highlight"])
        self.chk_pairs.setChecked(self.settings["auto_pairs"])
        self.chk_indent.setChecked(self.settings["auto_indent"])

    def _save_and_close(self):
        self.settings["theme"] = self.combo_theme.currentText()
        self.settings["font_family"] = self.combo_font.currentText()
        self.settings["font_size"] = self.spin_size.value()
        self.settings["opacity"] = self.slider_opacity.value()
        self.settings["bold"] = self.chk_bold.isChecked()
        self.settings["italic"] = self.chk_italic.isChecked()
        self.settings["word_wrap"] = self.chk_wrap.isChecked()
        self.settings["auto_save"] = self.chk_autosave.isChecked()
        self.settings["show_lines"] = self.chk_lines.isChecked()
        self.settings["dev_highlight"] = self.chk_highlight.isChecked()
        self.settings["auto_pairs"] = self.chk_pairs.isChecked()
        self.settings["auto_indent"] = self.chk_indent.isChecked()
        self.accept()


class TextEditor(QMainWindow):
    SNIPPETS = {
        "main": 'if __name__ == "__main__":\n    main()\n',
        "func": 'def greet(name: str) -> str:\n    return f"Hello, {name}!"\n',
        "class": 'class Item:\n    def __init__(self, name: str):\n        self.name = name\n',
        "try": 'try:\n    pass\nexcept Exception as e:\n    print("Error:", e)\n',
    }

    def __init__(self):
        super().__init__()

        self.setWindowTitle("OPEN")
        self.setGeometry(100, 100, 920, 700)

        self.settings = self._load_settings()
        self.text_area = EditorArea(self)
        self.file_path = None
        self.is_dirty = False
        self.process = None

        self.autosave_timer = QTimer(self)
        self.autosave_timer.setInterval(30000)
        self.autosave_timer.timeout.connect(self._auto_save_tick)

        self.init_ui()
        self.apply_settings()
        self.text_area.textChanged.connect(self._on_text_changed)
        self.text_area.textChanged.connect(self._update_status)
        self.text_area.cursorPositionChanged.connect(self._update_status)

    def _load_settings(self):
        data = DEFAULT_SETTINGS.copy()
        if os.path.exists(CONFIG_FILE):
            try:
                with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                    loaded = json.load(f)
                    if isinstance(loaded, dict):
                        data.update(loaded)
            except Exception:
                pass
        return data

    def _save_settings_to_disk(self):
        try:
            with open(CONFIG_FILE, "w", encoding="utf-8") as f:
                json.dump(self.settings, f, indent=2)
        except Exception:
            pass

    def _auto_save_tick(self):
        if self.settings.get("auto_save") and self.file_path and self.is_dirty:
            if self.save_file():
                self.statusbar.showMessage("Auto-saved", 2000)

    def init_ui(self):
        menubar = self.menuBar()
        file_menu = menubar.addMenu("File")
        edit_menu = menubar.addMenu("Edit")
        snippet_menu = menubar.addMenu("Snippets")
        custom_menu = menubar.addMenu("Customize")

        new_action = QAction(QIcon(), "New", self)
        new_action.setShortcut("Ctrl+N")
        new_action.triggered.connect(self.new_file)
        file_menu.addAction(new_action)

        open_action = QAction(QIcon(), "Open", self)
        open_action.setShortcut("Ctrl+O")
        open_action.triggered.connect(self.open_file)
        file_menu.addAction(open_action)

        save_action = QAction(QIcon(), "Save", self)
        save_action.setShortcut("Ctrl+S")
        save_action.triggered.connect(self.save_file)
        file_menu.addAction(save_action)

        save_as_action = QAction(QIcon(), "Save As...", self)
        save_as_action.triggered.connect(self.save_file_as)
        file_menu.addAction(save_as_action)

        exit_action = QAction(QIcon(), "Exit", self)
        exit_action.setShortcut("Ctrl+Q")
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)

        find_action = QAction(QIcon(), "Find & Replace", self)
        find_action.setShortcut("Ctrl+F")
        find_action.triggered.connect(self.toggle_find_bar)
        edit_menu.addAction(find_action)

        dup_action = QAction(QIcon(), "Duplicate Line (Ctrl+D)", self)
        dup_action.setShortcut("Ctrl+D")
        dup_action.triggered.connect(self.text_area.duplicate_current_line)
        edit_menu.addAction(dup_action)

        comment_action = QAction(QIcon(), "Toggle Comment (Ctrl+/)", self)
        comment_action.setShortcut("Ctrl+/")
        comment_action.triggered.connect(self.text_area.toggle_comment_selection)
        edit_menu.addAction(comment_action)

        clean_lines_action = QAction(QIcon(), "Clean Extra Blank Lines", self)
        clean_lines_action.triggered.connect(self.clean_extra_blank_lines)
        edit_menu.addAction(clean_lines_action)

        tabs_to_spaces_action = QAction(QIcon(), "Tabs to 4 Spaces", self)
        tabs_to_spaces_action.triggered.connect(self.tabs_to_spaces)
        edit_menu.addAction(tabs_to_spaces_action)

        run_action = QAction(QIcon(), "Run", self)
        run_action.setShortcut("Ctrl+R")
        run_action.triggered.connect(self.run_file)
        edit_menu.addAction(run_action)

        stop_action = QAction(QIcon(), "Stop", self)
        stop_action.triggered.connect(self.stop_file)
        edit_menu.addAction(stop_action)

        for key, label in [
            ("main", "if __name__ == '__main__'"),
            ("func", "def function(...)"),
            ("class", "class Item(...)"),
            ("try", "try / except"),
        ]:
            act = QAction(label, self)
            act.triggered.connect(lambda _chk, k=key: self.insert_snippet(k))
            snippet_menu.addAction(act)

        customize_action = QAction(QIcon(), "Customize UI", self)
        customize_action.triggered.connect(self.open_customizer)
        custom_menu.addAction(customize_action)

        toggle_dl_action = QAction(QIcon(), "Quick Dark / Light", self)
        toggle_dl_action.triggered.connect(self.quick_toggle_dark_light)
        custom_menu.addAction(toggle_dl_action)

        focus_action = QAction(QIcon(), "Focus Mode", self)
        focus_action.setCheckable(True)
        focus_action.setChecked(self.settings.get("focus_mode", False))
        focus_action.triggered.connect(self.toggle_focus_mode)
        custom_menu.addAction(focus_action)

        creator_action = QAction(QIcon(), "Creator", self)
        creator_action.triggered.connect(self.show_creator_dialog)
        custom_menu.addAction(creator_action)

        self.toolbar = self.addToolBar("Toolbar")
        self.toolbar.setMovable(False)
        for act in [
            new_action,
            open_action,
            save_action,
            save_as_action,
            find_action,
            run_action,
            stop_action,
            customize_action,
            toggle_dl_action,
            focus_action,
            creator_action,
        ]:
            self.toolbar.addAction(act)

        central_widget = QWidget()
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(10, 8, 10, 8)
        main_layout.setSpacing(8)

        # نوار دکمه‌های اصلی (Creator جایگزین Help in Web شد)
        self.button_bar_widget = QWidget()
        button_layout = QHBoxLayout(self.button_bar_widget)
        button_layout.setContentsMargins(0, 0, 0, 0)
        button_layout.setSpacing(8)

        self.btn_open = QPushButton("Open File")
        self.btn_open.setFont(QFont("calibri", 14, QFont.Bold))
        self.btn_open.clicked.connect(self.open_file)
        button_layout.addWidget(self.btn_open)

        self.btn_new = QPushButton("New File")
        self.btn_new.setFont(QFont("calibri", 14, QFont.Bold))
        self.btn_new.clicked.connect(self.new_file)
        button_layout.addWidget(self.btn_new)

        self.btn_creator = QPushButton("Creator")
        self.btn_creator.setFont(QFont("calibri", 14, QFont.Bold))
        self.btn_creator.clicked.connect(self.show_creator_dialog)
        button_layout.addWidget(self.btn_creator)

        # نوار اطلاعات فایل بالای ادیتور
        self.file_banner = QFrame()
        self.file_banner.setObjectName("fileBanner")
        banner_layout = QHBoxLayout(self.file_banner)
        banner_layout.setContentsMargins(10, 4, 10, 4)

        self.lbl_file_info = QLabel("Untitled  (Saved)")
        self.lbl_file_info.setFont(QFont("calibri", 11, QFont.Bold))

        self.btn_focus = QPushButton("Focus")
        self.btn_focus.setCheckable(True)
        self.btn_focus.setChecked(self.settings.get("focus_mode", False))
        self.btn_focus.clicked.connect(self.toggle_focus_mode)

        self.btn_toggle_term = QPushButton("Terminal")
        self.btn_toggle_term.setCheckable(True)
        self.btn_toggle_term.setChecked(False)
        self.btn_toggle_term.clicked.connect(self._toggle_terminal_visibility)

        banner_layout.addWidget(self.lbl_file_info)
        banner_layout.addStretch()
        banner_layout.addWidget(self.btn_focus)
        banner_layout.addWidget(self.btn_toggle_term)

        # نوار جستجو و جایگزینی
        self.find_bar = QFrame()
        self.find_bar.setObjectName("findBar")
        find_layout = QHBoxLayout(self.find_bar)
        find_layout.setContentsMargins(8, 5, 8, 5)
        find_layout.setSpacing(6)
        self.txt_find = QLineEdit()
        self.txt_find.setPlaceholderText("Find...")
        self.txt_replace = QLineEdit()
        self.txt_replace.setPlaceholderText("Replace with...")
        btn_find_next = QPushButton("Find Next")
        btn_replace_one = QPushButton("Replace")
        btn_close_find = QPushButton("✕")
        btn_find_next.clicked.connect(self.find_next)
        btn_replace_one.clicked.connect(self.replace_one)
        btn_close_find.clicked.connect(lambda: self.find_bar.setVisible(False))
        for w in [self.txt_find, btn_find_next, self.txt_replace, btn_replace_one, btn_close_find]:
            find_layout.addWidget(w)
        self.find_bar.setVisible(False)
        QShortcut(QKeySequence("Ctrl+F"), self, self.toggle_find_bar)

        # قاب ادیتور
        editor_card = QFrame()
        editor_card.setObjectName("editorCard")
        editor_layout = QVBoxLayout(editor_card)
        editor_layout.setContentsMargins(2, 2, 2, 2)
        editor_layout.setSpacing(0)
        editor_layout.addWidget(self.file_banner)
        editor_layout.addWidget(self.find_bar)
        editor_layout.addWidget(self.text_area)

        # قاب ترمینال تعاملی پایین
        self.terminal_panel = QFrame()
        self.terminal_panel.setObjectName("terminalPanel")
        term_panel_layout = QVBoxLayout(self.terminal_panel)
        term_panel_layout.setContentsMargins(6, 6, 6, 6)
        term_panel_layout.setSpacing(6)

        term_header = QHBoxLayout()
        self.lbl_term_status = QLabel("● TERMINAL (Idle)")
        self.lbl_term_status.setFont(QFont("Consolas", 10, QFont.Bold))
        self.btn_term_stop = QPushButton("Stop")
        self.btn_term_stop.clicked.connect(self.stop_file)
        self.btn_clear_out = QPushButton("Clear")
        self.btn_clear_out.clicked.connect(self._clear_output)
        term_header.addWidget(self.lbl_term_status)
        term_header.addStretch()
        term_header.addWidget(self.btn_term_stop)
        term_header.addWidget(self.btn_clear_out)

        self.terminal = InteractiveTerminal()
        self.terminal.setMinimumHeight(130)

        term_input_row = QHBoxLayout()
        term_input_row.setSpacing(6)
        self.txt_term_input = QLineEdit()
        self.txt_term_input.setPlaceholderText("Type input() answer here and press Enter...")
        self.txt_term_input.returnPressed.connect(self._send_from_input_box)
        self.btn_send_input = QPushButton("Send")
        self.btn_send_input.clicked.connect(self._send_from_input_box)
        term_input_row.addWidget(self.txt_term_input)
        term_input_row.addWidget(self.btn_send_input)

        term_panel_layout.addLayout(term_header)
        term_panel_layout.addWidget(self.terminal)
        term_panel_layout.addLayout(term_input_row)
        self.terminal_panel.setVisible(False)

        self.splitter = QSplitter(Qt.Vertical)
        self.splitter.addWidget(editor_card)
        self.splitter.addWidget(self.terminal_panel)
        self.splitter.setSizes([460, 170])

        self.progressbar = QProgressBar()
        self.progressbar.setRange(0, 0)
        self.progressbar.setFixedHeight(8)
        self.progressbar.setTextVisible(False)
        self.progressbar.setVisible(False)

        main_layout.addWidget(self.button_bar_widget)
        main_layout.addWidget(self.splitter)
        main_layout.addWidget(self.progressbar)

        self.setCentralWidget(central_widget)

        self.statusbar = self.statusBar()
        self._update_status()

    def show_creator_dialog(self):
        dlg = CreatorDialog(self)
        dlg.exec_()

    def insert_snippet(self, key):
        code = self.SNIPPETS.get(key)
        if code:
            self.text_area.insertPlainText(code)
            self.text_area.setFocus()

    def quick_toggle_dark_light(self):
        cur_theme = THEMES.get(self.settings.get("theme", "Skyblue Classic"), THEMES["Skyblue Classic"])
        target_name = "Daylight Crisp" if cur_theme["is_dark"] else "Midnight Neon"
        t = THEMES[target_name]
        self.settings["theme"] = target_name
        self.settings["bg_color"] = t["bg_editor"]
        self.settings["fg_color"] = t["fg_main"]
        self.apply_settings()
        self._save_settings_to_disk()
        self.statusbar.showMessage(f"Switched to {target_name}", 2500)

    def clean_extra_blank_lines(self):
        lines = self.text_area.toPlainText().splitlines()
        cleaned = []
        prev_blank = False
        for line in lines:
            is_blank = line.strip() == ""
            if is_blank and prev_blank:
                continue
            cleaned.append(line)
            prev_blank = is_blank
        self.text_area.setPlainText("\n".join(cleaned))
        self.statusbar.showMessage("Extra blank lines cleaned", 2500)

    def tabs_to_spaces(self):
        text = self.text_area.toPlainText().replace("\t", "    ")
        self.text_area.setPlainText(text)
        self.statusbar.showMessage("Converted tabs to 4 spaces", 2500)

    def toggle_focus_mode(self, checked):
        self.settings["focus_mode"] = bool(checked)
        self.btn_focus.setChecked(bool(checked))
        self.button_bar_widget.setVisible(not checked)
        self.toolbar.setVisible(not checked)
        if checked:
            self.terminal_panel.setVisible(False)
            self.btn_toggle_term.setChecked(False)
        self._save_settings_to_disk()
        self.statusbar.showMessage("Focus Mode ON" if checked else "Focus Mode OFF", 2500)

    def _toggle_terminal_visibility(self, checked):
        self.terminal_panel.setVisible(bool(checked))

    def _send_from_input_box(self):
        val = self.txt_term_input.text()
        self.txt_term_input.clear()
        if self.process and self.process.state() != QProcess.NotRunning:
            self.terminal.append_output(val + "\n")
            self.process.write((val + "\n").encode("utf-8"))

    def toggle_find_bar(self):
        visible = not self.find_bar.isVisible()
        self.find_bar.setVisible(visible)
        if visible:
            self.txt_find.setFocus()

    def find_next(self):
        query = self.txt_find.text()
        if not query:
            return
        found = self.text_area.find(query)
        if not found:
            cursor = self.text_area.textCursor()
            cursor.movePosition(QTextCursor.Start)
            self.text_area.setTextCursor(cursor)
            self.text_area.find(query)

    def replace_one(self):
        cursor = self.text_area.textCursor()
        if cursor.hasSelection() and cursor.selectedText() == self.txt_find.text():
            cursor.insertText(self.txt_replace.text())
        self.find_next()

    def _clear_output(self):
        self.terminal.clear()

    def apply_settings(self):
        t = THEMES.get(self.settings.get("theme", "Skyblue Classic"), THEMES["Skyblue Classic"])
        bg_main = t["bg_main"]
        bg_panel = t["bg_panel"]
        fg_main = t["fg_main"]
        fg_muted = t["fg_muted"]
        border = t["border"]
        btn_bg = t["btn_bg"]
        btn_hover = t["btn_hover"]
        accent = t["accent"]

        self.setWindowOpacity(self.settings.get("opacity", 100) / 100.0)

        if self.settings.get("auto_save", False):
            self.autosave_timer.start()
        else:
            self.autosave_timer.stop()

        self.setStyleSheet(
            f"""
            QMainWindow {{
                background-color: {bg_main};
                color: {fg_main};
            }}
            QMenuBar, QMenu, QToolBar, QStatusBar {{
                background-color: {bg_panel};
                color: {fg_main};
            }}
            QFrame#editorCard, QFrame#fileBanner, QFrame#findBar {{
                background-color: {bg_panel};
                border: 1px solid {border};
                border-radius: 6px;
            }}
            QFrame#editorCard QLabel, QFrame#fileBanner QLabel {{
                color: {fg_main};
            }}
            QFrame#terminalPanel {{
                background-color: #0B1320;
                border: 1px solid #1E293B;
                border-radius: 6px;
            }}
            QFrame#terminalPanel QLabel {{
                color: #93C5FD;
            }}
            QPlainTextEdit {{
                background-color: #0B1320;
                color: #E2E8F0;
                border: 1px solid #1E293B;
                border-radius: 4px;
                padding: 6px;
            }}
            QLineEdit {{
                background-color: #FFFFFF;
                color: #0F172A;
                border: 1px solid #64748B;
                border-radius: 4px;
                padding: 4px 8px;
            }}
            QPushButton {{
                background-color: {btn_bg};
                color: {fg_main};
                border: 1px solid {border};
                border-radius: 6px;
                padding: 5px 12px;
            }}
            QPushButton:hover {{
                background-color: {btn_hover};
            }}
            QPushButton:pressed, QPushButton:checked {{
                background-color: {accent};
                color: #FFFFFF;
            }}
            QSplitter::handle {{
                background-color: {border};
                height: 5px;
                margin: 2px 0px;
                border-radius: 2px;
            }}
            """
        )
        self.text_area.apply_editor_style(self.settings)
        if self.settings.get("focus_mode", False):
            self.toggle_focus_mode(True)
        self._update_status()

    def open_customizer(self):
        dlg = CustomizeDialog(self.settings, self)
        if dlg.exec_() == QDialog.Accepted:
            self.settings = dlg.settings
            self.apply_settings()
            self._save_settings_to_disk()
            self.statusbar.showMessage("Customization applied & saved", 3000)

    def _on_text_changed(self):
        self.is_dirty = True

    def _update_status(self):
        cursor = self.text_area.textCursor()
        line = cursor.blockNumber() + 1
        col = cursor.columnNumber() + 1
        full_text = self.text_area.toPlainText()
        words = len(full_text.split())
        chars = len(full_text)
        read_min = max(1, round(words / 200)) if words > 0 else 0
        dirty_mark = " * (Unsaved)" if self.is_dirty else " (Saved)"
        fname = os.path.basename(self.file_path) if self.file_path else "Untitled"
        theme_name = self.settings.get("theme", "Skyblue Classic")
        if hasattr(self, "lbl_file_info"):
            self.lbl_file_info.setText(f"{fname}{dirty_mark}")
        if hasattr(self, "statusbar"):
            self.statusbar.showMessage(
                f"{theme_name}  |  Ln {line}, Col {col}  |  Words: {words} (~{read_min}m read)  |  Chars: {chars}"
            )

    def _confirm_discard_if_dirty(self):
        if not self.is_dirty:
            return True
        reply = QMessageBox.question(
            self,
            "Unsaved Changes",
            "Do you want to save your changes first?",
            QMessageBox.Save | QMessageBox.Discard | QMessageBox.Cancel,
        )
        if reply == QMessageBox.Save:
            return self.save_file()
        return reply == QMessageBox.Discard

    def new_file(self):
        if not self._confirm_discard_if_dirty():
            return
        self.text_area.clear()
        self.file_path = None
        self.is_dirty = False
        self.setWindowTitle("New File - OPEN")
        self._update_status()

    def open_file(self):
        if not self._confirm_discard_if_dirty():
            return
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Open File",
            "",
            "Python Files (*.py);;Text Files (*.txt);;All Files (*.*)",
        )
        if file_path:
            try:
                with open(file_path, "r", encoding="utf-8", errors="replace") as file:
                    content = file.read()
                self.text_area.setPlainText(content)
                self.file_path = file_path
                self.is_dirty = False
                self.setWindowTitle(os.path.basename(file_path) + " - OPEN")
                self._update_status()
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Could not open file: {e}")

    def save_file(self):
        if self.file_path:
            try:
                with open(self.file_path, "w", encoding="utf-8") as file:
                    file.write(self.text_area.toPlainText())
                self.is_dirty = False
                self._update_status()
                self.statusbar.showMessage("Saved", 2500)
                return True
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Could not save file: {e}")
                return False
        return self.save_file_as()

    def save_file_as(self):
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Save As",
            "",
            "Python Files (*.py);;Text Files (*.txt);;All Files (*.*)",
        )
        if file_path:
            self.file_path = file_path
            if self.save_file():
                self.setWindowTitle(os.path.basename(file_path) + " - OPEN")
                return True
        return False

    def run_file(self):
        if not self.file_path:
            QMessageBox.information(self, "Info", "Please save the file first.")
            return
        if self.is_dirty:
            if not self.save_file():
                return
        if self.process and self.process.state() != QProcess.NotRunning:
            QMessageBox.warning(self, "Running", "A script is already running.")
            return

        self.terminal.clear()
        self.terminal_panel.setVisible(True)
        self.btn_toggle_term.setChecked(True)
        self.lbl_term_status.setText("● TERMINAL (Running)")
        self.progressbar.setVisible(True)
        self.statusbar.showMessage("Running...")

        self.process = QProcess(self)
        self.process.setProcessChannelMode(QProcess.MergedChannels)
        self.process.readyReadStandardOutput.connect(self._on_process_output)
        self.process.finished.connect(self._on_process_finished)
        self.process.start(sys.executable, ["-u", self.file_path])
        self.terminal.attach_process(self.process)
        self.terminal.append_output(f">>> Running: {self.file_path}\n")

    def _on_process_output(self):
        if self.process:
            text = bytes(self.process.readAllStandardOutput()).decode("utf-8", errors="replace")
            self.terminal.append_output(text)

    def _on_process_finished(self, exit_code, _status):
        self.progressbar.setVisible(False)
        self.terminal.detach_process()
        self.lbl_term_status.setText(f"○ TERMINAL (Exit {exit_code})")
        self.terminal.append_output(f"\n[Exit code: {exit_code}]\n")
        self._update_status()

    def stop_file(self):
        if self.process and self.process.state() != QProcess.NotRunning:
            self.process.kill()

    def closeEvent(self, event):
        if self._confirm_discard_if_dirty():
            self.stop_file()
            event.accept()
        else:
            event.ignore()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    editor = TextEditor()
    editor.show()
    sys.exit(app.exec_())