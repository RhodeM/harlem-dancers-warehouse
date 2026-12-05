from finals import *
from sheet import png, shoot
from PIL import Image
for k,lst in ICONS.items():
    for i,s in enumerate(lst):
        png(s.replace('<svg ','<svg width="400" height="400" ',1),f'cold/icon-{k}-{i}.png',404,404)
        im=Image.open(f'cold/icon-{k}-{i}.png'); im.resize((32,32),Image.LANCZOS).save(f'cold/icon-{k}-{i}-32.png')
shoot([(f'{k} {i}',s) for k,l in ICONS.items() for i,s in enumerate(l)],'icons.png',cols=3,cell=220)
