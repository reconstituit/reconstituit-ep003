"""Cadrele realiste: 2.5D din adâncime, ceață, praf, ninsoare, ploaie, girofar, pâlpâire, granulație. Totul pe uint8 cu OpenCV."""
import cv2,numpy as np,math,os,glob
S=int(os.environ.get("SCALE","1")); W,H=1920*S,1080*S; W0,H0=1920,1080; cv2.setNumThreads(1)
R=os.environ.get("ASSETS","assets")
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
CX,CY=(W-1)/2,(H-1)/2
NX,NY=xx-CX,yy-CY
r2=(NX/(W*.62))**2+(NY/(H*.68))**2
VIG=cv2.merge([np.clip(255*(1-.36*np.clip(r2-.35,0,1.4)),0,255).astype(np.uint8)]*3)
_rng=np.random.default_rng(5)
GR=[]
for k in range(6):
    g=_rng.normal(0,1,(H//2+40,W//2+40)).astype(np.float32); g=cv2.GaussianBlur(g,(0,0),.6); g/=g.std(); g=cv2.resize(g,(W+80,H+80),interpolation=cv2.INTER_LINEAR); GR.append(np.clip(128+g*3.0,0,255).astype(np.uint8))
def seed(s): return sum((i+1)*ord(c) for i,c in enumerate(s))%100003
def noise(w,h,sx,sy,sd):
    r=np.random.default_rng(sd); F=np.fft.rfft2(r.normal(size=(h,w))); fy=np.fft.fftfreq(h)[:,None]*h; fx=np.fft.rfftfreq(w)[None]*w
    f=np.hypot(fx*sx,fy*sy); a=np.fft.irfft2(F/(1+f)**1.9,s=(h,w)); a=(a-a.mean())/a.std(); return np.clip(a*.22+.42,0,1).astype(np.float32)
FOG=[noise(1024,512,1.0,2.6,1),noise(1024,512,1.6,3.8,2)]
def ease(u): u=min(1,max(0,u)); return u*u*(3-2*u)
def paths(id_,o):
    k=o.get("src") or id_
    for d,q in(("img","depth"),("arhiva","depth_arh")):
        if os.path.exists(f"{R}/{d}/{k}.jpg"): return f"{R}/{d}/{k}.jpg",f"{R}/{q}/{k}.png"
    raise FileNotFoundError(k)
def hd(p): return p.replace(f"{R}/",f"{R}/hd_",1)
class Img:
    def __init__(s,id_,o):
        p,dp=paths(id_,o); q=hd(p); im=cv2.imread(q if S>1 and os.path.exists(q) else p); s.w,s.h=2048*S,1152*S; s.im=cv2.resize(im,(s.w,s.h),interpolation=cv2.INTER_LANCZOS4 if im.shape[1]<s.w else cv2.INTER_AREA)
        d=cv2.imread(dp,0) if os.path.exists(dp) else None
        if d is None: d=np.full((576,1024),128,np.uint8)
        d=cv2.GaussianBlur(cv2.resize(d,(1024,576)),(0,0),11).astype(np.float32)/255; s.dfull=cv2.resize(d,(W,H)); s.d=s.dfull-.5
        lum=cv2.cvtColor(s.im,cv2.COLOR_BGR2GRAY).mean(); s.lum=lum
        b,g,r=[cv2.GaussianBlur(cv2.resize(c,(480,270),interpolation=cv2.INTER_AREA),(0,0),5).astype(np.float32) for c in cv2.split(s.im)]
        s.warm=np.clip((r-b-25)/90,0,1)*np.clip((r-90)/90,0,1)
    def frame(s,u,m,sway=0.):
        z={"in":1.0+.085*u,"out":1.085-.085*u}.get(m,1.055); px=py=0
        if m=="left": px=-46+92*u
        if m=="right": px=46-92*u
        if m=="up": py=30-60*u; z=1.07
        if m=="down": py=-30+60*u; z=1.07
        k=s.w/W/z; dz=(.020*(u-.5) if m in("in","out") else 0)*(1 if m!="out" else -1)
        px*=S; py*=S; dx=(px*.16) if m in("left","right") else 0; dy=(py*.16) if m in("up","down") else 0
        sx=math.sin(sway*.9)*2.2*S; sy=math.sin(sway*1.27+1)*1.6*S
        mx=(NX*(1-dz*s.d*2)+px+dx*s.d*2+sx)*k+s.w/2; my=(NY*(1-dz*s.d*2)+py+dy*s.d*2+sy)*k+s.h/2
        return cv2.remap(s.im,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def screen(f,l): return 255-cv2.multiply(255-f,255-l,scale=1/255)
def fog(f,t,depth,lum,amt=1.):
    h,w=270,480; a=np.zeros((h,w),np.float32)
    for n,(sp,sc) in zip(FOG,((26,1.),(-15,.8))):
        x=int(t*sp*2)%1024; tile=np.roll(n,-x,1)[60:60+h,:w]; a+=tile*sc
    a=np.clip((a-.62)*1.05,0,1)
    if depth is not None: a*=np.clip(1.15-cv2.resize(depth,(w,h))*1.25,.08,1)
    y=np.linspace(0,1,h,dtype=np.float32)[:,None]; a*=.45+.55*np.exp(-((y-.62)/.33)**2)
    a=cv2.resize(cv2.GaussianBlur(a,(0,0),3),(W,H)); c=min(150,46+lum*.75); A=np.clip(a*.42*amt*255,0,255).astype(np.uint8)
    col=np.empty_like(f); col[:]=(int(c*1.06),int(c*.97),int(c*.88)); A3=cv2.merge([A]*3)
    return cv2.add(cv2.multiply(f,255-A3,scale=1/255),cv2.multiply(col,A3,scale=1/255))
def parts(kind,t,sd,f):
    r=np.random.default_rng(sd); lay=np.zeros((H//2,W//2),np.uint8); W1,H1=W0,H0
    if kind=="dust":
        for _ in range(70):
            x,y,v,p,s=r.random(5); X=(x*W1+t*(v-.35)*26+math.sin(t*.7+p*9)*14)%W1; Y=(y*H1-t*(6+10*p)+math.sin(t*.5+x*7)*10)%H1; b=int((26+70*s)*(.55+.45*math.sin(t*1.3+p*20)))
            cv2.circle(lay,(int(X*4*S),int(Y*4*S)),int((.7+1.9*s*s)*8*S),b,-1,cv2.LINE_AA,3)
        lay=cv2.GaussianBlur(lay,(0,0),1.0*S); c=(.72,.88,1.)
    elif kind=="snow":
        for _ in range(230):
            x,y,v,p,s=r.random(5); dp=.35+.9*s*s; X=(x*W1+t*34*dp+math.sin(t*1.1+p*9)*22*dp)%W1; Y=(y*H1+t*(95+70*v)*dp)%H1
            cv2.circle(lay,(int(X*4*S),int(Y*4*S)),int(max(.6,1.7*dp)*8*S),int(80+95*dp),-1,cv2.LINE_AA,3)
        lay=cv2.GaussianBlur(lay,(0,0),.8*S); c=(1.,.97,.92)
    else:
        for _ in range(170):
            x,y,v,p,s=r.random(5); L=26+38*s; X=(x*W1*1.1-t*90*(1+s))%(W1*1.1); Y=(y*H1+t*(1500+900*s))%(H1+80)-40
            cv2.line(lay,(int(X*S/2),int(Y*S/2)),(int((X-L*.07)*S/2),int((Y+L)*S/2)),int(34+40*s),S,cv2.LINE_AA)
        c=(1.,.95,.9)
    lay=cv2.resize(lay,(W,H)); return cv2.add(f,cv2.merge([cv2.multiply(lay,k) for k in c]))
def flick(t,sd):
    v=.5+.5*math.sin(t*2.1+sd); v=.88+.12*v
    n=math.sin(t*13.7+sd)*math.sin(t*7.3+sd*2)*math.sin(t*3.1); return v-(.42 if n>.55 else .12*max(0,n))
def warmgain(f,warm,g):
    if g>=1: return f
    A=cv2.resize(np.clip(warm*(1-g)*255,0,255).astype(np.uint8),(W,H)); return cv2.multiply(f,255-cv2.merge([A]*3),scale=1/255)
_bl=None
def blue(f,t):
    global _bl
    if _bl is None:
        _bl=[]
        for cx in(.12,.88): d=np.hypot((xx/4-cx*W/4)/(W/4*.55),(yy/4-.35*H/4)/(H/4*.9))[:H//4,:W//4] if 0 else np.hypot((xx[:H//4,:W//4]-cx*W/4)/(W/4*.55),(yy[:H//4,:W//4]-.35*H/4)/(H/4*.9)); _bl.append(np.clip(1-d,0,1)**1.6)
    a=max(0,math.sin(t*math.pi*2*1.55))**5; b=max(0,math.sin(t*math.pi*2*1.55+math.pi))**5
    m=cv2.resize(np.clip((_bl[0]*a+_bl[1]*b)*92,0,255).astype(np.uint8),(W,H)); return screen(f,cv2.merge([m,cv2.multiply(m,.42),cv2.multiply(m,.12)]))
def finish(f,n):
    f=cv2.multiply(f,VIG,scale=1/255); g=GR[n%6]; r=(n*37)%80; q=(n*53)%80; g=g[r:r+H,q:q+W]; g3=cv2.merge([g]*3); return cv2.addWeighted(f,1,g3,1,-128)
class Clip:
    """clip LTX (24 fps, 1472x832) sau tren 3D (30 fps, 1080p); se citește la timpul lui"""
    def __init__(s,id_,o,train=False):
        p=f"{R}/train/{id_}.mp4" if train else f"{R}/clips_hd/{id_}.mp4"; p=p if os.path.exists(p) else f"{R}/clips/{id_}.mp4"
        if not os.path.exists(p): raise FileNotFoundError(p)
        c=cv2.VideoCapture(p); s.c=c; s.n=int(c.get(7)); s.fps=c.get(5); s.i=-1; s.f=None; s.ss=o.get("ss",0)
    def frame(s,k):
        k=min(s.n-1,round((k/30+s.ss)*s.fps))
        if k<s.i: s.c.set(cv2.CAP_PROP_POS_FRAMES,k); s.i=k-1
        while s.i<k:
            ok,f=s.c.read(); s.i+=1
            if ok: s.f=f
        f=s.f
        if f.shape[1]!=W: h=round(W/f.shape[1]*f.shape[0]); f=cv2.resize(f,(W,h),interpolation=cv2.INTER_LANCZOS4); a=max(0,(h-H)//2); f=f[a:a+H]
        if f.shape[0]!=H: f=cv2.resize(f,(W,H))
        return f.copy()

class Port(Img):
    """portret vertical: așezat în stânga, pe fundalul lui estompat"""
    def __init__(s,id_,o):
        p,_=paths(id_,o); im=cv2.imread(p); w,h=2048*S,1152*S; k=max(w/im.shape[1],h/im.shape[0]); b=cv2.resize(im,None,fx=k,fy=k); y=(b.shape[0]-h)//3; x=(b.shape[1]-w)//2; b=cv2.convertScaleAbs(cv2.GaussianBlur(b[y:y+h,x:x+w],(0,0),34*S),alpha=.36); hh=int(900*S); q=cv2.resize(im,(int(im.shape[1]*hh/im.shape[0]),hh),interpolation=cv2.INTER_AREA); x0,y0=250*S,126*S; q=q[:,:int(740*S)]; b[y0:y0+hh,x0:x0+q.shape[1]]=q; s.im=b; s.w,s.h=w,h; s.dfull=np.full((H,W),.5,np.float32); s.d=s.dfull-.5; s.lum=b.mean(); s.warm=np.zeros((270,480),np.float32)
