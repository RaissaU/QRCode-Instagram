#import qrcode

#data = "https://www.instagram.com/codigoemconstrucao?igsh=MXVnbWg3bm5teWNucg%3D%3D&utm_source=qr"

#img = qrcode.make(data)

#img.save("qrcode_instagramRaissa.png")
import qrcode
from PIL import Image 

# -----------------------------
# Dados do QR Code
# -----------------------------
dados = "https://www.instagram.com/codigoemconstrucao?igsh=MXVnbWg3bm5teWNucg%3D%3D&utm_source=qr"
# coloque seu link ou texto aqui

# -----------------------------
# Criar QR Code
# -----------------------------
qr = qrcode.QRCode(
    version=1,
    box_size=10,
    border=4
)
qr.add_data(dados)
qr.make(fit=True)

# -----------------------------
# Criar imagem base do QR Code (preto e branco)
# -----------------------------
img = qr.make_image(fill_color="black", back_color="white").convert("RGB")

# -----------------------------
# Aplicar degradê
# -----------------------------
width, height = img.size
for x in range(width):
    for y in range(height):
        r, g, b = img.getpixel((x, y))
        if (r, g, b) == (0, 0, 0):  # apenas os pixels pretos
            r_new = int(255 * y / height)      # vermelho aumenta de cima pra baixo
            g_new = 0
            b_new = int(255 * (height - y) / height)  # azul diminui de cima pra baixo
            img.putpixel((x, y), (r_new, g_new, b_new))

# -----------------------------
# Adicionar logo no centro
# -----------------------------
try:
    logo = Image.open("logo.png")  # coloque o arquivo logo.png na mesma pasta

    # Reduzir logo para caber no QR Code
    basewidth = 70
    wpercent = (basewidth / float(logo.size[0]))
    hsize = int((float(logo.size[1]) * float(wpercent)))
    logo = logo.resize((basewidth, hsize), Image.ANTIALIAS)

    # Posicionar logo no centro
    pos = ((img.size[0] - logo.size[0]) // 2, (img.size[1] - logo.size[1]) // 2)
    img.paste(logo, pos, mask=logo)
except FileNotFoundError:
    print(" Logo não encontrado. Gerando QR Code sem logo.")

# -----------------------------
# Mostrar e salvar QR Code
# -----------------------------
img.show()
img.save("qrcode_degrade_logo.png")

print("QR Code com degradê e logo gerado com sucesso!")
