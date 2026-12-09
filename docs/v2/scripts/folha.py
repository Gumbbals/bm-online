"""folha.py pdf ini fim saida.png [colunas] — folha de contato das páginas ini..fim (pymupdf), com o número de cada página."""
import sys, pymupdf
from PIL import Image, ImageDraw
f, a, b, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
cols = int(sys.argv[5]) if len(sys.argv) > 5 else 6
doc = pymupdf.open(f); ims = []
for i in range(a, b + 1):
    pix = doc[i - 1].get_pixmap(dpi=28)
    im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
    d = ImageDraw.Draw(im); d.rectangle([0, 0, 26, 12], fill='white'); d.text((2, 1), str(i), fill='red'); ims.append(im)
w, h = ims[0].size; rows = (len(ims) + cols - 1) // cols
sheet = Image.new('RGB', (cols * (w + 4), rows * (h + 4)), 'gray')
for k, im in enumerate(ims): sheet.paste(im, ((k % cols) * (w + 4), (k // cols) * (h + 4)))
sheet.save(out)
