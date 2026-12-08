import pytest
from typer import Typer
from typer.testing import CliRunner


@pytest.mark.parametrize(
    ("args", "exit_code"),
    [(None, 2), ("--help", 0)],
)
def test_display_help(runner: CliRunner, set_cli: Typer, args: str | None, exit_code: int) -> None:
    result = runner.invoke(set_cli, args)

    assert result.exit_code == exit_code
    assert "backup" in result.stdout
