from pydantic import Field

from yandex_music_backup.modules.config.application.models.base import BaseConfig
from yandex_music_backup.modules.config.application.models.sections import BackupConfig


class AppConfig(BaseConfig):
    backup: BackupConfig = Field(default_factory=BackupConfig)
