from pathlib import Path

from pydantic import field_validator
from pydantic_core import PydanticCustomError

from yandex_music_backup.modules.config.application.exceptions import ConfigValidationCode
from yandex_music_backup.modules.config.application.models.sections.base import ConfigSection


class BackupConfig(ConfigSection):
    directory: Path | None = None

    @field_validator("directory")
    @classmethod
    def validate_directory(cls, value: Path | None) -> Path | None:
        if value is None:
            return value

        if not value.is_absolute():
            raise PydanticCustomError(
                ConfigValidationCode.RELATIVE_PATH,
                "Path must be absolute",
            )

        if value.exists() and not value.is_dir():
            raise PydanticCustomError(
                ConfigValidationCode.NOT_DIRECTORY,
                "Path is not a directory",
            )

        return value
