import pytest

from yandex_music_backup.common.cli import CliIO
from yandex_music_backup.modules.config.application.exceptions import (
    ConfigError,
    ConfigFormatError,
    ConfigReadError,
    ConfigValidationCode,
    ConfigValidationError,
    ConfigWriteError,
)
from yandex_music_backup.modules.config.presentation.cli.error_handler import ConfigErrorHandler


class SomeUnknownConfigError(ConfigError):
    pass


class TestConfigErrorHandler:
    @pytest.mark.parametrize(
        ("error", "expected"),
        [
            pytest.param(
                ConfigFormatError(),
                "Некорректный JSON в файле конфигурации",
                id="format-error",
            ),
            pytest.param(
                ConfigReadError(),
                "Не удалось прочитать конфигурацию",
                id="read-error",
            ),
            pytest.param(
                ConfigWriteError(),
                "Не удалось сохранить конфигурацию",
                id="write-error",
            ),
            pytest.param(
                ConfigError(),
                "Ошибка конфигурации",
                id="base-error",
            ),
            pytest.param(
                SomeUnknownConfigError(),
                "Ошибка конфигурации",
                id="unknown-error",
            ),
        ],
    )
    def test_prints_error_message(
        self,
        cli_io: CliIO,
        error: ConfigError,
        expected: str,
    ) -> None:
        ConfigErrorHandler.handle(error, cli_io)

        actual = cli_io.stderr.export_text().strip()

        assert actual == expected

    @pytest.mark.parametrize(
        "error",
        [
            pytest.param(ConfigFormatError(), id="format-error"),
            pytest.param(
                ConfigValidationError(codes=()),
                id="validation-error",
            ),
        ],
    )
    def test_prints_reset_instruction(
        self,
        cli_io: CliIO,
        error: ConfigError,
    ) -> None:
        ConfigErrorHandler.handle(error, cli_io)

        actual = cli_io.stdout.export_text().strip()

        assert actual == "Для пересоздания конфигурации выполните ymb config reset"

    class TestConfigValidationError:
        @pytest.mark.parametrize(
            ("code", "expected"),
            [
                pytest.param(
                    ConfigValidationCode.RELATIVE_PATH,
                    "Путь должен быть абсолютным",
                    id="relative-path",
                ),
                pytest.param(
                    ConfigValidationCode.NOT_DIRECTORY,
                    "Указанный путь не является директорией",
                    id="not-directory",
                ),
                pytest.param(
                    "unknown",
                    "Некорректная структура или значения конфигурации",
                    id="unknown-code",
                ),
            ],
        )
        def test_prints_error_codes(self, cli_io: CliIO, code: str, expected: str) -> None:
            ConfigErrorHandler.handle(ConfigValidationError((code,)), cli_io)

            actual = cli_io.stderr.export_text().strip()

            assert actual == expected

        @pytest.mark.parametrize(
            ("codes", "expected"),
            [
                pytest.param(
                    (
                        ConfigValidationCode.RELATIVE_PATH,
                        ConfigValidationCode.RELATIVE_PATH,
                    ),
                    "Путь должен быть абсолютным",
                    id="duplicate-code",
                ),
                pytest.param(
                    ("unknown-1", "unknown-2"),
                    "Некорректная структура или значения конфигурации",
                    id="different-codes-same-message",
                ),
                pytest.param(
                    (
                        ConfigValidationCode.RELATIVE_PATH,
                        ConfigValidationCode.NOT_DIRECTORY,
                        ConfigValidationCode.RELATIVE_PATH,
                    ),
                    "Путь должен быть абсолютным\nУказанный путь не является директорией",
                    id="duplicates-preserve-order",
                ),
            ],
        )
        def test_removes_duplicate_messages(
            self,
            cli_io: CliIO,
            codes: tuple[str, ...],
            expected: str,
        ) -> None:
            ConfigErrorHandler.handle(ConfigValidationError(codes), cli_io)

            actual = cli_io.stderr.export_text().strip()

            assert actual == expected

        @pytest.mark.parametrize(
            ("codes", "expected"),
            [
                pytest.param(
                    (
                        ConfigValidationCode.NOT_DIRECTORY,
                        "unknown",
                        ConfigValidationCode.RELATIVE_PATH,
                    ),
                    (
                        "Указанный путь не является директорией\n"
                        "Некорректная структура или значения конфигурации\n"
                        "Путь должен быть абсолютным"
                    ),
                    id="not-directory-default-relative",
                ),
                pytest.param(
                    (
                        ConfigValidationCode.RELATIVE_PATH,
                        ConfigValidationCode.NOT_DIRECTORY,
                        "unknown",
                    ),
                    (
                        "Путь должен быть абсолютным\n"
                        "Указанный путь не является директорией\n"
                        "Некорректная структура или значения конфигурации"
                    ),
                    id="relative-not-directory-default",
                ),
            ],
        )
        def test_preserves_message_order(
            self,
            cli_io: CliIO,
            codes: tuple[str, ...],
            expected: str,
        ) -> None:
            ConfigErrorHandler.handle(ConfigValidationError(codes), cli_io)

            actual = cli_io.stderr.export_text().strip()

            assert actual == expected
