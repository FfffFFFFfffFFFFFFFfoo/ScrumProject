from functools import cached_property

from rich.console import Console

from yandex_music_backup.bootstrap.paths import CONFIG_FILE
from yandex_music_backup.common.cli import CLI_THEME, CliIO
from yandex_music_backup.modules.config.application.services import ConfigService
from yandex_music_backup.modules.config.infrastructure.persistence.json import (
    JsonConfigRepository,
)


class Container:
    @cached_property
    def _cli_io(self) -> CliIO:
        return CliIO(
            stdout=Console(theme=CLI_THEME, highlight=False, soft_wrap=True),
            stderr=Console(stderr=True, theme=CLI_THEME, highlight=False, soft_wrap=True),
        )

    def provide_cli_io(self) -> CliIO:
        return self._cli_io

    @cached_property
    def _config_service(self) -> ConfigService:
        return ConfigService(JsonConfigRepository(CONFIG_FILE))

    def provide_config_service(self) -> ConfigService:
        return self._config_service
