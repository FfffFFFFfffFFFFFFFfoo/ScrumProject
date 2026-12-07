from pydantic import BaseModel
from rich import box
from rich.table import Table
from rich.text import Text

from yandex_music_backup.common.cli.styles import CliStyle


class ModelTableBuilder:
    @classmethod
    def build(
        cls,
        model: BaseModel,
        title: str | None = None,
    ) -> Table:
        table = Table(
            title=title,
            box=box.ROUNDED,
            header_style=CliStyle.HEADING,
        )

        table.add_column(
            "Параметр",
            no_wrap=True,
        )
        table.add_column(
            "Значение",
            overflow="fold",
        )

        cls._add_fields(table, model)

        return table

    @classmethod
    def _add_fields(
        cls,
        table: Table,
        model: BaseModel,
        prefix: str = "",
    ) -> None:
        for name, field in type(model).model_fields.items():
            value = getattr(model, name)

            field_title = field.title or name

            if isinstance(value, BaseModel):
                table.add_section()

                table.add_row(
                    Text(
                        f"{prefix}{field_title}",
                        style=CliStyle.SUBHEADING,
                    ),
                    "",
                )

                cls._add_fields(
                    table,
                    value,
                    prefix=f"{prefix}  ",
                )

                continue

            table.add_row(
                Text(f"{prefix}{field_title}", style=CliStyle.KEY),
                Text(str(value), style=CliStyle.VALUE),
            )
