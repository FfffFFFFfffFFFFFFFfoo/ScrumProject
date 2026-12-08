import pytest
from typer import Typer

from yandex_music_backup.common.cli import CliIO
from yandex_music_backup.modules.config.application.services import ConfigService
from yandex_music_backup.modules.config.presentation.cli.commands.set import create_set_cli


@pytest.fixture
def set_cli(config_service: ConfigService, cli_io: CliIO) -> Typer:
    return create_set_cli(lambda: config_service, lambda: cli_io)
