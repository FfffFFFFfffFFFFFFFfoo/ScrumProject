from typer import Typer
from typer.testing import CliRunner


def test_display_help(runner: CliRunner, backup_cli: Typer) -> None:
    result = runner.invoke(backup_cli, ["--help"])

    output = " ".join(result.stdout.replace("│", " ").split())

    assert result.exit_code == 0

    assert "directory" in output
    assert "path" in output
    assert "Абсолютный путь к директории для хранения резервных копий" in output


def test_requires_path(
    runner: CliRunner,
    backup_cli: Typer,
) -> None:
    result = runner.invoke(backup_cli)

    assert result.exit_code == 2
    assert "Missing argument 'path'" in result.output
