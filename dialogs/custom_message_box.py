# file: dialogs/custom_message_box.py
from PySide6.QtWidgets import QDialog, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QFrame
from PySide6.QtCore import Qt
from PySide6.QtGui import QCursor


class CustomMessageBox(QDialog):
    def __init__(self, title, message, parent=None):
        super().__init__(parent)
        self.setWindowTitle(title)
        self.setModal(True)
        self.setObjectName("confirmDialog")
        self.setMinimumWidth(400)

        layout = QVBoxLayout(self)
        layout.setSpacing(0)
        layout.setContentsMargins(0, 0, 0, 0)

        card = QFrame(objectName="formDialog")
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(24, 24, 24, 20)
        card_layout.setSpacing(20)

        title_label = QLabel(title, objectName="dialogTitleLabel")
        title_label.setStyleSheet("border: none; margin: 0; padding: 0;")
        card_layout.addWidget(title_label)

        self.message_label = QLabel(message, self)
        self.message_label.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.message_label.setWordWrap(True)
        card_layout.addWidget(self.message_label)

        button_layout = QHBoxLayout()
        button_layout.setSpacing(10)

        self.yes_button = QPushButton("بله", self, objectName="confirmButton")
        self.yes_button.clicked.connect(self.accept)
        self.no_button = QPushButton("خیر", self, objectName="cancelButton")
        self.no_button.clicked.connect(self.reject)
        self.close_button = QPushButton("بستن", self, objectName="secondaryButton")
        self.close_button.setVisible(False)
        self.close_button.clicked.connect(lambda: self.done(2))

        for btn in [self.yes_button, self.no_button, self.close_button]:
            btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        button_layout.addStretch()
        button_layout.addWidget(self.yes_button)
        button_layout.addWidget(self.no_button)
        button_layout.addWidget(self.close_button)

        card_layout.addLayout(button_layout)
        layout.addWidget(card)
