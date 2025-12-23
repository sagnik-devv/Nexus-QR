import qrcode
url = input("Enter the URL: ").strip()
file_path="qrcode.png"
qr=qrcode.QRCode()
qr.add_data(url)
qr.make(fit=True)
img=qr.make_image(fill='black',back_color='white')
img.save(file_path)
print(f"QR code saved to {file_path}")