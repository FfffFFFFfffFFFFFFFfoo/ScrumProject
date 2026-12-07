from typing import ClassVar

from pydantic import Field

from yandex_music_backup.modules.config.presentation.cli.view_models.config.base import (
    BaseViewModel,
)
from yandex_music_backup.modules.config.presentation.cli.view_models.config.sections import (
    BackupConfigViewModel,
)


class AppConfigViewModel(BaseViewModel):
    backup: BackupConfigViewModel = Field(title="Резервное копирование")
    model_title: ClassVar[str] = "Конфигурация приложения"
