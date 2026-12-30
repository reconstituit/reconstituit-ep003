"""Miniatura în straturi: Castro în față, Ceaușescu în spatele lui, Trump în spatele lui Ceaușescu.
python3 thumbnails/make_strat.py <castro.png> <ceausescu.png> <trump.png> <out.jpg>  (decupaje cu fundal transparent); doar <out.jpg> = macheta cu siluete.
Fotografiile le alege proprietarul; fețele rămân neatinse."""
import sys
from PIL import Image,ImageDraw,ImageFont,ImageOps,ImageFilter,ImageEnhance
W,H=1920,1080; a=sys.argv[1:]; out=a[-1]; P=a[:3] if len(a)==4 else [None]*3; F="/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
# (centrul feței x, creștetul y, înălțimea figurii, luminozitate, ton): din spate în față
POZ={2:(1470,40,1180,.62,(150,40,40)),1:(1030,70,1290,.80,(120,110,100)),0:(520,40,1560,1.,(255,255,255))}; NUME=("CASTRO","CEAUȘESCU","TRUMP")
S=Image.new("RGB",(W,H)); d=ImageDraw.Draw(S); [d.line([(0,y),(W,y)],fill=(int(92-70*y/H),int(12-6*y/H),int(14-6*y/H))) for y in range(H)]
def fig(i,h):
    if P[i]: im=Image.open(P[i]).convert("RGBA"); im=im.crop(im.getchannel("A").getbbox()); w=int(im.width*h/im.height); return im.resize((w,h),Image.LANCZOS)
    k=h/1300; w=int(1000*k); im=Image.new("RGBA",(w,h),(0,0,0,0)); d=ImageDraw.Draw(im); c=((205,205,205,255),(150,150,150,255),(105,105,105,255))[i]; d.rounded_rectangle((20*k,740*k,980*k,1500*k),260*k,fill=c); d.rectangle((400*k,560*k,600*k,800*k),fill=c); d.ellipse((265*k,0,735*k,640*k),fill=c); return im
for i in(2,1,0):
    x,y,h,l,_=POZ[i]; im=fig(i,h); al=im.getchannel("A"); g=ImageOps.autocontrast(im.convert("L")) if P[i] else im.convert("L"); g=ImageEnhance.Contrast(g).enhance(1.15).point(lambda v,l=l:int(v*l)); X=int(x-im.width/2)
    sh=Image.new("L",(W,H),0); sh.paste(al,(X+38,y+10)); S.paste((0,0,0),(0,0),sh.filter(ImageFilter.GaussianBlur(34)).point(lambda v:int(v*.75)))
    S.paste(ImageOps.colorize(g,(8,6,8),(252,248,240)),(X,y),al)
    if not P[i]: d=ImageDraw.Draw(S); f=ImageFont.truetype(F,52); d.text((x,y+250),NUME[i],font=f,fill=(20,20,20),anchor="mm")
g=Image.new("L",(1,H)); [g.putpixel((0,y),int(235*max(0,(y-600)/480)**1.05)) for y in range(H)]; S.paste((0,0,0),(0,0),g.resize((W,H)))
f=ImageFont.truetype(F,265); d=ImageDraw.Draw(S); s1,s2="DE CE ","CUBA?"; w1=d.textlength(s1,font=f); x=(W-w1-d.textlength(s2,font=f))/2
for t,xx,c in((s1,x,(255,255,255)),(s2,x+w1,(255,38,30))): d.text((xx,705),t,font=f,fill=c,stroke_width=16,stroke_fill=(0,0,0))
S.resize((1280,720),Image.LANCZOS).save(out,quality=93)
