from pathlib import Path

import pytest

from yandex_music_backup.modules.config.infrastructure.persistence.json import JsonConfigRepository


@pytest.fixture
def config_path(tmp_path: Path) -> Path:
    return tmp_path / "config.json"


@pytest.fixture
def json_config_repository(config_path: Path) -> JsonConfigRepository:
    return JsonConfigRepository(config_path)
