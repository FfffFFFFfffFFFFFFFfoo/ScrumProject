from rich.table import Table

from yandex_music_backup.modules.config.presentation.cli.renderers.components import (
    ModelTableBuilder,
)
from yandex_music_backup.modules.config.presentation.cli.view_models.config import (
    AppConfigViewModel,
)


class ConfigRenderer:
    @classmethod
    def render(cls, config: AppConfigViewModel) -> Table:
        return ModelTableBuilder.build(
            config,
            title=config.model_title,
        )
