# SPDX-License-Identifier: MIT
from pathlib import Path
import os
from PIL import Image,ImageDraw,ImageFont
layer=Image.new("RGBA",(3840,2160),(0,0,0,0));draw=ImageDraw.Draw(layer)
font=ImageFont.truetype(os.getenv('NOTO','/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc'),163,index=2)
digits=ImageFont.truetype(os.getenv('DEJAVU','/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'),170)
def spaced(txt,x,y,font,gap):
 xx=x-(sum(draw.textlength(c,font=font) for c in txt)+gap*(len(txt)-1))/2
 for c in txt:
  draw.text((xx+4,y+5),c,font=font,anchor='lm',fill=(0,0,0,138))
  draw.text((xx,y),c,font=font,anchor='lm',fill=(255,250,239));xx+=draw.textlength(c,font=font)+gap
spaced('摩纳哥',1450,1068,font,43);spaced('2006',2355,1070,digits,28)
draw.polygon([(1908,1146),(1922,1146),(1964,994),(1950,994)],fill=(233,47,34,255))
layer.save(Path(__file__).with_name('title.png'))
