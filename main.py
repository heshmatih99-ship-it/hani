# file: main.py
import sys
import os
import jdatetime
import sqlite3
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QFrame,
    QPushButton,
    QStackedWidget,
    QStatusBar,
    QMessageBox,
)
from PySide6.QtCore import Qt, QSize, QSettings
from PySide6.QtGui import QIcon, QPixmap, QCursor
from utils import get_app_data_path
from utils import resource_path
from theme_manager import apply_theme
from ui_helpers import create_section_label, create_menu_separator


from database_setup import create_database
from db_updater import run_migrations

from db_manager import DatabaseManager
from auth_ui import AuthWindow
from pages.dashboard_page import DashboardPage
from pages.customers_page import CustomersPage
from pages.invoices_page import InvoicesPage
from pages.products_page import ProductsPage
from pages.reports_page import ReportsPage
from pages.settings_page import SettingsPage
from pages.expenses_page import ExpensesPage
from pages.profile_page import ProfilePage
from pages.cheques_page import ChequesPage
from pages.suppliers_page import SuppliersPage
from pages.purchase_invoices_page import PurchaseInvoicesPage
from dialogs.help_dialog import HelpDialog
from dialogs.about_dialog import AboutDialog

DB_NAME = get_app_data_path("accounting.db")


def initialize_database():
    """
    بررسی می‌کند که آیا دیتابیس به درستی ساخته شده یا نه.
    """
    db_conn = None
    try:
        db_conn = sqlite3.connect(DB_NAME)
        cursor = db_conn.cursor()
        cursor.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name='users';"
        )
        table_exists = cursor.fetchone()

        if not table_exists:
            create_database(DB_NAME)
        else:
            run_migrations(DB_NAME)

    except sqlite3.Error as e:
        print(f"خطای جدی در اتصال یا آماده‌سازی دیتابیس: {e}")
    finally:
        if db_conn:
            db_conn.close()

    print("آماده‌سازی دیتابیس به پایان رسید.")


class AppMainWindow(QMainWindow):
    def __init__(self, controller=None):
        super().__init__()
        self.controller = controller
        self.setWindowTitle("حسابیکو — نرم‌افزار حسابداری")
        self.setMinimumSize(1200, 780)
        self.setWindowIcon(QIcon(resource_path("assets/images/icon.ico")))

        main_widget = QWidget()
        main_widget.setObjectName("mainWidget")
        main_layout = QHBoxLayout(main_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        side_menu = QFrame(self, objectName="sideMenu")
        side_menu.setFixedWidth(240)

        side_menu_layout = QVBoxLayout(side_menu)
        side_menu_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        side_menu_layout.setContentsMargins(0, 16, 0, 12)
        side_menu_layout.setSpacing(2)

        brand_layout = QVBoxLayout()
        brand_layout.setSpacing(4)
        brand_layout.setContentsMargins(16, 0, 16, 8)

        logo_label = QLabel(self)
        pixmap = QPixmap(resource_path("assets/logo_menu.png"))
        if not pixmap.isNull():
            logo_label.setPixmap(
                pixmap.scaled(
                    56,
                    56,
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation,
                )
            )
        logo_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        brand_layout.addWidget(logo_label)

        app_name = QLabel("حسابیکو", objectName="appNameLabel")
        app_name.setAlignment(Qt.AlignmentFlag.AlignCenter)
        brand_layout.addWidget(app_name)

        app_version = QLabel("نسخه ۱.۰", objectName="appVersionLabel")
        app_version.setAlignment(Qt.AlignmentFlag.AlignCenter)
        brand_layout.addWidget(app_version)

        side_menu_layout.addLayout(brand_layout)

        today_date_str = jdatetime.date.today().strftime("%Y / %m / %d")
        date_label = QLabel(
            f"📅  {today_date_str}",
            self,
            objectName="dateLabel",
            alignment=Qt.AlignmentFlag.AlignCenter,
        )
        side_menu_layout.addWidget(date_label)
        side_menu_layout.addWidget(create_menu_separator())

        self.btn_dashboard = QPushButton(
            " داشبورد", icon=QIcon(resource_path("assets/icons/home.svg"))
        )
        self.btn_customers = QPushButton(
            " مشتریان", icon=QIcon(resource_path("assets/icons/users.svg"))
        )
        self.btn_suppliers = QPushButton(
            " تامین‌کنندگان", icon=QIcon(resource_path("assets/icons/truck.svg"))
        )
        self.btn_sales_invoices = QPushButton(
            " فاکتورهای فروش", icon=QIcon(resource_path("assets/icons/file-text.svg"))
        )
        self.btn_purchase_invoices = QPushButton(
            " فاکتورهای خرید",
            icon=QIcon(resource_path("assets/icons/shopping-cart.svg")),
        )
        self.btn_products = QPushButton(
            " کالاها و خدمات", icon=QIcon(resource_path("assets/icons/package.svg"))
        )
        self.btn_expenses = QPushButton(
            " هزینه‌ها", icon=QIcon(resource_path("assets/icons/dollar-sign.svg"))
        )
        self.btn_cheques = QPushButton(
            " چک‌ها", icon=QIcon(resource_path("assets/icons/credit-card.svg"))
        )
        self.btn_reports = QPushButton(
            " گزارش‌ها", icon=QIcon(resource_path("assets/icons/bar-chart-2.svg"))
        )
        self.btn_help = QPushButton(
            " راهنما", icon=QIcon(resource_path("assets/icons/help-circle.svg"))
        )
        self.btn_profile = QPushButton(
            " پروفایل کاربری", icon=QIcon(resource_path("assets/icons/user.svg"))
        )
        self.btn_settings = QPushButton(
            " تنظیمات", icon=QIcon(resource_path("assets/icons/settings.svg"))
        )
        self.btn_logout = QPushButton(
            " خروج از حساب", icon=QIcon(resource_path("assets/icons/log-out.svg"))
        )
        self.btn_logout.setObjectName("logoutButton")
        self.btn_logout.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        main_buttons = [
            self.btn_dashboard,
            self.btn_customers,
            self.btn_suppliers,
            self.btn_sales_invoices,
            self.btn_purchase_invoices,
            self.btn_products,
            self.btn_expenses,
            self.btn_cheques,
            self.btn_reports,
        ]
        bottom_buttons = [
            self.btn_help,
            self.btn_profile,
            self.btn_settings,
            self.btn_logout,
        ]

        side_menu_layout.addWidget(create_section_label("منوی اصلی"))
        for btn in main_buttons:
            side_menu_layout.addWidget(btn)

        side_menu_layout.addStretch()
        side_menu_layout.addWidget(create_menu_separator())
        side_menu_layout.addWidget(create_section_label("حساب کاربری"))
        for btn in bottom_buttons:
            side_menu_layout.addWidget(btn)

        all_buttons = main_buttons + bottom_buttons
        for btn in all_buttons:
            btn.setIconSize(QSize(18, 18))
            btn.setCheckable(True)
            btn.setAutoExclusive(True)
            btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.btn_logout.setCheckable(False)
        self.btn_logout.setAutoExclusive(False)
        self.btn_help.setCheckable(False)
        self.btn_help.setAutoExclusive(False)

        self.main_content = QStackedWidget(self, objectName="mainContent")
        db_manager_for_pages = DatabaseManager()

        self.statusBar = QStatusBar(self)
        self.setStatusBar(self.statusBar)

        settings = QSettings("MySoft", "HesabYar")
        username = settings.value("last_username", "کاربر")
        self.user_status_label = QLabel(f"👤  {username}")
        self.statusBar.addWidget(self.user_status_label)

        self.credit_label = QLabel("ساخته شده توسط هانیه حشمتی")
        self.credit_label.setToolTip("برای مشاهده اطلاعات بیشتر کلیک کنید")
        self.credit_label.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.statusBar.addPermanentWidget(self.credit_label)
        self.credit_label.mousePressEvent = self.open_about_dialog

        self.dashboard_page = DashboardPage(db_manager_for_pages)
        self.customers_page = CustomersPage(db_manager_for_pages)
        self.invoices_page = InvoicesPage(db_manager_for_pages)
        self.products_page = ProductsPage(db_manager_for_pages)
        self.expenses_page = ExpensesPage(db_manager_for_pages)
        self.cheques_page = ChequesPage(db_manager_for_pages)
        self.suppliers_page = SuppliersPage(db_manager_for_pages)
        self.purchase_invoices_page = PurchaseInvoicesPage(db_manager_for_pages)
        self.reports_page = ReportsPage(db_manager_for_pages)
        self.profile_page = ProfilePage()
        self.settings_page = SettingsPage()

        self.main_content.addWidget(self.dashboard_page)
        self.main_content.addWidget(self.customers_page)
        self.main_content.addWidget(self.suppliers_page)
        self.main_content.addWidget(self.invoices_page)
        self.main_content.addWidget(self.purchase_invoices_page)
        self.main_content.addWidget(self.products_page)
        self.main_content.addWidget(self.expenses_page)
        self.main_content.addWidget(self.cheques_page)
        self.main_content.addWidget(self.reports_page)
        self.main_content.addWidget(self.profile_page)
        self.main_content.addWidget(self.settings_page)

        self.btn_dashboard.clicked.connect(lambda: self.main_content.setCurrentIndex(0))
        self.btn_customers.clicked.connect(lambda: self.main_content.setCurrentIndex(1))
        self.btn_suppliers.clicked.connect(lambda: self.main_content.setCurrentIndex(2))
        self.btn_sales_invoices.clicked.connect(
            lambda: self.main_content.setCurrentIndex(3)
        )
        self.btn_purchase_invoices.clicked.connect(
            lambda: self.main_content.setCurrentIndex(4)
        )
        self.btn_products.clicked.connect(lambda: self.main_content.setCurrentIndex(5))
        self.btn_expenses.clicked.connect(lambda: self.main_content.setCurrentIndex(6))
        self.btn_cheques.clicked.connect(lambda: self.main_content.setCurrentIndex(7))
        self.btn_reports.clicked.connect(lambda: self.main_content.setCurrentIndex(8))
        self.btn_profile.clicked.connect(lambda: self.main_content.setCurrentIndex(9))
        self.btn_settings.clicked.connect(lambda: self.main_content.setCurrentIndex(10))
        self.btn_help.clicked.connect(self.open_help_dialog)
        self.btn_logout.clicked.connect(self.handle_logout)

        self.dashboard_page.add_invoice_requested.connect(
            self.handle_add_invoice_request
        )
        self.dashboard_page.add_customer_requested.connect(
            self.handle_add_customer_request
        )
        self.dashboard_page.add_expense_requested.connect(
            self.handle_add_expense_request
        )
        self.settings_page.theme_changed.connect(self.on_theme_changed)

        self.btn_dashboard.setChecked(True)
        self.main_content.currentChanged.connect(self.on_tab_changed)
        main_layout.addWidget(side_menu)
        main_layout.addWidget(self.main_content)
        self.setCentralWidget(main_widget)
        self.on_tab_changed(0)

    def on_theme_changed(self):
        apply_theme(QApplication.instance())

    def handle_logout(self):
        reply = QMessageBox.question(
            self,
            "خروج از حساب",
            "آیا مطمئن هستید که می‌خواهید از حساب کاربری خارج شوید؟",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        if reply == QMessageBox.StandardButton.Yes:
            self.close()
            if self.controller:
                self.controller.main_window = None
                self.controller.run()

    def open_about_dialog(self, event=None):
        dialog = AboutDialog(self)
        dialog.exec()

    def handle_add_invoice_request(self):
        self.main_content.setCurrentWidget(self.invoices_page)
        self.invoices_page.open_add_invoice_dialog()

    def handle_add_customer_request(self):
        self.main_content.setCurrentWidget(self.customers_page)
        self.customers_page.open_add_dialog()

    def handle_add_expense_request(self):
        self.main_content.setCurrentWidget(self.expenses_page)
        self.expenses_page.add_new_expense()

    def on_tab_changed(self, index):
        current_widget = self.main_content.widget(index)
        if hasattr(current_widget, "refresh_dashboard"):
            current_widget.refresh_dashboard()
        elif hasattr(current_widget, "load_user_data"):
            current_widget.load_user_data()

    def open_help_dialog(self):
        dialog = HelpDialog(self)
        dialog.exec()


class AppController:
    def __init__(self):
        self.db_manager = DatabaseManager()
        self.auth_window = AuthWindow(self.db_manager)
        self.auth_window.login_successful.connect(self.show_main_window)
        self.main_window = None

    def run(self):
        self.auth_window = AuthWindow(self.db_manager)
        self.auth_window.login_successful.connect(self.show_main_window)
        self.auth_window.show()

    def close(self):
        print("Application is closing.")

    def show_main_window(self):
        if self.main_window:
            self.main_window.close()
        self.main_window = AppMainWindow(controller=self)
        self.main_window.show()


if __name__ == "__main__":
    initialize_database()

    app = QApplication(sys.argv)
    app.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
    apply_theme(app)
    controller = AppController()
    app.aboutToQuit.connect(controller.close)
    controller.run()
    sys.exit(app.exec())
