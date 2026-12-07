from functools import cached_property

from yandex_music_backup.bootstrap.paths import CONFIG_FILE
from yandex_music_backup.modules.config.application.services import ConfigService
from yandex_music_backup.modules.config.infrastructure.persistence.json import (
    JsonConfigRepository,
)


class Container:
    @cached_property
    def _config_service(self) -> ConfigService:
        return ConfigService(JsonConfigRepository(CONFIG_FILE))

    def provide_config_service(self) -> ConfigService:
        return self._config_service
