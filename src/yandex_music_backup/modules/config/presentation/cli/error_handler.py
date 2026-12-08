from typing import ClassVar

from rich.text import Text

from yandex_music_backup.common.cli import CliIO
from yandex_music_backup.common.cli.styles import CliStyle
from yandex_music_backup.modules.config.application.exceptions import (
    ConfigError,
    ConfigFormatError,
    ConfigReadError,
    ConfigValidationCode,
    ConfigValidationError,
    ConfigWriteError,
)


class ConfigErrorHandler:
    _VALIDATION_MESSAGES: ClassVar[dict[str, str]] = {
        ConfigValidationCode.RELATIVE_PATH: "Путь должен быть абсолютным",
        ConfigValidationCode.NOT_DIRECTORY: "Указанный путь не является директорией",
    }

    @classmethod
    def handle(cls, error: ConfigError, io: CliIO) -> None:
        match error:
            case ConfigFormatError():
                message = "Некорректный JSON в файле конфигурации"

            case ConfigReadError():
                message = "Не удалось прочитать конфигурацию"

            case ConfigWriteError():
                message = "Не удалось сохранить конфигурацию"

            case ConfigValidationError() as error:
                messages = [
                    cls._VALIDATION_MESSAGES.get(
                        code, "Некорректная структура или значения конфигурации"
                    )
                    for code in error.codes
                ]
                message = "\n".join(dict.fromkeys(messages))

            case _:
                message = "Ошибка конфигурации"

        io.stderr.print(message, style=CliStyle.ERROR)

        if isinstance(error, (ConfigFormatError, ConfigValidationError)):
            io.stdout.print(
                Text.assemble(
                    (
                        "Для пересоздания конфигурации выполните ",
                        CliStyle.MUTED,
                    ),
                    ("ymb config reset", CliStyle.INFO),
                )
            )
