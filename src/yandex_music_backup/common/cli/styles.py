from enum import StrEnum

from rich.theme import Theme


class CliStyle(StrEnum):
    INFO = "info"
    SUCCESS = "success"
    WARNING = "warning"
    ERROR = "error"
    MUTED = "muted"

    HEADING = "heading"
    SUBHEADING = "subheading"

    ACCENT = "accent"
    PATH = "path"
    VALUE = "value"
    KEY = "key"


CLI_THEME = Theme(
    {
        CliStyle.INFO: "cyan",
        CliStyle.SUCCESS: "green",
        CliStyle.WARNING: "yellow",
        CliStyle.ERROR: "bold red",
        CliStyle.MUTED: "dim",
        CliStyle.HEADING: "bold cyan",
        CliStyle.SUBHEADING: "bold yellow",
        CliStyle.ACCENT: "bold magenta",
        CliStyle.PATH: "underline cyan",
        CliStyle.VALUE: "bold",
        CliStyle.KEY: "dim cyan",
    }
)
