import pytest

from yandex_music_backup.bootstrap.container import Container


@pytest.fixture
def container() -> Container:
    return Container()
