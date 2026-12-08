from rich.text import Text
from typer import Exit, Typer, confirm

from yandex_music_backup.common.cli import CliIO, CliStyle
from yandex_music_backup.core.types import Provider
from yandex_music_backup.modules.config.application.exceptions import ConfigWriteError
from yandex_music_backup.modules.config.application.services import ConfigService
from yandex_music_backup.modules.config.presentation.cli.error_handler import (
    ConfigErrorHandler,
)


def register_reset_command(
    cli: Typer,
    config_service_provider: Provider[ConfigService],
    cli_io_provider: Provider[CliIO],
) -> None:

    @cli.command()
    def reset() -> None:
        io = cli_io_provider()
        out = io.stdout

        out.print(
            Text.assemble(
                ("Внимание! ", CliStyle.WARNING),
                "Будут восстановлены настройки конфигурации по умолчанию",
            )
        )
        out.print(
            "После сброса потребуется заново указать директорию, "
            "в которой хранятся и создаются резервные копии"
        )

        if not confirm("Продолжить?"):
            raise Exit()

        config_service = config_service_provider()

        try:
            config_service.reset_config()
        except ConfigWriteError as error:
            ConfigErrorHandler.handle(error, io)
            raise Exit(code=1) from error

        out.print(
            "Конфигурация сброшена",
            style=CliStyle.SUCCESS,
        )
