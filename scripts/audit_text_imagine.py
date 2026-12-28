"""python scripts/audit_text_imagine.py <video720p> <dir>: foi de contact: mijlocul fiecărui plan + cuvintele rostite cât se vede"""
import sys,os,re,subprocess; sys.path.insert(0,"video"); import tl
from PIL import Image,ImageDraw,ImageFont
V,D=sys.argv[1:3]; os.makedirs(D,exist_ok=True); L,S,_=tl.build(); f=ImageFont.truetype("fonts/BarlowCondensed-Medium.ttf",25) if os.path.exists("fonts/BarlowCondensed-Medium.ttf") else ImageFont.load_default(25)
W=[(L[k][0]+a,L[k][0]+b,w) for k,v in tl.V.items() if k in L for w,a,b in v.get("w",[])]; W.sort(); cells=[]
for n,x in enumerate(S):
    a,b=x["t0"]/30,x["t1"]/30; t=(a+b)/2; p=f"{D}/{n:03d}.jpg"; subprocess.run(["ffmpeg","-v","error","-y","-ss",str(t),"-i",V,"-frames:v","1","-vf","scale=480:-1",p])
    words=" ".join(w for s,e,w in W if a-.15<=(s+e)/2<b); c=Image.new("RGB",(484,366),(20,20,20)); c.paste(Image.open(p),(2,2)); d=ImageDraw.Draw(c)
    line="";y=273
    for w in (f"[{n} {int(a)//60}:{a%60:04.1f} {x['id']}] "+words).split():
        if d.textlength(line+" "+w,font=f)>474: d.text((5,y),line,font=f,fill="white"); y+=27; line=w
        else: line=(line+" "+w).strip()
    d.text((5,y),line,font=f,fill="white"); cells.append(c)
for q in range(0,len(cells),20):
    s=Image.new("RGB",(484*4,366*5))
    for i,c in enumerate(cells[q:q+20]): s.paste(c,(i%4*484,i//4*366))
    s.save(f"{D}/foaie_{q//20}.jpg",quality=88)
