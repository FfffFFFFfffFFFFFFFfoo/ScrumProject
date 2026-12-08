from pathlib import Path
from typing import cast
from unittest.mock import MagicMock

import pytest
from typer import Typer
from typer.testing import CliRunner

from yandex_music_backup.common.cli import CliIO
from yandex_music_backup.modules.config.application.constants import ConfigSectionName
from yandex_music_backup.modules.config.application.exceptions import (
    ConfigError,
    ConfigValidationCode,
    ConfigValidationError,
    ConfigWriteError,
)
from yandex_music_backup.modules.config.application.services import ConfigService


def test_updates_backup_directory(
    runner: CliRunner,
    config_cli: Typer,
    config_service: ConfigService,
    cli_io: CliIO,
    tmp_path: Path,
) -> None:
    path = tmp_path / "backups"
    mock_update_config = cast(MagicMock, cast(object, config_service.update_config))

    result = runner.invoke(config_cli, ["set", "backup", "directory", str(path)])
    output = cli_io.stdout.export_text()

    assert result.exit_code == 0
    assert "Директория резервных копий изменена:" in output
    assert str(path) in output

    mock_update_config.assert_called_once_with(
        ConfigSectionName.BACKUP,
        directory=path,
    )


@pytest.mark.parametrize(
    "error",
    [
        pytest.param(ConfigWriteError(), id="write-error"),
        pytest.param(
            ConfigValidationError((ConfigValidationCode.RELATIVE_PATH,)),
            id="relative-path",
        ),
        pytest.param(
            ConfigValidationError((ConfigValidationCode.NOT_DIRECTORY,)),
            id="not-directory",
        ),
    ],
)
def test_exits_on_config_error(
    runner: CliRunner,
    config_cli: Typer,
    config_service: ConfigService,
    tmp_path: Path,
    error: ConfigError,
) -> None:
    mock_update_config = cast(MagicMock, cast(object, config_service.update_config))
    mock_update_config.side_effect = error

    result = runner.invoke(config_cli, ["set", "backup", "directory", str(tmp_path)])

    assert result.exit_code == 1

    mock_update_config.assert_called_once_with(
        ConfigSectionName.BACKUP,
        directory=tmp_path,
    )
