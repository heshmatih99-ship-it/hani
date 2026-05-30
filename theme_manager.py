# file: theme_manager.py
from PySide6.QtCore import QSettings
from PySide6.QtWidgets import QApplication
from utils import resource_path

THEME_TOKENS = {
    "light": {
        "ACCENT_COLOR": "#2563eb",
        "ACCENT_HOVER": "#1d4ed8",
        "ACCENT_LIGHT": "#dbeafe",
        "BG_PRIMARY": "#f1f5f9",
        "BG_SECONDARY": "#e2e8f0",
        "BG_SURFACE": "#ffffff",
        "TEXT_PRIMARY": "#0f172a",
        "TEXT_SECONDARY": "#334155",
        "TEXT_MUTED": "#64748b",
        "TEXT_INVERSE": "#f8fafc",
        "BORDER_COLOR": "#cbd5e1",
        "BORDER_LIGHT": "#e2e8f0",
        "SIDEBAR_BG": "#0f172a",
        "SIDEBAR_HOVER": "#1e293b",
        "SIDEBAR_ACTIVE": "#2563eb",
        "SIDEBAR_TEXT": "#cbd5e1",
        "SIDEBAR_TEXT_ACTIVE": "#ffffff",
        "INPUT_BG": "#ffffff",
        "TABLE_HEADER_BG": "#f8fafc",
        "TABLE_ALT_ROW": "#f8fafc",
        "TABLE_HOVER": "#eff6ff",
        "SUCCESS_COLOR": "#16a34a",
        "DANGER_COLOR": "#dc2626",
        "WARNING_COLOR": "#d97706",
        "SHADOW": "rgba(15, 23, 42, 0.08)",
    },
    "dark": {
        "ACCENT_COLOR": "#3b82f6",
        "ACCENT_HOVER": "#2563eb",
        "ACCENT_LIGHT": "#1e3a5f",
        "BG_PRIMARY": "#0b1220",
        "BG_SECONDARY": "#111827",
        "BG_SURFACE": "#1e293b",
        "TEXT_PRIMARY": "#f1f5f9",
        "TEXT_SECONDARY": "#cbd5e1",
        "TEXT_MUTED": "#94a3b8",
        "TEXT_INVERSE": "#0f172a",
        "BORDER_COLOR": "#334155",
        "BORDER_LIGHT": "#1e293b",
        "SIDEBAR_BG": "#020617",
        "SIDEBAR_HOVER": "#0f172a",
        "SIDEBAR_ACTIVE": "#3b82f6",
        "SIDEBAR_TEXT": "#94a3b8",
        "SIDEBAR_TEXT_ACTIVE": "#ffffff",
        "INPUT_BG": "#0f172a",
        "TABLE_HEADER_BG": "#111827",
        "TABLE_ALT_ROW": "#111827",
        "TABLE_HOVER": "#1e3a5f",
        "SUCCESS_COLOR": "#22c55e",
        "DANGER_COLOR": "#ef4444",
        "WARNING_COLOR": "#f59e0b",
        "SHADOW": "rgba(0, 0, 0, 0.35)",
    },
}

ACCENT_PRESETS = {
    "آبی": "#2563eb",
    "سبز": "#059669",
    "بنفش": "#7c3aed",
    "نارنجی": "#ea580c",
}


def get_saved_theme():
    settings = QSettings("MySoft", "HesabYar")
    return settings.value("appearance/theme", "light")


def get_saved_accent():
    settings = QSettings("MySoft", "HesabYar")
    return settings.value("appearance/accent", "#2563eb")


def save_appearance(theme: str, accent: str):
    settings = QSettings("MySoft", "HesabYar")
    settings.setValue("appearance/theme", theme)
    settings.setValue("appearance/accent", accent)


def _load_qss_template(theme_name: str) -> str:
    filename = "dark_theme.qss" if theme_name == "dark" else "light_theme.qss"
    path = resource_path(filename)
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def build_stylesheet(theme_name: str = None, accent: str = None) -> str:
    if theme_name is None:
        theme_name = get_saved_theme()
    if accent is None:
        accent = get_saved_accent()

    tokens = dict(THEME_TOKENS.get(theme_name, THEME_TOKENS["light"]))
    tokens["ACCENT_COLOR"] = accent

    if theme_name == "dark":
        tokens["SIDEBAR_ACTIVE"] = accent
        tokens["ACCENT_LIGHT"] = accent + "33"
    else:
        tokens["SIDEBAR_ACTIVE"] = accent

    template = _load_qss_template(theme_name)
    for key, value in tokens.items():
        template = template.replace(f"{{{{{key}}}}}", value)
    return template


def apply_theme(app: QApplication = None, theme_name: str = None, accent: str = None):
    if app is None:
        app = QApplication.instance()
    if app is None:
        return
    app.setStyleSheet(build_stylesheet(theme_name, accent))
