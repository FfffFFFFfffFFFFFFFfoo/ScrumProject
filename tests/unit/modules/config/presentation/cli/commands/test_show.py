from typing import cast
from unittest.mock import MagicMock

from typer import Typer
from typer.testing import CliRunner

from yandex_music_backup.common.cli import CliIO
from yandex_music_backup.modules.config.application.models import AppConfig
from yandex_music_backup.modules.config.application.services import ConfigService


def test_displays_config(
    runner: CliRunner,
    config_cli: Typer,
    config_service: ConfigService,
    cli_io: CliIO,
) -> None:
    mock_get_config = cast(MagicMock, config_service.get_config)
    mock_get_config.return_value = AppConfig()

    result = runner.invoke(config_cli, ["show"])
    output = cli_io.stdout.export_text()

    assert result.exit_code == 0
    assert "Конфигурация приложения" in output
    assert "Директория" in output

    mock_get_config.assert_called_once()
