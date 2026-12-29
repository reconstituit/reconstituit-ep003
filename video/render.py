"""python video/render.py <part> <of> <out.mp4>  |  python video/render.py stills <dir> [id…]"""
import sys,os,json,math,subprocess,numpy as np,cv2,cairo; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import fx,gfx,tl
S=fx.S; W,H,FPS=1920*S,1080*S,30; L,SH,TOT=tl.build(); V=tl.V; R=fx.R
def Tf(s):
    def T(line,word,after=-1.):
        for w,a,b in V[line]["w"]:
            if w.strip('.,?!')==word.strip('.,?!') and a>after: return L[line][0]+a-s["t0"]/FPS
        raise KeyError((line,word))
    return T
def norm(w): return w
surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); C=cairo.Context(surf); C.scale(S,S); BUF=np.ndarray((H,W,4),np.uint8,surf.get_data())
def overlay(f,fn):
    C.save(); C.set_operator(cairo.OPERATOR_CLEAR); C.paint(); C.restore(); C.set_operator(cairo.OPERATOR_OVER); fn(C); surf.flush()
    a=BUF[...,3]; 
    if not a.any(): return f
    ys=np.flatnonzero(a.any(1)); y0,y1=ys[0],ys[-1]+1; al=cv2.merge([255-a[y0:y1]]*3); f[y0:y1]=cv2.add(cv2.multiply(f[y0:y1],al,scale=1/255),cv2.cvtColor(BUF[y0:y1],cv2.COLOR_BGRA2BGR)); return f
def plain():
    y=np.linspace(0,1,H)[:,None]; b=np.zeros((H,W,3),np.float32); b[...,0]=46-20*y; b[...,1]=36-16*y; b[...,2]=26-12*y; return b.astype(np.uint8)
def dimbg(id_,o,k=.34):
    im=fx.Img(id_,o); im.im=cv2.convertScaleAbs(cv2.GaussianBlur(im.im,(0,0),13*S),alpha=k,beta=6); return im
class Shot:
    def __init__(s,x):
        s.x=x; o=x["o"]; k=x["kind"]; s.k=k; s.o=o; s.n=x["t1"]-x["t0"]; s.T=Tf(x); id_=x["id"]; s.sd=fx.seed(id_); s.T0=x["t0"]/FPS
        if k in("i","a"): s.k="i"; s.src=fx.Port(id_,o) if o.get("port") else fx.Img(id_,o)
        elif k in "vsm": s.src=fx.Clip(id_,o,k=="s")
        else: b=gfx.BG.get(id_,""); s.bg=(fx.Img(b[1:],{}) if b[:1]=="@" else dimbg(b,{})) if b else None
        if s.k=="g" and not s.bg: s.pl=plain()
        s.f0=None
    def frame(s,i):
        t=i/FPS; d=s.n/FPS; u=i/max(1,s.n-1); o=s.o; g=s.T0+t
        if s.k=="i":
            f=s.src.frame(u,o.get("m","in"),g); dep=s.src.dfull; lum=s.src.lum
            if o.get("flick"): f=fx.warmgain(f,s.src.warm,fx.flick(g,s.sd))
        elif s.k=="m": return overlay(s.src.frame(i),lambda c: getattr(gfx,o.get("g",s.x["id"]))(c,t,d,s.T))
        elif s.k in "vs": f=s.src.frame(i); dep=None; lum=60
        else:
            f=s.bg.frame(u,"right" if s.sd%2 else "in",g) if s.bg else s.pl.copy()
            if s.x["id"]=="satelit":   # imagini reale: luminile Cubei înainte și după căderea rețelei
                if not hasattr(s,"b2"): s.b1,s.b2=[cv2.resize(cv2.imread(f"{R}/arhiva/lumini_{q}.jpg")[:int(1080*.90)] if 0 else cv2.imread(f"{R}/arhiva/lumini_{q}.jpg"),(W,H)) for q in(0,123)]; [b.__setitem__((slice(int(.88*H),int(.99*H)),slice(int(.30*W),int(.70*W))),b[int(.77*H):int(.77*H)+int(.99*H)-int(.88*H),int(.30*W):int(.70*W)].copy()) for b in(s.b1,s.b2)]
                f=cv2.convertScaleAbs(cv2.addWeighted(s.b1,1-fx.ease((t-.7)/.7),s.b2,fx.ease((t-.7)/.7),0),alpha=1.25); return overlay(f,lambda c: gfx.satelit(c,t,d,s.T))
            f=fx.fog(f,g,None,20,.5); f=fx.parts("dust",g,s.sd,f)
            f=overlay(f,lambda c: getattr(gfx,s.x["id"])(c,t,d,s.T))
            return f
        if o.get("fog"): f=fx.fog(f,g,dep,lum)
        for p in("dust","snow","rain"):
            if o.get(p): f=fx.parts(p,g,s.sd,f)
        if o.get("blue") and s.k=="i": f=fx.blue(f,g)
        if o.get("flash"):
            q=(g*1.0+.3)%1.7; v=max(0,1-q/.13) if q<.13 else 0
            if v: f=cv2.convertScaleAbs(f,alpha=1+1.1*v,beta=26*v)
        return overlay(f,lambda c: gfx.over(c,s.x,t,d,s.T))
CUT={k:min((x["t0"] for x in SH if x["line"]==k)) for k in("T","b1","c1","d1","e1","f1","g1","h1","Z")}  # negrul cade exact pe tăietură
def fade(n):
    """intrări și ieșiri din negru la capetele părților"""
    k=1.; t=n/FPS
    if t<1.4: k=min(k,fx.ease(t/1.4))
    for q in CUT.values():
        dt=(n-q)/FPS
        if -.35<dt<.35: k=min(k,abs(dt)/.35)
    if TOT/FPS-t<.8: k=min(k,(TOT/FPS-t)/.8)
    return k
def out(f,n):
    f=fx.finish(f,n); k=fade(n); return cv2.convertScaleAbs(f,alpha=k) if k<1 else f
if sys.argv[1]=="stills":
    D=sys.argv[2]; os.makedirs(D,exist_ok=True); only=sys.argv[3:]
    for x in SH:
        if only and x["id"] not in only and x["line"] not in only: continue
        try:
            s=Shot(x); 
            for j,q in enumerate((.08,.55,.96)): i=int(q*(s.n-1)); cv2.imwrite(f"{D}/{SH.index(x):03d}_{x['id']}_{j}.jpg",out(s.frame(i),x["t0"]+i),[1,90])
        except Exception as e: print("ERR",x["line"],x["id"],type(e).__name__,e,flush=True)
else:
    p,n=int(sys.argv[1]),int(sys.argv[2]); a,b=(int(os.environ["FA"]),int(os.environ["FB"])) if "FA" in os.environ else (TOT*p//n,TOT*(p+1)//n)
    w=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-preset","medium","-crf","20","-maxrate","14M" if S==1 else "26M","-bufsize","28M" if S==1 else "52M","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-g","60",sys.argv[3]],stdin=subprocess.PIPE)
    cur=None
    for k in range(a,b):
        x=next(x for x in SH if x["t0"]<=k<x["t1"]) if cur is None or k>=cur.x["t1"] else cur.x
        if cur is None or x is not cur.x: cur=Shot(x); print(x["line"],x["id"],flush=True)
        w.stdin.write(out(cur.frame(k-x["t0"]),k).tobytes())
    w.stdin.close(); sys.exit(w.wait())
