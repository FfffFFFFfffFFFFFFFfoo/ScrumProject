from yandex_music_backup.modules.config.application.exceptions import ConfigNotFoundError
from yandex_music_backup.modules.config.application.models import AppConfig, ConfigSection
from yandex_music_backup.modules.config.application.ports import (
    ConfigRepository,
)


class ConfigService:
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

    def update_config(self, section: ConfigSection) -> AppConfig:
        config = self.get_config()

        for field_name, field_info in AppConfig.model_fields.items():
            if field_info.annotation is type(section):
                updated_config = config.model_copy(
                    update={field_name: section},
                )

                self.save_config(updated_config)
                return updated_config

        raise TypeError(f"Unsupported config section: {type(section).__name__}")

    def _initialize_default_config(self) -> AppConfig:
        config = AppConfig()
        self.save_config(config)
        return config
