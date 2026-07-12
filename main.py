import qrcode

import os


class QRCodeBase:
    def __init__(self, base_name="qrcode"):
        self.base_name = f"{base_name}.png"
        self.path = os.path.join(os.path.expanduser("~"), "Downloads")
        self.full_path = os.path.join(self.path, self.base_name)


class QRCodeGenerator(QRCodeBase):
    def __init__(
        self,
        data,
        base_name="qrcode",
    ):
        self.data = data
        super().__init__(base_name)

    def generate_qrcode(self):
        qr = qrcode.QRCode()
        qr.add_data(self.data)
        qr.make(fit=False)

        img = qr.make_image()
        img.save(self.full_path)  # type: ignore

        print("qr code generated successfully 🎉")


# data = str(input("enter qrcode data: "))
data = "AhmooD9ju8daixu3wo5aijai3pook4iek7VieCh0fah9Aid1ad7keishohy5Fidaiw2niegohxoan0lieFeic6biek3aatauTahx"

QRCodeGenerator(data=data).generate_qrcode()
