from typer import Typer

from yandex_music_backup.bootstrap.container import Container


def create_cli(container: Container) -> Typer:
    app = Typer(no_args_is_help=True)

    @app.callback()
    def main() -> None:
        pass

    return app
