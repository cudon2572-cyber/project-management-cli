from dateutil import parser as date_parser
from rich.console import Console
from rich.table import Table

console = Console()


def parse_due_date(date_str: str | None) -> str | None:
    """Parses a date string into ISO YYYY-MM-DD format."""
    if not date_str:
        return None
    try:
        dt = date_parser.parse(date_str)
        return dt.strftime("%Y-%m-%d")
    except (ValueError, TypeError) as exc:
        raise ValueError(f"Invalid date format: '{date_str}'.") from exc


def print_success(message: str) -> None:
    console.print(f"[bold green]✔ {message}[/bold green]")


def print_error(message: str) -> None:
    console.print(f"[bold red]✖ {message}[/bold red]")


def print_table(title: str, columns: list[str], rows: list[list[str]]) -> None:
    table = Table(title=title, show_lines=True)
    for col in columns:
        table.add_column(col, style="cyan", no_wrap=False)
    for row in rows:
        table.add_row(*row)
    console.print(table) 