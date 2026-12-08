import pytest
from typer import Typer

from yandex_music_backup.common.cli import CliIO
from yandex_music_backup.modules.config.application.services import ConfigService
from yandex_music_backup.modules.config.presentation.cli.commands.set.backup import (
    create_backup_cli,
)


@pytest.fixture
def backup_cli(config_service: ConfigService, cli_io: CliIO) -> Typer:
    return create_backup_cli(lambda: config_service, lambda: cli_io)
