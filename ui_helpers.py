# file: ui_helpers.py
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QFrame,
    QTableWidget,
    QHeaderView,
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon


def style_table(table: QTableWidget, action_column_index: int | None = None) -> QTableWidget:
    """Apply standard table styling and row-height for all data tables."""
    table.verticalHeader().setVisible(False)
    table.verticalHeader().setDefaultSectionSize(48)
    table.verticalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Fixed)
    table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
    table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
    table.setAlternatingRowColors(True)
    table.setShowGrid(False)
    table.setLayoutDirection(Qt.LayoutDirection.RightToLeft)

    if action_column_index is not None and 0 <= action_column_index < table.columnCount():
        table.horizontalHeader().setSectionResizeMode(
            action_column_index, QHeaderView.ResizeMode.ResizeToContents
        )

    table.horizontalHeader().setDefaultAlignment(Qt.AlignmentFlag.AlignCenter)
    return table


def create_page_header(title: str, subtitle: str = None) -> QWidget:
    """Creates a consistent page header with title and optional subtitle."""
    header = QWidget()
    layout = QVBoxLayout(header)
    layout.setContentsMargins(0, 0, 0, 8)
    layout.setSpacing(4)

    title_label = QLabel(title, objectName="pageTitleLabel")
    layout.addWidget(title_label, 0, Qt.AlignmentFlag.AlignRight)

    if subtitle:
        subtitle_label = QLabel(subtitle, objectName="pageSubtitleLabel")
        layout.addWidget(subtitle_label, 0, Qt.AlignmentFlag.AlignRight)

    return header


def create_toolbar(search_placeholder: str = "", add_button: QPushButton = None) -> QWidget:
    """Creates a search + action toolbar row."""
    toolbar = QWidget()
    layout = QHBoxLayout(toolbar)
    layout.setContentsMargins(0, 0, 0, 0)
    layout.setSpacing(12)

    if search_placeholder:
        search = QLineEdit(placeholderText=search_placeholder, objectName="searchInput")
        search.setMinimumWidth(280)
        layout.addWidget(search, 1)
    else:
        search = None
        layout.addStretch(1)

    if add_button:
        layout.addWidget(add_button)

    toolbar.search_input = search
    return toolbar


def create_content_wrapper() -> tuple[QWidget, QVBoxLayout]:
    """Returns a content wrapper widget with standard page margins."""
    wrapper = QWidget()
    layout = QVBoxLayout(wrapper)
    layout.setContentsMargins(28, 24, 28, 24)
    layout.setSpacing(16)
    return wrapper, layout


def create_section_label(text: str) -> QLabel:
    return QLabel(text, objectName="menuSectionLabel")


def create_menu_separator() -> QFrame:
    sep = QFrame(objectName="menuSeparator")
    sep.setFrameShape(QFrame.Shape.HLine)
    sep.setFixedHeight(1)
    return sep
