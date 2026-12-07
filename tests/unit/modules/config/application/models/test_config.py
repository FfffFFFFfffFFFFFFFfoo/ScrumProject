from pathlib import Path
from typing import LiteralString

import pytest
from pydantic import ValidationError

from yandex_music_backup.modules.config.application.exceptions import ConfigValidationCode
from yandex_music_backup.modules.config.application.models import BackupConfig


class TestBackupConfig:
    def test_accepts_none(self) -> None:
        config = BackupConfig(directory=None)

        assert config.directory is None

    def test_accepts_existing_directory(self, tmp_path: Path) -> None:
        config = BackupConfig(directory=tmp_path)

        assert config.directory == tmp_path

    def test_accepts_nonexisting_directory(self, tmp_path: Path) -> None:
        path = tmp_path / "nonexistent_directory"
        config = BackupConfig(directory=path)

        assert config.directory == path

    def test_rejects_relative_path(self) -> None:
        with pytest.raises(ValidationError) as exc_info:
            BackupConfig(directory=Path("relative/path"))

        self._assert_error_code(exc_info, ConfigValidationCode.RELATIVE_PATH)

    def test_rejects_file(self, tmp_path: Path) -> None:
        file_path = tmp_path / "file.txt"
        file_path.touch()

        with pytest.raises(ValidationError) as exc_info:
            BackupConfig(directory=file_path)

        self._assert_error_code(exc_info, ConfigValidationCode.NOT_DIRECTORY)

    @staticmethod
    def _assert_error_code(
        exc_info: pytest.ExceptionInfo[ValidationError],
        expected_code: LiteralString,
    ) -> None:
        assert exc_info.value.errors()[0]["type"] == expected_code
