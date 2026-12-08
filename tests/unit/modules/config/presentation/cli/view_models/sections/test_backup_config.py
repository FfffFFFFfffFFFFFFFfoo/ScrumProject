from pathlib import Path

from yandex_music_backup.modules.config.presentation.cli.view_models.config.sections import (
    BackupConfigViewModel,
)


class TestBackupConfigViewModel:
    def test_formats_configured_directory(self, tmp_path: Path) -> None:
        view_model = BackupConfigViewModel(
            directory=tmp_path,  # type: ignore[arg-type]
        )

        assert view_model.directory == str(tmp_path)

    def test_formats_unconfigured_directory(self) -> None:
        view_model = BackupConfigViewModel(
            directory=None,  # type: ignore[arg-type]
        )

        assert view_model.directory == "Не задана"
