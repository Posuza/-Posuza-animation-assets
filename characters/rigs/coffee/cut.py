import numpy as np
from PIL import Image
SHEET='/home/claude/posuza-assets/characters/alex/Alex_parts_sheet.png'
def crop(box):
    im=Image.open(SHEET).convert('RGBA'); x,y,w,h=box
    return im.crop((x,y,x+w,y+h))
# (x,y,w,h) from segmentation list, shifted by 2px pad
PARTS={
 'head_smile':(285,13,156,216),'head_laugh':(475,13,160,218),'head_worry':(678,14,162,216),
 'head_frown':(874,13,163,219),'head_forehead':(1068,13,181,214),'head_close':(1265,13,163,217),
 'torso':(296,245,284,302),'shorts':(334,560,196,170),
 'uarm_l':(597,242,96,145),'uarm_r':(767,242,93,142),
 'farm_l':(604,395,78,179),'farm_r':(776,395,78,179),
 'hand_l':(888,798,95,104),'hand_r':(1047,798,95,105),
 'ulleg_l':(572,579,102,177),'ulleg_r':(710,579,100,176),
 'llleg_l':(567,763,84,201),'llleg_r':(719,763,85,201),
 'shoe_l':(540,973,115,97),'shoe_r':(710,973,113,97),
}
if __name__=='__main__':
    import os; os.makedirs('parts',exist_ok=True)
    for k,b in PARTS.items():
        crop(b).save(f'parts/{k}.png')
    print('saved', len(PARTS))
