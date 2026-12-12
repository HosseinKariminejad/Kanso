<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 148" width="100%" role="img" aria-label="OPEN Studio Banner">
  <defs>
    <linearGradient id="skyGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0B0F19"/>
      <stop offset="65%" stop-color="#0F172A"/>
      <stop offset="100%" stop-color="#0284C7" stop-opacity="0.28"/>
    </linearGradient>
    <linearGradient id="accentLine" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#06B6D4"/>
      <stop offset="50%" stop-color="#38BDF8"/>
      <stop offset="100%" stop-color="#0284C7"/>
    </linearGradient>
  </defs>
  <rect width="920" height="148" rx="10" fill="url(#skyGrad)"/>
  <rect x="0.75" y="0.75" width="918.5" height="146.5" rx="9.25" fill="none" stroke="#1E293B" stroke-width="1.5"/>
  <rect x="36" y="34" width="4" height="80" rx="2" fill="url(#accentLine)"/>
  <text x="56" y="54" fill="#38BDF8" font-family="Consolas, 'Courier New', monospace" font-size="12" font-weight="700" letter-spacing="2.5">OPEN STUDIO · DESKTOP EDITOR</text>
  <text x="56" y="92" fill="#F8FAFC" font-family="Calibri, 'Segoe UI', Arial, sans-serif" font-size="34" font-weight="700">OPEN</text>
  <text x="158" y="92" fill="#94A3B8" font-family="Calibri, 'Segoe UI', Arial, sans-serif" font-size="20" font-weight="400">Code &amp; Note Editor with Interactive Runner</text>
  <text x="56" y="120" fill="#7DD3FC" font-family="Consolas, 'Courier New', monospace" font-size="12">PyQt5 · QProcess Interactive I/O · 6 Built-in Themes · Focus Mode · JSON Persistence</text>
</svg>

# OPEN

[![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=flat-square)](https://www.python.org/)
[![GUI Framework](https://img.shields.io/badge/GUI-PyQt5-41CD52?style=flat-square)](https://pypi.org/project/PyQt5/)
[![Config](https://img.shields.io/badge/Config-JSON-0284C7?style=flat-square)](https://www.json.org/)
[![Status](https://img.shields.io/badge/Build-Desktop%20App-0F172A?style=flat-square)](#overview)

**OPEN** is a single-file desktop code and note editor built with **PyQt5**, combining customizable light/dark themes, Python syntax highlighting, editing helpers, focus mode, and an interactive bottom terminal powered by `QProcess` for running scripts that accept `input()`.

---

## Overview

Implemented in `notepad(good,pyqt5).py` (`TextEditor`, window title `OPEN`, default geometry `100, 100, 920, 700`), the application provides file management (`New`, `Open`, `Save`, `Save As...`, `Exit`), search/replace, code snippets, and live Python execution (`python -u <file_path>`). Created by **Hossein Kariminejad** (`CreatorDialog`).

---

## Visual & UX Highlights

* **Six Curated Themes & Quick Dark/Light Toggle:** Switch across light and dark palettes via `CustomizeDialog` or jump between `Daylight Crisp` and `Midnight Neon` using **Quick Dark / Light**.
* **Focus Mode:** Hides the top action button bar, toolbar, and terminal panel while persisting `focus_mode` to disk.
* **Window Opacity & Auto-Save:** Adjust window opacity (`60%`–`100%`) and enable a `30000` ms (`30s`) auto-save timer (`QTimer`) for already-saved files with dirty changes.
* **Live Editor Telemetry:** Displays current file name, saved/unsaved (`*`) state, cursor `Ln` and `Col`, word count, estimated reading time (`round(words / 200)` minutes, minimum `1` when words > `0`), and character count.

---

## Architecture

```mermaid
flowchart TB
    subgraph MainWindow["TextEditor (QMainWindow)"]
        MenuBar["Menu & Toolbar\nFile · Edit · Snippets · Customize"]
        ButtonBar["Quick Bar\nOpen File · New File · Creator"]
        Splitter["Vertical QSplitter"]
        Status["StatusBar & QTimer (30s Auto-Save)"]
    end

    subgraph EditorCard["Editor Card"]
        Banner["File Banner\nName/Dirty · Focus · Terminal"]
        FindBar["Find & Replace Bar\nFind Next · Replace"]
        Editor["EditorArea (QPlainTextEdit)\nLineNumberArea · SimplePythonHighlighter"]
    end

    subgraph TermPanel["Terminal Panel"]
        Term["InteractiveTerminal (QPlainTextEdit)"]
        InputBox["Line Input + Send Button"]
        Proc["QProcess (sys.executable -u)"]
    end

    subgraph DialogsAndConfig["Dialogs & Persistence"]
        CustDlg["CustomizeDialog"]
        CreatorDlg["CreatorDialog"]
        Cfg["~/.open_editor_config.json"]
    end

    MenuBar --> Splitter
    ButtonBar --> Splitter
    Splitter --> EditorCard
    Splitter --> TermPanel
    Editor --> Highlighter["SimplePythonHighlighter"]
    Editor --> Gutter["LineNumberArea"]
    Term <--> Proc
    InputBox --> Proc
    CustDlg --> Cfg
    Cfg --> MainWindow
    MenuBar --> CustDlg
    MenuBar --> CreatorDlg
    ButtonBar --> CreatorDlg
```

---

## Features

### Editor & Code Assistance (`EditorArea` & `TextEditor`)
* **Line Numbers & Current Line Highlight:** Optional left gutter (`LineNumberArea`) with active-line accent coloring and full-width current-line highlight (`highlight_current_line`).
* **Python Syntax Highlighting (`SimplePythonHighlighter`):** Highlights Python keywords, built-in names (`print`, `len`, `range`, `open`, `int`, `str`, `float`, `list`, `dict`, `set`, `type`, `input`), single/double-quoted strings, `#` comments, and numbers using theme palette colors.
* **Smart Editing Helpers:**
  * Auto-pairs `()`, `[]`, `{}`, `""`, and `''` (including skipping over a matching closing quote).
  * Smart auto-indent on Enter/Return, preserving indentation and adding 4 spaces after lines ending with `:`.
  * `Tab` inserts 4 spaces when `dev_highlight` is enabled; **Tabs to 4 Spaces** converts `\t` across the document.
  * **Duplicate Line** (`duplicate_current_line`), **Toggle Comment** (`toggle_comment_selection` using `# ` / `#`), and **Clean Extra Blank Lines** (collapses consecutive blank lines).
* **Built-in Code Snippets (`SNIPPETS`):** Inserts `main`, `func`, `class`, or `try` templates from the `Snippets` menu.

### Themes (`THEMES`)

| Theme Name | Dark Mode | Editor BG | Main FG | Accent |
| :--- | :---: | :--- | :--- | :--- |
| `Skyblue Classic` | No | `skyblue` | `#000000` | `#0284C7` |
| `Daylight Crisp` | No | `#FFFFFF` | `#0F172A` | `#2563EB` |
| `Sunset Amber` | No | `#FFFBEB` | `#1C1917` | `#B45309` |
| `Midnight Neon` | Yes | `#0F172A` | `#F8FAFC` | `#06B6D4` |
| `Nord Slate` | Yes | `#2E3440` | `#ECEFF4` | `#88C0D0` |
| `OLED Obsidian` | Yes | `#050505` | `#FAFAFA` | `#F472B6` |

### Interactive Script Execution (`InteractiveTerminal` & `QProcess`)
* Saves unsaved changes to a saved file before launching `sys.executable -u <file_path>` with `QProcess.MergedChannels` and an indeterminate `QProgressBar`.
* Supports interactive `input()` responses either directly inside the terminal after `input_start_pos` (guarding against backspacing or moving left past the prompt boundary) or via the bottom input box + **Send** button.
* Allows terminating a running process via **Stop** (`process.kill()`) or clearing terminal text via **Clear**.

---

## Installation & Dependencies

* **Python:** Standard library modules used are `json`, `os`, and `sys`.
* **GUI Dependency:** `PyQt5` (`QtCore`, `QtGui`, `QtWidgets`).

```bash
pip install PyQt5
python "notepad(good,pyqt5).py"
```

---

## Usage, Shortcuts & Commands

### Keyboard Shortcuts

| Shortcut | Action |
| :--- | :--- |
| `Ctrl+N` | New File |
| `Ctrl+O` | Open File |
| `Ctrl+S` | Save File |
| `Ctrl+Q` | Exit Application |
| `Ctrl+F` | Toggle Find & Replace Bar |
| `Ctrl+D` | Duplicate Current Line |
| `Ctrl+/` | Toggle Comment on Selection/Line |
| `Ctrl+R` | Save (if dirty) and Run Current Saved File |

### Menu & Bar Controls
* **File:** `New`, `Open`, `Save`, `Save As...`, `Exit` (supports `*.py`, `*.txt`, and `*.*` file dialogs with unsaved-change confirmation prompts).
* **Edit:** `Find & Replace` (`Find Next`, `Replace`), `Duplicate Line (Ctrl+D)`, `Toggle Comment (Ctrl+/)`, `Clean Extra Blank Lines`, `Tabs to 4 Spaces`, `Run`, `Stop`.
* **Snippets:** `if __name__ == '__main__'`, `def function(...)`, `class Item(...)`, `try / except`.
* **Customize:** `Customize UI`, `Quick Dark / Light`, `Focus Mode`, `Creator`.
* **Quick Bar & File Banner:** `Open File`, `New File`, `Creator`, `Focus`, and `Terminal`.

---

## Persistence & File Layout

| Path | Type | Purpose |
| :--- | :--- | :--- |
| `notepad(good,pyqt5).py` | Source file | Complete application containing `CreatorDialog`, `InteractiveTerminal`, `SimplePythonHighlighter`, `LineNumberArea`, `EditorArea`, `CustomizeDialog`, and `TextEditor`. |
| `~/.open_editor_config.json` | JSON config | Persisted user settings loaded on startup and written when customization or focus mode changes. |

### Persisted Settings (`DEFAULT_SETTINGS`)

| Key | Default | Notes |
| :--- | :--- | :--- |
| `theme` | `"Skyblue Classic"` | Key in `THEMES` |
| `font_family` | `"calibri"` | Choices in `CustomizeDialog`: `calibri`, `Consolas`, `Segoe UI`, `Arial`, `Fira Code`, `JetBrains Mono` |
| `font_size` | `15` | Range `10`–`32` |
| `bold` | `True` | Editor font bold flag |
| `italic` | `True` | Editor font italic flag |
| `bg_color` | `"skyblue"` | Editor background color |
| `fg_color` | `"#000000"` | Editor text color |
| `opacity` | `100` | Window opacity percentage (`60`–`100`) |
| `word_wrap` | `True` | `WidgetWidth` vs `NoWrap` |
| `auto_save` | `False` | Auto-saves every `30s` when `file_path` is set and `is_dirty` is `True` |
| `show_lines` | `True` | Toggles `LineNumberArea` |
| `dev_highlight` | `True` | Toggles `SimplePythonHighlighter` and 4-space `Tab` |
| `auto_pairs` | `True` | Auto-closes brackets and quotes |
| `auto_indent` | `True` | Smart auto-indentation on newline |
| `focus_mode` | `False` | Hides button bar, toolbar, and terminal |