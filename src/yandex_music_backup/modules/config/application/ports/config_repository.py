from abc import ABC, abstractmethod

from yandex_music_backup.modules.config.application.models import AppConfig


class ConfigRepository(ABC):
    @abstractmethod
    def load(self) -> AppConfig: ...

    @abstractmethod
    def save(self, config: AppConfig) -> None: ...
