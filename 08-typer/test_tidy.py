from typer.testing import CliRunner

from tidy.move import app

runner = CliRunner()


def test_dry_run_changes_nothing(tmp_path):
    (tmp_path / "a.pdf").write_text("hello")
    result = runner.invoke(app, ["move", str(tmp_path)])
    assert result.exit_code == 0
    assert (tmp_path / "a.pdf").exists()


def test_apply_moves(tmp_path):
    (tmp_path / "a.pdf").write_text("hello")
    runner.invoke(app, ["move", str(tmp_path), "--apply"])
    assert (tmp_path / "documents" / "a.pdf").read_text() == "hello"


def test_never_overwrites(tmp_path):
    (tmp_path / "documents").mkdir()
    (tmp_path / "documents" / "a.pdf").write_text("old")
    (tmp_path / "a.pdf").write_text("new")
    runner.invoke(app, ["move", str(tmp_path), "--apply"])
    assert (tmp_path / "documents" / "a.pdf").read_text() == "old"
    assert (tmp_path / "a.pdf").read_text() == "new"


def test_bad_folder():
    result = runner.invoke(app, ["move", "nowhere"])
    assert result.exit_code == 2
