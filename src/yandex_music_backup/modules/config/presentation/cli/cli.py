from typer import Typer

from yandex_music_backup.common.cli import CliIO
from yandex_music_backup.core.types import Provider
from yandex_music_backup.modules.config.application.services import ConfigService
from yandex_music_backup.modules.config.presentation.cli.commands.reset import (
    register_reset_command,
)
from yandex_music_backup.modules.config.presentation.cli.commands.set import create_set_cli
from yandex_music_backup.modules.config.presentation.cli.commands.show import register_show_command


def create_config_cli(
    config_service_provider: Provider[ConfigService],
    cli_io_provider: Provider[CliIO],
) -> Typer:
    cli = Typer(no_args_is_help=True)

    register_show_command(cli, config_service_provider, cli_io_provider)
    register_reset_command(cli, config_service_provider, cli_io_provider)

    cli.add_typer(create_set_cli(config_service_provider, cli_io_provider), name="set")

    return cli
