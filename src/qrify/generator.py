import os
import uuid

import qrcode
import typer
from qrcode.image.styledpil import StyledPilImage
from qrcode.image.styles.moduledrawers import CircleModuleDrawer
from qrcode.image.styles.moduledrawers.svg import SvgPathCircleDrawer
from qrcode.image.svg import SvgFillImage, SvgPathFillImage


class QRCodeBase:
    def __init__(self, base_name: str = "qrcode", file_format: str = "png"):
        self.file_format = file_format.lower()

        if base_name == "qrcode":
            prefix = uuid.uuid4().hex[:6]
            self.base_name = f"{base_name}_{prefix}.{self.file_format}"
        else:
            self.base_name = f"{base_name}.{self.file_format}"

        self.path = os.path.join(os.path.expanduser("~"), "Downloads")
        self.full_path = os.path.join(self.path, self.base_name)

        os.makedirs(self.path, exist_ok=True)


class QRCodeGenerator(QRCodeBase):
    def __init__(
        self,
        data: str,
        file_format: str = "png",
        base_name: str = "qrcode",
        style: str = "square",
    ):
        self.data = data
        self.style = style
        super().__init__(base_name, file_format)

    def _get_qrcode_style(self):
        style_dict = {}
        if self.style == "dots":
            if self.file_format == "svg":
                style_dict = {
                    "image_factory": SvgPathFillImage,
                    "module_drawer": SvgPathCircleDrawer(),
                }
            else:
                style_dict = {
                    "image_factory": StyledPilImage,
                    "module_drawer": CircleModuleDrawer(),
                }

        elif self.file_format == "svg":
            style_dict = {"image_factory": SvgFillImage}

        return style_dict

    def generate_qrcode(self) -> None:
        qr = qrcode.QRCode(
            border=2,
            box_size=30,
            error_correction=qrcode.constants.ERROR_CORRECT_H,  # type: ignore
        )
        qr.add_data(self.data)
        qr.make(fit=True)

        style = self._get_qrcode_style()

        if self.file_format == "svg":
            img = qr.make_image(**style)
            img.save(self.full_path)  # type:ignore

        else:
            img = qr.make_image(**style).convert("RGB")  # type:ignore

            img.save(self.full_path)

        typer.secho(f"QR code saved: {self.full_path} 🎉", fg=typer.colors.GREEN)
