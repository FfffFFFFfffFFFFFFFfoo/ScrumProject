from typing import Any, ClassVar

from yandex_music_backup.modules.config.application.constants import ConfigSectionName
from yandex_music_backup.modules.config.application.exceptions import ConfigNotFoundError
from yandex_music_backup.modules.config.application.models import (
    AppConfig,
    BackupConfig,
    ConfigSection,
)
from yandex_music_backup.modules.config.application.ports import (
    ConfigRepository,
)


class ConfigService:
    _SECTION_TYPES: ClassVar[dict[ConfigSectionName, type[ConfigSection]]] = {
        ConfigSectionName.BACKUP: BackupConfig,
    }

    def __init__(self, repository: ConfigRepository) -> None:
        self._repository = repository
        self._config: AppConfig | None = None

    def get_config(self) -> AppConfig:
        if self._config is not None:
            return self._config

        try:
            config = self._repository.load()
            self._config = config
        except ConfigNotFoundError:
            return self._initialize_default_config()

        return config

    def save_config(self, config: AppConfig) -> None:
        self._repository.save(config)
        self._config = config

    def reset_config(self) -> AppConfig:
        return self._initialize_default_config()

    def update_config(
        self,
        section_name: ConfigSectionName,
        **data: Any,
    ) -> AppConfig:
        section_type = self._SECTION_TYPES.get(section_name)

        if section_type is None:
            raise ValueError(f"Unknown config section: {section_name}")

        section = section_type.model_construct(**data)

        config = self.get_config()

        updated_config = config.model_copy(
            update={section_name: section},
        )

        self.save_config(updated_config)
        return updated_config

    def _initialize_default_config(self) -> AppConfig:
        config = AppConfig()
        self.save_config(config)
        return config
