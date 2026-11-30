from yandex_music_backup.bootstrap.cli import create_cli
from yandex_music_backup.bootstrap.container import Container


def main() -> None:
    container = Container()

    app = create_cli(container)

    app()
