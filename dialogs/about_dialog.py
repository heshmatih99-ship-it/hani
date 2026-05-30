# file: dialogs/about_dialog.py
from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QLabel, QPushButton,
    QHBoxLayout, QFrame
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap, QCursor
from utils import resource_path


class AboutDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.setWindowTitle("درباره حسابیکو")
        self.setMinimumSize(520, 580)
        self.setModal(True)

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(24, 24, 24, 24)
        main_layout.setSpacing(16)
        main_layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        banner = QLabel()
        banner.setAlignment(Qt.AlignmentFlag.AlignCenter)
        pixmap = QPixmap(resource_path("assets/images/about_banner.png"))
        if not pixmap.isNull():
            banner.setPixmap(
                pixmap.scaled(
                    440, 170,
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation
                )
            )
        main_layout.addWidget(banner, alignment=Qt.AlignmentFlag.AlignCenter)

        card = QFrame(objectName="formDialog")
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(24, 20, 24, 20)
        card_layout.setSpacing(14)
        card_layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        title_label = QLabel("حسابیکو")
        title_label.setObjectName("pageTitleLabel")
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        subtitle_label = QLabel(
            "سامانه مدیریت مالی و حسابداری برای کسب‌وکارهای کوچک و متوسط"
        )
        subtitle_label.setObjectName("pageSubtitleLabel")
        subtitle_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle_label.setWordWrap(True)

        card_layout.addWidget(title_label)
        card_layout.addWidget(subtitle_label)

        divider = QFrame()
        divider.setFrameShape(QFrame.Shape.HLine)
        divider.setFixedHeight(1)
        divider.setStyleSheet("background-color: palette(mid);")
        card_layout.addWidget(divider)

        info_label = QLabel()
        info_label.setWordWrap(True)
        info_label.setTextFormat(Qt.TextFormat.RichText)
        info_label.setOpenExternalLinks(True)
        info_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        info_label.setText(
            "<div style='direction:rtl; text-align:center; line-height:1.8;'>"
            "<p><b>نسخه ۱.۰</b> | توسعه‌دهنده: هانیه حشمتی</p>"
            "<p>حسابیکو با هدف ارائه راهکاری ساده، سریع و کارآمد برای مدیریت امور مالی، "
            "حسابداری و ثبت اطلاعات کسب‌وکار طراحی شده است.</p>"
            "<p><b>امکانات:</b> مدیریت مشتریان | فاکتور خرید و فروش | موجودی کالا | "
            "گزارش‌های مالی | پشتیبان‌گیری</p>"
            "</div>"
        )
        card_layout.addWidget(info_label)
        main_layout.addWidget(card)

        button_layout = QHBoxLayout()
        button_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        close_btn = QPushButton("بستن", objectName="primaryButton")
        close_btn.clicked.connect(self.accept)
        close_btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        button_layout.addWidget(close_btn)
        main_layout.addLayout(button_layout)
