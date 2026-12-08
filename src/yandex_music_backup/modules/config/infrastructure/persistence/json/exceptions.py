from yandex_music_backup.modules.config.application.exceptions import (
    ConfigError,
    ConfigFormatError,
    ConfigNotFoundError,
    ConfigReadError,
    ConfigValidationError,
    ConfigWriteError,
)


class JsonConfigError(ConfigError):
    """Базовая ошибка при работе с JSON-конфигурацией"""


class JsonConfigNotFoundError(JsonConfigError, ConfigNotFoundError):
    """Файл конфигурации не найден"""


class JsonConfigFormatError(JsonConfigError, ConfigFormatError):
    """Файл конфигурации содержит некорректный JSON"""


class JsonConfigReadError(JsonConfigError, ConfigReadError):
    """Не удалось прочитать файл конфигурации"""


class JsonConfigValidationError(JsonConfigError, ConfigValidationError):
    """Данные конфигурации не соответствуют ожидаемой схеме"""


class JsonConfigWriteError(JsonConfigError, ConfigWriteError):
    """Не удалось сохранить файл конфигурации"""
