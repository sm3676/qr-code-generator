import qrcode
import argparse
import os

parser = argparse.ArgumentParser()
parser.add_argument("--url", default="https://github.com/sm3676")

args = parser.parse_args()

url = args.url

if not os.path.exists("qr_codes"):
    os.makedirs("qr_codes")

img = qrcode.make(url)

file_path = "qr_codes/qrcode.png"

img.save(file_path)

print("QR Code generated successfully!")
print("Saved at:", file_path)