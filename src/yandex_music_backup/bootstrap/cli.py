from typer import Typer

from yandex_music_backup.bootstrap.container import Container
from yandex_music_backup.modules.config.presentation.cli import create_config_cli


def create_app(container: Container) -> Typer:
    app = Typer(no_args_is_help=True)

    app.add_typer(
        create_config_cli(container.provide_config_service, container.provide_cli_io),
        name="config",
    )

    return app
