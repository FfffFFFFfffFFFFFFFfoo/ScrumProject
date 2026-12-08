from typing import cast
from unittest.mock import MagicMock

from typer import Typer
from typer.testing import CliRunner

from yandex_music_backup.common.cli import CliIO
from yandex_music_backup.modules.config.application.exceptions import ConfigWriteError
from yandex_music_backup.modules.config.application.services import ConfigService


def test_reset_confirmed(
    runner: CliRunner,
    config_cli: Typer,
    config_service: ConfigService,
    cli_io: CliIO,
) -> None:
    mock_reset_config = cast(MagicMock, config_service.reset_config)

    result = runner.invoke(config_cli, ["reset"], input="y\n")
    output = cli_io.stdout.export_text()

    assert result.exit_code == 0
    assert "Продолжить?" in result.stdout
    assert "Внимание!" in output
    assert "Будут восстановлены настройки конфигурации по умолчанию" in output
    assert "После сброса потребуется заново указать директорию" in output
    assert "Конфигурация сброшена" in output

    mock_reset_config.assert_called_once()


def test_reset_declined(
    runner: CliRunner,
    config_cli: Typer,
    config_service: ConfigService,
    cli_io: CliIO,
) -> None:
    mock_reset_config = cast(MagicMock, config_service.reset_config)

    result = runner.invoke(config_cli, ["reset"], input="n\n")
    output = cli_io.stdout.export_text()

    assert result.exit_code == 0
    assert "Продолжить?" in result.stdout
    assert "Внимание!" in output

    mock_reset_config.assert_not_called()


def test_reset_raises_write_error(
    runner: CliRunner,
    config_cli: Typer,
    config_service: ConfigService,
    cli_io: CliIO,
) -> None:
    mock_reset_config = cast(MagicMock, config_service.reset_config)
    mock_reset_config.side_effect = ConfigWriteError

    result = runner.invoke(config_cli, ["reset"], input="y\n")
    error_output = cli_io.stderr.export_text()

    assert result.exit_code == 1
    assert "Продолжить?" in result.stdout
    assert "Не удалось сохранить конфигурацию" in error_output

    mock_reset_config.assert_called_once()
