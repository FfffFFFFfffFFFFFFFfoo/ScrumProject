from io import StringIO

import pytest
from pytest_mock import MockerFixture
from rich.console import Console
from typer import Typer
from typer.testing import CliRunner

from yandex_music_backup.common.cli import CLI_THEME, CliIO
from yandex_music_backup.modules.config.application.services import ConfigService
from yandex_music_backup.modules.config.presentation.cli import create_config_cli


@pytest.fixture
def runner() -> CliRunner:
    return CliRunner()


@pytest.fixture
def config_service(mocker: MockerFixture) -> ConfigService:
    return mocker.create_autospec(
        ConfigService,
        instance=True,
        spec_set=True,
    )


@pytest.fixture
def cli_io() -> CliIO:
    return CliIO(
        stdout=Console(
            file=StringIO(), theme=CLI_THEME, highlight=False, soft_wrap=True, record=True
        ),
        stderr=Console(
            file=StringIO(),
            stderr=True,
            theme=CLI_THEME,
            highlight=False,
            soft_wrap=True,
            record=True,
        ),
    )


@pytest.fixture
def config_cli(config_service: ConfigService, cli_io: CliIO) -> Typer:
    return create_config_cli(lambda: config_service, lambda: cli_io)
