from pathlib import Path
from typing import cast
from unittest.mock import MagicMock

from yandex_music_backup.modules.config.application.exceptions import ConfigNotFoundError
from yandex_music_backup.modules.config.application.models import (
    AppConfig,
)
from yandex_music_backup.modules.config.application.ports import ConfigRepository
from yandex_music_backup.modules.config.application.services import ConfigService


class TestGetConfig:
    def test_loads_config(
        self, config_service: ConfigService, config_repository: ConfigRepository
    ) -> None:
        expected_config = AppConfig()

        mock_load = cast(MagicMock, config_repository.load)
        mock_load.return_value = expected_config

        result = config_service.get_config()

        assert result is expected_config

        mock_load.assert_called_once()

    def test_returns_cached_config(
        self, config_service: ConfigService, config_repository: ConfigRepository
    ) -> None:
        expected_config = AppConfig()

        mock_load = cast(MagicMock, config_repository.load)
        mock_load.return_value = expected_config

        result = config_service.get_config()
        result2 = config_service.get_config()

        assert result is expected_config
        assert result2 is expected_config

        mock_load.assert_called_once()

    def test_creates_default_config_when_not_found(
        self, config_service: ConfigService, config_repository: ConfigRepository
    ) -> None:
        mock_load = cast(MagicMock, config_repository.load)
        mock_load.side_effect = ConfigNotFoundError

        mock_save = cast(MagicMock, config_repository.save)

        result = config_service.get_config()

        assert result == AppConfig()
        mock_save.assert_called_once_with(result)


class TestSaveConfig:
    def test_saves_config(
        self, config_service: ConfigService, config_repository: ConfigRepository
    ) -> None:
        config = AppConfig()
        mock_save = cast(MagicMock, config_repository.save)

        config_service.save_config(config)

        mock_save.assert_called_once_with(config)

    def test_updates_cache_after_saving(
        self, config_service: ConfigService, config_repository: ConfigRepository
    ) -> None:
        config = AppConfig()
        mock_load = cast(MagicMock, config_repository.load)
        mock_save = cast(MagicMock, config_repository.save)

        config_service.save_config(config)
        result = config_service.get_config()

        assert result is config

        mock_save.assert_called_once_with(config)
        mock_load.assert_not_called()


def test_resets_config(config_service: ConfigService, config_repository: ConfigRepository) -> None:
    mock_save = cast(MagicMock, config_repository.save)

    result = config_service.reset_config()

    assert result == AppConfig()
    mock_save.assert_called_once_with(result)


class TestUpdateConfig:
    def test_updates_backup_config(
        self,
        config_service: ConfigService,
        config_repository: ConfigRepository,
    ) -> None: ...

    def test_replaces_backup_config_values(
        self,
        config_service: ConfigService,
        config_repository: ConfigRepository,
        tmp_path: Path,
    ) -> None: ...

    def test_rejects_unsupported_section(
        self,
        config_service: ConfigService,
        config_repository: ConfigRepository,
    ) -> None: ...
