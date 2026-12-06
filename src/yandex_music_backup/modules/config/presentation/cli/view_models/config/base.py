from typing import ClassVar

from pydantic import BaseModel, ConfigDict


class BaseViewModel(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        from_attributes=True,
    )

    model_title: ClassVar[str] = "Конфигурация"
