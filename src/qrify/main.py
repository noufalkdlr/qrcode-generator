import sys
from typing import Optional

import questionary
import typer
from questionary import Choice

from .generator import QRCodeGenerator

app = typer.Typer()


@app.command()
def main(
    data: Optional[str] = typer.Option(
        None, "--data", "-d", help="URL or text to encode"
    ),
    file_format: Optional[str] = typer.Option(
        None, "--format", "-f", help="Output format: png or svg"
    ),
    base_name: Optional[str] = typer.Option(
        None, "--name", "-n", help="Output filename without extension"
    ),
    style: Optional[str] = typer.Option(
        None, "--style", "-s", help="QR code style: square or dots"
    ),
) -> None:

    if not data:
        data = questionary.text("Enter data for qrcode:").ask()

    if not data or not data.strip():
        print("QR code data cannot be empty")
        sys.exit(1)

    if not file_format:
        file_format = questionary.select(
            "select qrcode format", choices=["png", "svg"]
        ).ask()

    if not file_format:
        sys.exit(1)

    if not style:
        style = questionary.select(
            "select qrcode style",
            choices=[
                Choice("Square (classic)", value="square"),
                Choice("Dotted (circular)", value="dots"),
            ],
        ).ask()

        if not style:
            sys.exit(1)

    if base_name is None:
        base_name = questionary.text("Enter file name (optional):").ask() or "qrcode"

    if not base_name or not base_name.strip():
        base_name = "qrcode"

    QRCodeGenerator(
        data=data.strip(),
        file_format=file_format,
        base_name=base_name,
        style=style,
    ).generate_qrcode()


if __name__ == "__main__":
    app()
