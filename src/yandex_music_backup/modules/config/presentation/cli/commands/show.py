from typer import Exit, Typer

from yandex_music_backup.common.cli import CliIO
from yandex_music_backup.core.types import Provider
from yandex_music_backup.modules.config.application.exceptions import ConfigError
from yandex_music_backup.modules.config.application.services import ConfigService
from yandex_music_backup.modules.config.presentation.cli.error_handler import ConfigErrorHandler
from yandex_music_backup.modules.config.presentation.cli.renderers import ConfigRenderer
from yandex_music_backup.modules.config.presentation.cli.view_models.config import (
    AppConfigViewModel,
)


def register_show_command(
    cli: Typer, config_service_provider: Provider[ConfigService], cli_io_provider: Provider[CliIO]
) -> None:

    @cli.command()
    def show() -> None:
        io = cli_io_provider()
        out = io.stdout
        config_service = config_service_provider()

        try:
            config = config_service.get_config()

        except ConfigError as error:
            ConfigErrorHandler.handle(error, io)
            raise Exit(code=1) from error

        view = AppConfigViewModel.model_validate(config)

        out.print(ConfigRenderer.render(view))
