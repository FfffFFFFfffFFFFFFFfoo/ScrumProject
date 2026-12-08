from yandex_music_backup.bootstrap.cli import create_app
from yandex_music_backup.bootstrap.container import Container


def main() -> None:
    container = Container()

    app = create_app(container)

    app()
