"""python thumbnails/make.py: miniaturi Cuba (portretul oficial al lui Trump, domeniu public, neretușat; fundaluri din video; alb + roșu, 2–3 cuvinte)"""
import cairo,cv2,json,numpy as np
W,H=1280,720; I=(1,1,1); RD=(1,.13,.10); F="Anton"
def fit(p,x=.5,y=.5,s=1.,g=.75,sat=1.2):
    im=cv2.imread("thumbnails/src/"+p); h,w=im.shape[:2]; cw=min(int(w*s),int(h*16/9)); ch=int(cw*9/16); X=int((w-cw)*x); Y=int((h-ch)*y); im=cv2.resize(im[Y:Y+ch,X:X+cw],(W,H),interpolation=cv2.INTER_LANCZOS4)
    im=cv2.LUT(im,np.array([255*(i/255)**g for i in range(256)]).round().astype(np.uint8)); hs=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); hs[...,1]=cv2.multiply(hs[...,1],sat); im=cv2.cvtColor(hs,cv2.COLOR_HSV2BGR); b=cv2.GaussianBlur(im,(0,0),1.6); return cv2.addWeighted(im,1.35,b,-.35,0).astype(np.float32)
def face(im,x,hh,y=0,soft=210,left=True):
    t=cv2.imread("thumbnails/src/trump.jpg").astype(np.float32); k=hh/t.shape[0]; t=cv2.resize(t,None,fx=k,fy=k,interpolation=cv2.INTER_LANCZOS4)[y:y+H]; h,w=t.shape[:2]; t=255*(t.clip(0,255)/255)**.86
    m=np.ones((h,w),np.float32); r=np.linspace(0,1,soft); r=r*r*(3-2*r); m[:,:soft]*=r; 
    if x+w<W: m[:,-soft:]*=r[::-1]
    x0=max(0,x); a=x0-x; b=min(W,x+w)-x; im[:h,x0:x+b]=im[:h,x0:x+b]*(1-m[:,a:b,None])+t[:,a:b]*m[:,a:b,None]; return im
def dark(im,x0,y0,rx,ry,a): yy,xx=np.mgrid[0:H,0:W].astype(np.float32); d=np.hypot((xx-x0)/rx,(yy-y0)/ry); return im*(1-a*np.clip(1.25-d,0,1)**.8)[...,None]
def go(n,im,T,extra=None):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); a=np.ndarray((H,W,4),np.uint8,s.get_data())
    if extra: extra(c); s.flush(); al=a[...,3:4]/255.; im=im*(1-al)+a[...,:3]; c.set_operator(cairo.OPERATOR_CLEAR); c.paint(); c.set_operator(cairo.OPERATOR_OVER)
    def draw(sh):
        for t,x,y,z,col in T:
            c.select_font_face(F,0,0); c.set_font_size(z); c.new_path(); c.move_to(x,y); c.text_path(t); c.set_line_join(1); c.set_source_rgba(0,0,0,1); c.set_line_width(z*(.13 if sh else .055)); c.stroke_preserve(); c.set_source_rgba(*((0,0,0) if sh else col),1); c.fill()
    draw(True); s.flush(); k=cv2.GaussianBlur(a[...,3],(0,0),13).astype(np.float32)/255; im=im*(1-.8*k)[...,None]
    c.set_operator(cairo.OPERATOR_CLEAR); c.paint(); c.set_operator(cairo.OPERATOR_OVER); draw(False); s.flush(); al=a[...,3:4]/255.; cv2.imwrite(f"thumbnails/ep003_{n}.jpg",(im*(1-al)+a[...,:3]).clip(0,255).astype(np.uint8),[1,94])
def cuba(cx,cy,sc,col=RD):
    def f(c):
        R=json.load(open("video/harta.json"))["apr"]["CUB"]; q=.925
        for r in R:
            c.new_path(); [c.line_to(cx+(p[0]+79.5)*q*sc,cy-(p[1]-21.9)*sc) for p in r]; c.close_path(); c.set_source_rgba(*col,.92); c.fill_preserve(); c.set_source_rgba(1,1,1,.95); c.set_line_width(3.5); c.stroke()
    return f
bg=np.zeros((H,W,3),np.float32); bg[:]=(30,20,14)
go("1_dece",face(bg.copy(),640,940,40),[("DE CE",48,250,220,I),("CUBA?",48,500,250,RD)],cuba(330,606,48,(.55,.06,.05)))
go("2_harta",dark(face(fit("b_dark.jpg",.3,.5,1,.55),660,930,40),300,330,640,420,.35),[("DE CE",44,290,215,I),("ACUM?",44,540,235,RD)])
