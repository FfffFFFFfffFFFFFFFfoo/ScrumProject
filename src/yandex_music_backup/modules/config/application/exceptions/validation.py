from typing import Final, LiteralString

from yandex_music_backup.modules.config.application.exceptions.base import ConfigError


class ConfigValidationError(ConfigError):
    """Данные конфигурации не прошли проверку"""

    def __init__(self, codes: tuple[str, ...]) -> None:
        self.codes = codes
        super().__init__(", ".join(codes))


class ConfigValidationCode:
    RELATIVE_PATH: Final[LiteralString] = "relative_path"
    NOT_DIRECTORY: Final[LiteralString] = "not_directory"
