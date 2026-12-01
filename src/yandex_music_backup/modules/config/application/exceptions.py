class ConfigRepositoryError(Exception):
    """Ошибка при выполнении операции с репозиторием конфигурации"""


class ConfigNotFoundError(ConfigRepositoryError):
    """Конфигурация не найдена"""


class ConfigFormatError(ConfigRepositoryError):
    """Неверный формат конфигурации"""


class ConfigReadError(ConfigRepositoryError):
    """Не удалось прочитать конфигурацию"""


class ConfigValidationError(ConfigRepositoryError):
    """Данные конфигурации не прошли проверку"""


class ConfigWriteError(ConfigRepositoryError):
    """Не удалось записать конфигурацию"""
