import toga
from toga.style import Pack
from toga.style.pack import COLUMN, ROW

from .settings import SERVER_URL


class KodikMobile(toga.App):
    """Мобильная оболочка: открывает тот же сайт, поэтому интерфейс и функционал совпадают."""

    def startup(self):
        self.webview = toga.WebView(style=Pack(flex=1))
        self.webview.url = SERVER_URL

        reload_btn = toga.Button("↻", on_press=self.reload_page, style=Pack(width=46, padding=4))
        home_btn = toga.Button("🏠", on_press=self.go_home, style=Pack(width=46, padding=4))

        self.url_label = toga.Label("КодиК", style=Pack(flex=1, padding=(8, 4)))
        toolbar = toga.Box(
            children=[home_btn, reload_btn, self.url_label],
            style=Pack(direction=ROW, padding=4),
        )

        root = toga.Box(children=[toolbar, self.webview], style=Pack(direction=COLUMN))
        self.main_window = toga.MainWindow(title=self.formal_name)
        self.main_window.content = root
        self.main_window.show()

    def reload_page(self, widget):
        self.webview.reload()

    def go_home(self, widget):
        self.webview.url = SERVER_URL


def main():
    return KodikMobile("КодиК", "ru.kodik.mobile")
