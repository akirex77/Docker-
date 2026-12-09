
import qrcode

# QRコードにするURL
url = "https://ja.vite.dev/"

# QRコードを作成
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_L,
    box_size=1,
    border=2
)

qr.add_data(url)
qr.make(fit=True)

# QRコードをターミナルに表示
print("Vite公式ドキュメント QRコード")
qr.print_ascii()

# PNG画像として保存
img = qrcode.make(url)
img.save("vite_qrcode.png")

print("\nQRコードを vite_qrcode.png に保存しました！")
