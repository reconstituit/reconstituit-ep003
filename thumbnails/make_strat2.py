"""Miniatura în straturi: Castro în față, Trump în spatele lui, Ceaușescu în spatele lui Trump; fundal: steagul Cubei.
python3 thumbnails/make_strat.py <dosar cu castro/ceausescu/trump_isne.png> <out.jpg> [culoare 0..1]
Decupajele: isnet-general-use; fotografiile sunt descărcate de proprietar, fețele rămân neatinse (doar tonuri). Surse: episodes/publish/surse-miniatura.md"""
import sys,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H=1920,1080; D,OUT=sys.argv[1:3]; K=float(sys.argv[3]) if len(sys.argv)>3 else 0.; F="/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
rng=np.random.default_rng(7); yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def noise(s): 
    n=np.zeros((H,W),np.float32)
    for k in(4,8,16,32): n+=cv2.resize(rng.random((k*9//16+2,k)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)/k**.5
    n=(n-n.min())/(n.max()-n.min()); return n**s
# ---- fundal: steagul Cubei, uzat, în penumbră
S2=2; f=Image.new("RGB",(W*S2,H*S2)); d=ImageDraw.Draw(f); h=H*S2/5
for i in range(5): d.rectangle((0,i*h,W*S2,(i+1)*h),fill=((18,46,120) if i%2==0 else (196,192,184)))
d.polygon([(0,0),(H*S2*.92,H*S2/2),(0,H*S2)],fill=(186,16,24)); f=f.resize((W,H),Image.LANCZOS)
bg=np.asarray(f).astype(np.float32); fold=.5+.5*np.sin(xx/150+1.4*np.sin(yy/330+.6)+.5*noise(1)*6); bg*=(.45+.65*fold)[...,None]; bg*=(.55+.6*noise(1.2))[...,None]
bg=cv2.GaussianBlur(bg,(0,0),5); v=np.clip(1.15-np.hypot((xx-1250)/1500,(yy-380)/900),0,1)**1.1; bg*=(.14+1.02*v)[...,None]
sm=noise(2.2)*np.clip((yy-200)/900,0,1); bg=bg*(1-.35*sm[...,None])+sm[...,None]*np.array([70,28,22]); C=bg
# ---- figurile
def tone(im,lo,hi,g,tint):
    a=im.astype(np.float32); y=a@np.array([.299,.587,.114],np.float32); q0,q1=lo,hi; n=np.clip((y-q0)/(q1-q0),0,1)**g; n=n*n*(3-2*n)*.45+n*.55
    bw=n[...,None]*np.array(tint,np.float32); col=a*np.minimum((n*255)/(y+8),1.6)[...,None]; return np.clip(bw*(1-K)+col*K,0,255)
def place(rgb,al,s,x,y,sharp=.6,edge=1.2):
    h,w=al.shape; r=cv2.resize(rgb,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC if s>1 else cv2.INTER_AREA); m=cv2.resize(al,(r.shape[1],r.shape[0]),interpolation=cv2.INTER_CUBIC if s>1 else cv2.INTER_AREA)
    b=cv2.GaussianBlur(r,(0,0),2.2); r=np.clip(r+(r-b)*sharp,0,255); m=np.clip((cv2.GaussianBlur(m,(0,0),edge)-.18)/.70,0,1)
    R=np.zeros((H,W,3),np.float32); M=np.zeros((H,W),np.float32); x0,y0=max(0,x),max(0,y); x1,y1=min(W,x+r.shape[1]),min(H,y+r.shape[0]); R[y0:y1,x0:x1]=r[y0-y:y1-y,x0-x:x1-x]; M[y0:y1,x0:x1]=m[y0-y:y1-y,x0-x:x1-x]; return R,M
def comp(C,R,M,shadow=.8,rim=(255,60,40),rimk=.55,dx=26):
    sh=cv2.GaussianBlur(np.roll(M,dx,1),(0,0),38); C=C*(1-shadow*sh)[...,None]
    inn=np.clip(M-cv2.GaussianBlur(np.roll(np.roll(M,-7,1),5,0),(0,0),6),0,1)*M   # lumină roșie pe marginea din dreapta
    R=R+inn[...,None]*np.array(rim,np.float32)*rimk; return C*(1-M[...,None])+R*M[...,None]
def load(n): a=np.asarray(Image.open(f"{D}/{n}_isne.png")).astype(np.float32); m=a[...,3]/255; from scipy.ndimage import binary_fill_holes as bf; return a[...,:3],np.maximum(m,bf(m>.5).astype(np.float32)*(cv2.erode(bf(m>.5).astype(np.uint8),np.ones((5,5)))))
# Ceaușescu, cel mai în spate; umerii continuă în întuneric
r,a=load("ceausescu"); a=cv2.GaussianBlur(cv2.erode(a,np.ones((3,3))),(0,0),.9); r=cv2.fastNlMeansDenoisingColored(r.astype(np.uint8),None,3,8,5,15).astype(np.float32); s=1.32; X,Y=935,22
sh=Image.new("L",(W*2,H*2),0); d=ImageDraw.Draw(sh); P=[(X+75*s,Y+262*s),(X-20*s,Y+300*s),(X-62*s,Y+372*s),(X-110*s,1080),(X+372*s,1080),(X+360*s,Y+392*s),(X+318*s,Y+312*s),(X+222*s,Y+266*s)]; d.polygon([(p*2,q*2) for p,q in P],fill=255); sh=np.asarray(sh.resize((W,H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(3))).astype(np.float32)/255
cl=np.ones((H,W,3),np.float32)*np.array([27,24,25]); cl*=(.8+.4*noise(1))[...,None]
R,M=place(tone(cv2.resize(cv2.resize(r,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC),(r.shape[1],r.shape[0]),interpolation=cv2.INTER_AREA),6,262,1.42,(246,238,230)),a,s,X,Y,.75,2.0)
e=np.ones_like(M); xe=X+298*s; ye=Y+375*s; e*=np.clip((xe-xx)/70,0,1)*np.clip((ye-yy)/60,0,1)*np.clip((xx-X)/70,0,1); M2=np.maximum(M*np.where(yy>Y+255*s,e,1),0); gr=cv2.GaussianBlur(rng.normal(0,1,(H,W)).astype(np.float32),(0,0),1.1); R=R+gr[...,None]*13*M[...,None]; T=np.maximum(M2,sh); R=(R*M2[...,None]+cl*(1-M2)[...,None]); C=comp(C,R*.88,T,.8,rimk=.12)
# Trump, la mijloc
# oglindit la cererea proprietarului: arată spre Castro; Ceaușescu e în spatele lui
r,a=load("trump"); a[:600,1290:]=0; r,a=r[:,::-1].copy(),a[:,::-1].copy(); R,M=place(tone(r,6,238,.92,(236,226,220)),a,.84,1500-int((1700-760)*.84),-136,.5,.8); C=comp(C,R*.94,M,.85,rimk=.35)
# Castro, în față
r,a=load("castro"); hh,ww=a.shape; j=Image.new("L",(ww*3,hh*3),0); d=ImageDraw.Draw(j)
for P in([(-9,306),(4,316),(104,384),(72,428),(8,508),(-9,516)],[(-9,522),(60,492),(110,487),(200,505),(258,492),(288,458),(330,470),(380,500),(500,505),(506,536),(560,568),(602,620),(613,645),(652,682),(682,722),(702,790),(720,900),(724,985),(-9,985)]): d.polygon([(3*p,3*q) for p,q in P],fill=255)
j=np.asarray(j.resize((ww,hh),Image.LANCZOS)).astype(np.float32)/255; a=np.maximum(a*np.where((np.indices(a.shape)[0]>505)&(j<.02),0,1),j)
R,M=place(tone(r,14,226,.90,(255,250,242)),a,1.5,-92,-34,.55,1.2); C=comp(C,R,M,.95,rimk=.6,dx=34)
# ---- jos întunecat, granulație, text
g=np.clip((yy-560)/360,0,1)**.9*np.clip((xx-420)/380,.18,1); C=C*(1-.88*g)[...,None]; C*= (1-.35*np.clip(np.hypot((xx-960)/1250,(yy-520)/760)-.75,0,1))[...,None]; C+=rng.normal(0,3.2,(H,W,1))
im=Image.fromarray(np.clip(C,0,255).astype(np.uint8)); f1=ImageFont.truetype(F,150); f2=ImageFont.truetype(F,250); L1,L2=sys.argv[-2:]; xr=1872
def txt(t,f,x,y,c):
    global im; s=Image.new("L",(W,H),0); ImageDraw.Draw(s).text((x,y),t,font=f,fill=255,anchor="rs",stroke_width=20); im.paste((0,0,0),(8,10),s.filter(ImageFilter.GaussianBlur(14)).point(lambda v:int(v*.9))); ImageDraw.Draw(im).text((x,y),t,font=f,fill=c,anchor="rs",stroke_width=9,stroke_fill=(0,0,0))
txt(L1,f1,xr-6,676,(255,255,255)); txt(L2,f2,xr,936,(255,36,28))
im.resize((1280,720),Image.LANCZOS).save(OUT,quality=94)
