import json
from pathlib import Path

from pydantic import ValidationError

from yandex_music_backup.modules.config.application.models import AppConfig
from yandex_music_backup.modules.config.application.ports import (
    ConfigRepository,
)
from yandex_music_backup.modules.config.infrastructure.persistence.json.exceptions import (
    JsonConfigFormatError,
    JsonConfigNotFoundError,
    JsonConfigReadError,
    JsonConfigValidationError,
    JsonConfigWriteError,
)


class JsonConfigRepository(ConfigRepository):
    def __init__(self, path: Path) -> None:
        self._path = path

    def load(self) -> AppConfig:
        try:
            with self._path.open("r", encoding="utf-8") as file:
                data = json.load(file)

        except FileNotFoundError as error:
            raise JsonConfigNotFoundError(self._path) from error

        except json.JSONDecodeError as error:
            raise JsonConfigFormatError(self._path) from error

        except (OSError, UnicodeDecodeError) as error:
            raise JsonConfigReadError(self._path) from error

        try:
            return AppConfig.model_validate(data)

        except ValidationError as error:
            raise JsonConfigValidationError(self._path) from error

    def save(self, config: AppConfig) -> None:
        try:
            self._path.parent.mkdir(parents=True, exist_ok=True)

            with self._path.open("w", encoding="utf-8") as file:
                json.dump(
                    config.model_dump(mode="json"),
                    file,
                    ensure_ascii=False,
                    indent=4,
                )

        except OSError as error:
            raise JsonConfigWriteError(self._path) from error
