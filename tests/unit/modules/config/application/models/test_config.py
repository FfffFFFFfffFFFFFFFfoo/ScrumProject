from pathlib import Path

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

    def test_rejects_relative_path(self) -> None: ...

    def test_rejects_file(self, tmp_path: Path) -> None: ...
