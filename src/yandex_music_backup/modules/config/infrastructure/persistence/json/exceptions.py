from pathlib import Path

from yandex_music_backup.modules.config.application.exceptions import (
    ConfigFormatError,
    ConfigNotFoundError,
    ConfigReadError,
    ConfigValidationError,
    ConfigWriteError,
)


class JsonConfigError(Exception):
    """Базовая ошибка при работе с JSON-конфигурацией"""

    def __init__(self, path: Path, message: str) -> None:
        self.path = path
        super().__init__(f"{message}: {path}")


class JsonConfigNotFoundError(JsonConfigError, ConfigNotFoundError):
    """Файл конфигурации не найден"""

    def __init__(self, path: Path) -> None:
        JsonConfigError.__init__(self, path, "Файл конфигурации не найден")


class JsonConfigFormatError(JsonConfigError, ConfigFormatError):
    """Файл конфигурации содержит некорректный JSON"""

    def __init__(self, path: Path) -> None:
        JsonConfigError.__init__(self, path, "Некорректный JSON в файле конфигурации")


class JsonConfigReadError(JsonConfigError, ConfigReadError):
    """Не удалось прочитать файл конфигурации"""

    def __init__(self, path: Path) -> None:
        JsonConfigError.__init__(self, path, "Не удалось прочитать файл конфигурации")


class JsonConfigValidationError(JsonConfigError, ConfigValidationError):
    """Данные конфигурации не соответствуют ожидаемой схеме"""

    def __init__(self, path: Path) -> None:
        JsonConfigError.__init__(self, path, "Некорректные данные в файле конфигурации")


class JsonConfigWriteError(JsonConfigError, ConfigWriteError):
    """Не удалось сохранить файл конфигурации"""

    def __init__(self, path: Path) -> None:
        JsonConfigError.__init__(self, path, "Не удалось сохранить файл конфигурации")
