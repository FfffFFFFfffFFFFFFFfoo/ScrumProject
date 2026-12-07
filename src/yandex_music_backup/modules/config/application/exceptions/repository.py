from yandex_music_backup.modules.config.application.exceptions.base import ConfigError


class ConfigRepositoryError(ConfigError):
    """Ошибка при выполнении операции с репозиторием конфигурации"""


class ConfigNotFoundError(ConfigRepositoryError):
    """Конфигурация не найдена"""


class ConfigFormatError(ConfigRepositoryError):
    """Неверный формат конфигурации"""


class ConfigReadError(ConfigRepositoryError):
    """Не удалось прочитать конфигурацию"""


class ConfigWriteError(ConfigRepositoryError):
    """Не удалось записать конфигурацию"""
