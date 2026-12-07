from dataclasses import dataclass

from rich.console import Console


@dataclass(frozen=True)
class CliIO:
    stdout: Console
    stderr: Console
