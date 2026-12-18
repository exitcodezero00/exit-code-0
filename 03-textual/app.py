from textual.app import App
from textual.widgets import DataTable, Footer, Header, Input, Static

from logs import HEADER, ROWS, summary


class LogApp(App):
    TITLE = "Log Viewer"
    CSS_PATH = "app.tcss"
    BINDINGS = [("escape", "clear", "Clear filter")]

    def compose(self):
        yield Header()
        yield Static(id="summary")
        yield Input(placeholder="Filter by time, IP, path or status")
        yield DataTable(zebra_stripes=True)
        yield Footer()

    def on_mount(self):
        self.query_one(DataTable).add_columns(*HEADER)
        self.show(ROWS)

    def on_input_changed(self, event):
        self.show([r for r in ROWS if event.value in " ".join(r[:4])])

    def action_clear(self):
        self.query_one(Input).value = ""

    def show(self, rows):
        table = self.query_one(DataTable)
        table.clear()
        table.add_rows(rows)
        self.query_one("#summary", Static).update(summary(rows))


if __name__ == "__main__":
    LogApp().run()
