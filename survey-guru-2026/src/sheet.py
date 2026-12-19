import sys, glob
from PIL import Image
d, pre = sys.argv[1], sys.argv[2]
fs = sorted(glob.glob(f'{d}/*.png'))
w, h = Image.open(fs[0]).size; per = 4
for k in range(0, len(fs), per):
    ims = [Image.open(f) for f in fs[k:k+per]]
    sheet = Image.new('RGB', (w*2, h*2), 'white')
    for i, im in enumerate(ims): sheet.paste(im, ((i % 2)*w, (i//2)*h))
    sheet.save(f'build/{pre}_{k//per}.png')
