from pathlib import Path

from yandex_music_backup.modules.config.presentation.cli.renderers import (
    ConfigRenderer,
)
from yandex_music_backup.modules.config.presentation.cli.view_models.config import (
    AppConfigViewModel,
)
from yandex_music_backup.modules.config.presentation.cli.view_models.config.sections import (
    BackupConfigViewModel,
)


class TestConfigRenderer:
    def test_renders_config(self, tmp_path: Path) -> None:

        config = AppConfigViewModel(backup=BackupConfigViewModel(directory=tmp_path))  # type: ignore[arg-type]

        table = ConfigRenderer.render(config)

        assert table.title == "Конфигурация приложения"
        assert table.row_count == 2
