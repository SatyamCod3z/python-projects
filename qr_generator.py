import qrcode

url = input("enter url :").strip()
file_path = "qrcode.jpeg"

qr = qrcode.QRCode()
qr.add_data(url)

img = qr.make_image()
img.save(file_path)