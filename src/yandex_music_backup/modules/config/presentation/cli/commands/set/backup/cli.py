from typer import Typer

from yandex_music_backup.common.cli import CliIO
from yandex_music_backup.core.types import Provider
from yandex_music_backup.modules.config.application.services import ConfigService
from yandex_music_backup.modules.config.presentation.cli.commands.set.backup.directory import (
    register_directory_command,
)


def create_backup_cli(
    config_service_provider: Provider[ConfigService],
    cli_io_provider: Provider[CliIO],
) -> Typer:
    cli = Typer(no_args_is_help=True)

    register_directory_command(cli, config_service_provider, cli_io_provider)

    return cli
