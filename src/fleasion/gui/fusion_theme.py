"""Crovane's crisp Fusion widget presentation."""

from __future__ import annotations

from PySide6.QtGui import QColor, QPalette


def _hex(color: QColor) -> str:
    """Return a palette color as a stylesheet-safe hex value."""
    return color.name(QColor.NameFormat.HexRgb)


def _wash(color: QColor, alpha: int) -> str:
    """Return a restrained accent wash for hover and selection states."""
    return f'rgba({color.red()}, {color.green()}, {color.blue()}, {alpha})'


def fusion_stylesheet(palette: QPalette) -> str:
    """Build the Fusion presentation from the active palette and accent."""
    window = _hex(palette.color(QPalette.ColorRole.Window))
    base = _hex(palette.color(QPalette.ColorRole.Base))
    surface = _hex(palette.color(QPalette.ColorRole.Button))
    text = _hex(palette.color(QPalette.ColorRole.WindowText))
    border = _hex(palette.color(QPalette.ColorRole.Mid))
    accent_color = palette.color(QPalette.ColorRole.Highlight)
    accent = _hex(accent_color)
    on_accent = _hex(palette.color(QPalette.ColorRole.HighlightedText))
    hover = _wash(accent_color, 24)
    selected = _wash(accent_color, 42)

    return f"""
QMainWindow, QDialog {{
    background-color: {window};
    color: {text};
}}
QFrame#DashboardNavigation {{
    background-color: {surface};
    border: 1px solid {border};
    border-radius: 12px;
}}
QToolButton#DashboardNavToggle, QToolButton#DashboardNavItem {{
    min-height: 34px;
    padding: 4px 10px;
    text-align: left;
    border: 1px solid transparent;
    border-radius: 8px;
}}
QToolButton#DashboardNavToggle:hover, QToolButton#DashboardNavItem:hover {{
    background-color: {hover};
    border-color: {border};
}}
QToolButton#DashboardNavItem:checked {{
    color: {accent};
    background-color: {selected};
    border-color: {accent};
    font-weight: 600;
}}
QPushButton, QToolButton {{
    min-height: 28px;
    padding: 4px 12px;
    color: {text};
    background-color: {surface};
    border: 1px solid {border};
    border-radius: 8px;
}}
QPushButton:hover, QToolButton:hover {{
    background-color: {hover};
    border-color: {accent};
}}
QPushButton:pressed, QToolButton:pressed {{
    background-color: {selected};
}}
QPushButton:checked, QToolButton:checked {{
    color: {on_accent};
    background-color: {accent};
    border-color: {accent};
}}
QPushButton:default {{
    color: {on_accent};
    background-color: {accent};
    border-color: {accent};
    font-weight: 600;
}}
QPushButton:disabled, QToolButton:disabled {{
    color: {border};
}}
QLineEdit, QComboBox, QSpinBox, QDoubleSpinBox, QDateEdit, QTimeEdit,
QDateTimeEdit, QPlainTextEdit, QTextEdit {{
    color: {text};
    background-color: {base};
    border: 1px solid {border};
    border-radius: 7px;
    padding: 5px 8px;
    selection-background-color: {accent};
    selection-color: {on_accent};
}}
QLineEdit:focus, QComboBox:focus, QSpinBox:focus, QDoubleSpinBox:focus,
QDateEdit:focus, QTimeEdit:focus, QDateTimeEdit:focus,
QPlainTextEdit:focus, QTextEdit:focus {{
    border: 1px solid {accent};
}}
QComboBox::drop-down, QDateEdit::drop-down, QTimeEdit::drop-down,
QDateTimeEdit::drop-down {{
    width: 24px;
    border-left: 1px solid {border};
}}
QTabWidget::pane {{
    border: 1px solid {border};
    border-radius: 10px;
    top: -1px;
}}
QTabBar::tab {{
    min-height: 28px;
    padding: 5px 12px;
    margin-right: 3px;
    color: {text};
    background-color: transparent;
    border: 0;
    border-bottom: 2px solid transparent;
}}
QTabBar::tab:hover {{
    background-color: {hover};
}}
QTabBar::tab:selected {{
    color: {accent};
    background-color: {selected};
    border-bottom: 2px solid {accent};
    font-weight: 600;
}}
QGroupBox {{
    margin-top: 15px;
    padding: 13px 10px 8px;
    border: 1px solid {border};
    border-radius: 10px;
    font-weight: 600;
}}
QGroupBox::title {{
    subcontrol-origin: margin;
    left: 12px;
    padding: 0 5px;
}}
QTableView, QTreeView, QListView {{
    background-color: {base};
    alternate-background-color: {window};
    border: 1px solid {border};
    border-radius: 8px;
    gridline-color: {border};
    selection-background-color: {selected};
    selection-color: {text};
    outline: 0;
}}
QHeaderView::section {{
    padding: 6px 8px;
    color: {text};
    background-color: {surface};
    border: 0;
    border-bottom: 1px solid {border};
    font-weight: 600;
}}
QMenu {{
    padding: 5px;
    color: {text};
    background-color: {base};
    border: 1px solid {border};
    border-radius: 9px;
}}
QMenu::item {{
    padding: 6px 24px 6px 10px;
    border-radius: 5px;
}}
QMenu::item:selected {{
    color: {text};
    background-color: {selected};
}}
QCheckBox::indicator, QRadioButton::indicator {{
    width: 16px;
    height: 16px;
    background-color: {base};
    border: 1px solid {border};
    border-radius: 5px;
}}
QRadioButton::indicator {{
    border-radius: 9px;
}}
QCheckBox::indicator:checked, QRadioButton::indicator:checked {{
    background-color: {accent};
    border: 1px solid {accent};
}}
QScrollBar:vertical {{
    width: 9px;
    margin: 2px;
    background: transparent;
}}
QScrollBar:horizontal {{
    height: 9px;
    margin: 2px;
    background: transparent;
}}
QScrollBar::handle:vertical, QScrollBar::handle:horizontal {{
    min-width: 24px;
    min-height: 24px;
    background-color: {border};
    border-radius: 4px;
}}
QScrollBar::handle:vertical:hover, QScrollBar::handle:horizontal:hover {{
    background-color: {accent};
}}
QScrollBar::add-line, QScrollBar::sub-line {{
    width: 0;
    height: 0;
    background: transparent;
}}
QScrollBar::add-page, QScrollBar::sub-page {{
    background: transparent;
}}
""".strip()
