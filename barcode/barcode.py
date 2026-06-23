from pyzbar.pyzbar import decode
from PIL import Image

image_path = './img/250a.jpg'
# 160a
# allowed_barcode = '4011209004740'
# 250a
allowed_barcode = '4011209004764'
# 315a
# allowed_barcode = '4011209004528'
# 400a
# allowed_barcode = '4011209004818'


def check_barcode(image_path, allowed_barcode):
    try:

        image = Image.open(image_path)
        barcodes = decode(image)

        if not barcodes:
            return "Hiba: nem található vonalkód a képen"

        for barcode in barcodes:
            barcode_data = barcode.data.decode("utf-8")

            if barcode_data == allowed_barcode:
                return f"Sikeres: a vonalkód tartalma megegyezik: {barcode_data}"
            else:
                return f"Hiba: a vonalkód tartalma nem egyezik meg. Talált vonalkód: {barcode_data}, Elvárt: {allowed_barcode}"

    except FileNotFoundError:
        return "Hiba: a képfájl nem találtható!"
    except Exception as e:
        return f"Hiba történt: {str(e)}"


result = check_barcode(image_path, allowed_barcode)
print(result)
