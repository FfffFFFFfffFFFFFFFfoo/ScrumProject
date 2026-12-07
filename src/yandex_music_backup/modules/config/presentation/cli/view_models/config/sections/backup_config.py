from pathlib import Path

from pydantic import Field, field_validator

from yandex_music_backup.modules.config.presentation.cli.view_models.config.sections.base import (
    ConfigSectionViewModel,
)


class BackupConfigViewModel(ConfigSectionViewModel):
    directory: str = Field(title="Директория")

    @field_validator("directory", mode="before")
    @classmethod
    def format_directory(cls, value: Path | None) -> str:
        return str(value) if value is not None else "Не задана"
