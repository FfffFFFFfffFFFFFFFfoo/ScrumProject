import json
from pathlib import Path

import pytest
from pytest_mock import MockerFixture

from yandex_music_backup.modules.config.application.exceptions import ConfigNotFoundError
from yandex_music_backup.modules.config.application.models import AppConfig, BackupConfig
from yandex_music_backup.modules.config.infrastructure.persistence.json import (
    JsonConfigRepository,
)
from yandex_music_backup.modules.config.infrastructure.persistence.json.exceptions import (
    JsonConfigFormatError,
    JsonConfigReadError,
    JsonConfigValidationError,
    JsonConfigWriteError,
)


class TestLoadJsonConfig:
    def test_loads_json_config(
        self, json_config_repository: JsonConfigRepository, config_path: Path
    ) -> None:
        expected_config = AppConfig()

        config_path.write_text(expected_config.model_dump_json(), encoding="utf-8")

        result = json_config_repository.load()

        assert result == expected_config

    def test_load_raises_not_found_error(
        self, json_config_repository: JsonConfigRepository, config_path: Path
    ) -> None:
        assert not config_path.exists()

        with pytest.raises(ConfigNotFoundError):
            json_config_repository.load()

    def test_load_raises_format_error(
        self, json_config_repository: JsonConfigRepository, config_path: Path
    ) -> None:
        config_path.write_text("invalid_json", encoding="utf-8")

        with pytest.raises(JsonConfigFormatError):
            json_config_repository.load()

    @pytest.mark.parametrize(
        "error", [OSError, UnicodeDecodeError("utf-8", b"\xff", 0, 1, "invalid")]
    )
    def test_load_raises_read_error(
        self, json_config_repository: JsonConfigRepository, mocker: MockerFixture, error: Exception
    ) -> None:
        mocker.patch.object(
            Path,
            "open",
            side_effect=error,
        )

        with pytest.raises(JsonConfigReadError):
            json_config_repository.load()

    def test_load_raises_validation_error(
        self, json_config_repository: JsonConfigRepository, config_path: Path
    ) -> None:
        config_path.write_text('{"unknown": "value"}', encoding="utf-8")

        with pytest.raises(JsonConfigValidationError):
            json_config_repository.load()


class TestSaveJsonConfig:
    def test_saves_json_config(
        self, json_config_repository: JsonConfigRepository, config_path: Path
    ) -> None:
        expected_config = AppConfig()

        json_config_repository.save(expected_config)
        saved_data = json.loads(config_path.read_text(encoding="utf-8"))

        assert saved_data == expected_config.model_dump(mode="json")

    def test_save_raises_write_error(
        self, json_config_repository: JsonConfigRepository, mocker: MockerFixture
    ) -> None:
        mocker.patch.object(
            Path,
            "open",
            side_effect=OSError,
        )

        with pytest.raises(JsonConfigWriteError):
            json_config_repository.save(AppConfig())

    def test_save_raises_validation_error(
        self, json_config_repository: JsonConfigRepository
    ) -> None:
        backup = BackupConfig.model_construct(
            directory=Path("relative/path"),
        )
        config = AppConfig.model_construct(backup=backup)

        with pytest.raises(JsonConfigValidationError):
            json_config_repository.save(config)
