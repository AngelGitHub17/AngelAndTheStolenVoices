#!/usr/bin/env python3
"""Icône et bannière : une porte entrouverte dans le noir."""
import os,random
from PIL import Image,ImageDraw,ImageFont,ImageFilter
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def porte(w,h,k,cx):
    W,H=w*4,h*4; im=Image.new("RGB",(W,H),(7,8,16)); d=ImageDraw.Draw(im); pw,ph=int(H*.36*k),int(H*.74*k); x=int(cx*W)-pw//2; y=int(H*.90)-ph
    g=Image.new("L",(W,H),0); q=ImageDraw.Draw(g); q.polygon([(x+int(pw*.60),y),(x+pw,y),(x+pw,y+ph),(x+int(pw*1.5),H),(x+int(pw*.3),H),(x+int(pw*.60),y+ph)],fill=210)
    im.paste(Image.new("RGB",(W,H),(250,176,84)),mask=g.filter(ImageFilter.GaussianBlur(H//14)).point(lambda v:int(v*.55))); d=ImageDraw.Draw(im)
    e=max(2,pw//14); d.rectangle((x-e,y-e,x+pw+e,y+ph),fill=(44,34,36)); d.rectangle((x,y,x+pw,y+ph),fill=(252,190,98))
    c=x+int(pw*.80); r=int(pw*.105); oy=y+int(ph*.40); d.ellipse((c-r,oy-r,c+r,oy+int(r*1.3)),fill=(10,9,16)); d.polygon([(c-int(r*1.8),y+ph),(c-int(r*1.5),oy+int(r*2)),(c-r//2,oy+r),(c+r//2,oy+r),(c+int(r*1.5),oy+int(r*2)),(c+int(r*1.8),y+ph)],fill=(10,9,16))
    b=int(pw*.62); d.polygon([(x,y),(x+b,y+int(ph*.045)),(x+b,y+int(ph*.985)),(x,y+ph)],fill=(92,46,34))
    for a0,a1 in((.13,.44),(.52,.88)): d.polygon([(x+int(b*.18),y+int(ph*a0)),(x+int(b*.82),y+int(ph*(a0+.015))),(x+int(b*.82),y+int(ph*(a1-.005))),(x+int(b*.18),y+int(ph*a1))],fill=(68,33,27))
    d.ellipse((x+int(b*.84),y+int(ph*.47),x+int(b*.95),y+int(ph*.47)+int(b*.11)),fill=(226,178,86)); return im.resize((w,h),Image.LANCZOS)
ic=porte(48,48,1.05,.5); ImageDraw.Draw(ic).rectangle((0,0,47,47),outline=(214,170,96)); ic.convert("RGBA").save(R+"/gfx/icon.png")
b=porte(256,128,1.02,.21); d=ImageDraw.Draw(b); fo=ImageFont.truetype(R+"/gfx/cinzel.ttf",29); d.text((172,40),"Angel",font=ImageFont.truetype(R+"/gfx/cinzel.ttf",34),fill=(238,92,104),anchor="mm"); d.text((172,64),"and the",font=ImageFont.truetype(R+"/gfx/cinzel.ttf",12),fill=(236,228,212),anchor="mm"); d.text((172,82),"Stolen Voices",font=ImageFont.truetype(R+"/gfx/cinzel.ttf",20),fill=(236,228,212),anchor="mm"); d.text((172,106),"Un jeu de DidiKaria",font=ImageFont.truetype(R+"/gfx/pixel.ttf",16),fill=(150,156,180),anchor="mm"); b.convert("RGBA").save(R+"/cia/banniere.png")
