"""Miniatura cu trei portrete: python3 thumbnails/make_trei.py <stânga> <mijloc> <dreapta> <out.jpg>. Fără fișiere = siluete (macheta).
Fotografiile le alege proprietarul; fețele rămân neatinse, se face doar decupaj, alb-negru și contrast."""
import sys,os
from PIL import Image,ImageDraw,ImageFont,ImageOps,ImageFilter,ImageEnhance
W,H=1920,1080; a=sys.argv[1:]; out=a[-1]; P=a[:3] if len(a)==4 else [None]*3
F="/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
X=[(0,700),(610,1310),(1220,1920)]; SK=90; S=Image.new("RGB",(W,H),(12,12,14))
def panou(p,w,tint):
    if p: im=ImageOps.autocontrast(ImageOps.grayscale(ImageOps.exif_transpose(Image.open(p))),cutoff=1); im=ImageOps.fit(im,(w,H),Image.LANCZOS,centering=(.5,.28)); im=ImageEnhance.Contrast(im).enhance(1.18); return ImageOps.colorize(im,(8,8,10),(250,246,238))
    im=Image.new("RGB",(w,H),tint); d=ImageDraw.Draw(im); g=tuple(int(c*.45) for c in tint); d.ellipse((w/2-190,150,w/2+190,640),fill=g); d.rounded_rectangle((w/2-330,680,w/2+330,1300),200,fill=g); d.rectangle((w/2-80,600,w/2+80,720),fill=g); return im
for i in(0,2,1):
    x0,x1=X[i]; w=x1-x0; im=panou(P[i],w,((92,96,104),(120,122,126),(92,96,104))[i]); m=Image.new("L",(w,H),0); d=ImageDraw.Draw(m); l=0 if i==0 else SK; r=w if i==2 else w-SK; d.polygon([(l if i else 0,0),(w,0),(r,H),(0,H)],fill=255); S.paste(im,(x0,0),m)
d=ImageDraw.Draw(S); [d.line([(x+SK,-10),(x,H+10)],fill=(226,30,28),width=16) for x in(610,1220)]
g=Image.new("L",(1,H)); [g.putpixel((0,y),int(225*max(0,(y-560)/520)**1.1)) for y in range(H)]; S.paste((0,0,0),(0,0),g.resize((W,H)))
f=ImageFont.truetype(F,300); s1,s2="DE CE ","CUBA?"; w1=d.textlength(s1,font=f); w2=d.textlength(s2,font=f); x=(W-w1-w2)/2; y=725; d=ImageDraw.Draw(S)
for t,xx,c in((s1,x,(255,255,255)),(s2,x+w1,(255,38,30))): d.text((xx,y),t,font=f,fill=c,stroke_width=16,stroke_fill=(0,0,0))
S.resize((1280,720),Image.LANCZOS).save(out,quality=93)
