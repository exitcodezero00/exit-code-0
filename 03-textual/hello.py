from textual.app import App
from textual.widgets import Footer, Header, Static


class HelloApp(App):
    TITLE = "Log Viewer"

    def compose(self):
        yield Header()
        yield Static("Hello from the terminal!")
        yield Footer()


if __name__ == "__main__":
    HelloApp().run()
