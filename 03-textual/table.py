from textual.app import App
from textual.widgets import DataTable, Footer, Header

from logs import HEADER, ROWS


class TableApp(App):
    TITLE = "Log Viewer"

    def compose(self):
        yield Header()
        yield DataTable()
        yield Footer()

    def on_mount(self):
        table = self.query_one(DataTable)
        table.add_columns(*HEADER)
        table.add_rows(ROWS)


if __name__ == "__main__":
    TableApp().run()
