import pytest
from pytest_mock import MockerFixture

from yandex_music_backup.modules.config.application.ports import ConfigRepository
from yandex_music_backup.modules.config.application.services import ConfigService


@pytest.fixture
def config_repository(mocker: MockerFixture) -> ConfigRepository:
    return mocker.create_autospec(ConfigRepository, instance=True, spec_set=True)


@pytest.fixture
def config_service(config_repository: ConfigRepository) -> ConfigService:
    return ConfigService(config_repository)
