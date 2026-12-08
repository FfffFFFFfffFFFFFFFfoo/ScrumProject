from pathlib import Path
from typing import Annotated

from rich.text import Text
from typer import Argument, Exit, Typer

from yandex_music_backup.common.cli import CliIO, CliStyle
from yandex_music_backup.core.types import Provider
from yandex_music_backup.modules.config.application.constants import ConfigSectionName
from yandex_music_backup.modules.config.application.exceptions import (
    ConfigError,
)
from yandex_music_backup.modules.config.application.services import ConfigService
from yandex_music_backup.modules.config.presentation.cli.error_handler import ConfigErrorHandler


def register_directory_command(
    cli: Typer,
    config_service_provider: Provider[ConfigService],
    cli_io_provider: Provider[CliIO],
) -> None:

    @cli.command()
    def directory(
        path: Annotated[
            Path, Argument(help="Абсолютный путь к директории для хранения резервных копий")
        ],
    ) -> None:
        io = cli_io_provider()
        out = io.stdout
        config_service = config_service_provider()

        try:
            config_service.update_config(ConfigSectionName.BACKUP, directory=path)
        except ConfigError as error:
            ConfigErrorHandler.handle(error, io)
            raise Exit(code=1) from error

        out.print(
            Text.assemble(
                ("Директория резервных копий изменена:", CliStyle.SUCCESS),
                " ",
                (str(path), CliStyle.PATH),
            )
        )
