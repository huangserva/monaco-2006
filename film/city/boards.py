# SPDX-License-Identifier: MIT
"""Repaint the two optional place-name boards with Pillow and DejaVu Sans Bold."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont

LABELS=('MONACO','MONTE CARLO')
if __name__=='__main__':
    for name,word,ink in [('BoardRed',LABELS[0],'#b81e2b'),('BoardGreen',LABELS[1],'#09563f')]:
        canvas=Image.new('RGB',(2048,256),ink)
        draw=ImageDraw.Draw(canvas)
        font=ImageFont.truetype('DejaVuSans-Bold.ttf',194 if name=='BoardRed' else 176)
        gap=54 if name=='BoardRed' else 17
        x=(canvas.width-font.getlength(word)-gap*(len(word)-1))/2
        for letter in word:
            draw.text((x,128),letter,font=font,fill='#fff9ee',anchor='lm')
            x+=font.getlength(letter)+gap
        canvas.save(Path(__file__).resolve().parent/'tex'/('Skin_'+name+'.png'))
