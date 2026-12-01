from pathlib import Path

from pydantic import field_validator

from yandex_music_backup.modules.config.application.models.sections.base import ConfigSection


class BackupConfig(ConfigSection):
    directory: Path | None = None

    @field_validator("directory")
    @classmethod
    def validate_directory(cls, value: Path | None) -> Path | None:
        if value is None:
            return value

        if not value.is_absolute():
            raise ValueError("Путь должен быть абсолютным")

        if value.exists() and not value.is_dir():
            raise ValueError("Указанный путь не является директорией")

        return value
