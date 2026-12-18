from textual.widgets import DataTable

from app import LogApp


async def test_filter_and_clear():
    app = LogApp()
    async with app.run_test() as pilot:
        table = app.query_one(DataTable)
        assert table.row_count == 5000

        await pilot.press("5", "0", "0")
        statuses = [table.get_row_at(i)[3] for i in range(table.row_count)]
        assert statuses and set(statuses) == {"500"}

        await pilot.press("escape")
        assert table.row_count == 5000
