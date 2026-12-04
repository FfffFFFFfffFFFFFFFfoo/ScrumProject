from yandex_music_backup.bootstrap.container import Container


def test_provide_config_service_returns_same_instance(container: Container) -> None:
    first = container.provide_config_service()
    second = container.provide_config_service()

    assert first is second
