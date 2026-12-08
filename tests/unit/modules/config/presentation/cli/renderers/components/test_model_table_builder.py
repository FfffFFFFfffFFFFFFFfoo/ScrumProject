from pydantic import BaseModel, Field

from yandex_music_backup.common.cli import CliIO
from yandex_music_backup.modules.config.presentation.cli.renderers.components import (
    ModelTableBuilder,
)


class SimpleModel(BaseModel):
    name: str = Field(title="Название")
    enabled: bool


class NestedModel(BaseModel):
    child: SimpleModel = Field(title="Вложенная модель")
    enabled: bool


class EmptyModel(BaseModel):
    pass


class TestModelTableBuilder:
    def test_builds_table_with_fields(self, cli_io: CliIO) -> None:
        model = SimpleModel(
            name="Test",
            enabled=True,
        )

        table = ModelTableBuilder.build(model, title="Тестовая таблица")
        cli_io.stdout.print(table)
        output = cli_io.stdout.export_text()

        assert "Тестовая таблица" in output
        assert "Название" in output
        assert "Test" in output
        assert "enabled" in output
        assert "True" in output

    def test_builds_table_with_nested_model(self, cli_io: CliIO) -> None:
        model = NestedModel(
            child=SimpleModel(name="Test", enabled=True),
            enabled=False,
        )

        table = ModelTableBuilder.build(model)
        cli_io.stdout.print(table)
        output = cli_io.stdout.export_text()

        assert "Вложенная модель" in output
        assert "Название" in output
        assert "Test" in output
        assert "enabled" in output
        assert "True" in output
        assert "False" in output

        assert output.index("Вложенная модель") < output.index("Название")

    def test_builds_table_with_empty_model(self) -> None:
        table = ModelTableBuilder.build(EmptyModel())

        assert table.row_count == 0
