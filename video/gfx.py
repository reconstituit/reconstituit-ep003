"""Grafica din cod (cairo) peste fundaluri reale estompate. Fiecare funcție: fn(c, t, d, T) cu t=secunde în plan, T(line,cuv)=momentul cuvântului față de plan."""
import cairo,math,json,os,random
W,H=1920,1080
INK=(.925,.905,.87); ORG=(1.,.545,.16); GREY=(.60,.63,.66); RED=(.90,.25,.20); BLU=(.45,.70,.92); GRN=(.45,.80,.55)
B="Barlow Condensed"; SB="Barlow Condensed SemiBold"; MD="Barlow Condensed Medium"; MONO="Noto Sans Mono"
def cl(x,a=0.,b=1.): return max(a,min(b,x))
def eo(x): x=cl(x); return 1-(1-x)**3
def pr(t,a,d): return cl((t-a)/d)
def font(c,f,s): c.select_font_face(f,0,1 if f==B else 0); c.set_font_size(s)
def tw(c,s,f,z,tr=0): font(c,f,z); return c.text_extents(s).x_advance+tr*max(0,len(s)-1)
def text(c,s,x,y,z,col=INK,a=1.,f=B,al="l",tr=0,sh=True):
    if a<=0: return 0
    w=tw(c,s,f,z,tr); x=x-w/2 if al=="c" else x-w if al=="r" else x
    for dx,dy,cc,aa in (((2,3,(0,0,0),.55*a),) if sh else ())+((0,0,col,a),):
        c.set_source_rgba(*cc,aa)
        if tr:
            X=x
            for ch in s: c.move_to(X+dx,y+dy); c.show_text(ch); X+=c.text_extents(ch).x_advance+tr
        else: c.move_to(x+dx,y+dy); c.show_text(s)
    return w
def line(c,x0,y0,x1,y1,col=INK,a=1.,w=2,p=1.):
    if p<=0 or a<=0: return
    c.set_source_rgba(*col,a); c.set_line_width(w); c.move_to(x0,y0); c.line_to(x0+(x1-x0)*p,y0+(y1-y0)*p); c.stroke()
def rect(c,x,y,w,h,col,a=1.,lw=0):
    c.rectangle(x,y,w,h); c.set_source_rgba(*col,a)
    if lw: c.set_line_width(lw); c.stroke()
    else: c.fill()
def circ(c,x,y,r,col,a=1.,lw=0,p=1.):
    c.new_path(); c.arc(x,y,r,-math.pi/2,-math.pi/2+2*math.pi*p); c.set_source_rgba(*col,a)
    if lw: c.set_line_width(lw); c.stroke()
    else: c.fill()
def fmt(n): return f"{int(n):,}".replace(",",".")
def shade(c,a=.72,side="l"):
    g=cairo.LinearGradient(0,0,W,0) if side=="l" else cairo.LinearGradient(0,H*.45,0,H)
    if side=="l": g.add_color_stop_rgba(0,0,0,0,a); g.add_color_stop_rgba(.62,0,0,0,0)
    else: g.add_color_stop_rgba(0,0,0,0,0); g.add_color_stop_rgba(1,0,0,0,a)
    c.set_source(g); c.paint()
def pin(c,x,y,t,col=ORG,r=9):
    q=(t*.7)%1; circ(c,x,y,r+34*q,col,.55*(1-q)*cl(t*3),2); circ(c,x,y,r*eo(t*3),col,1)
def kicker(c,s,x,y,t,a0=0.,col=ORG,al="l"): text(c,s,x,y,30,col,eo(pr(t,a0,.4)),MONO,al,2)
def sil(c,x,y,s,col=(.10,.12,.14),a=1.,rim=INK,ra=.5):
    c.save(); c.translate(x,y); c.scale(s,s); c.new_path(); c.move_to(-105,200); c.curve_to(-105,90,-72,66,-30,52); c.curve_to(-22,46,-22,36,-28,22); c.curve_to(-52,-10,-48,-84,0,-86); c.curve_to(48,-84,52,-10,28,22); c.curve_to(22,36,22,46,30,52); c.curve_to(72,66,105,90,105,200); c.close_path()
    c.set_source_rgba(*col,a); c.fill_preserve(); c.set_source_rgba(*rim,ra*a); c.set_line_width(2.5); c.stroke(); c.restore()


def at(T,l,w,df,after=-1.):
    try: return T(l,w,after)
    except KeyError: print("cuvânt lipsă",l,w); return df
_G=None
def geo(k):
    global _G
    if _G is None: _G=json.load(open(os.path.dirname(os.path.abspath(__file__))+"/harta.json"))
    return _G[k]
def cam(c0,s,ox=.5,oy=.5): q=math.cos(math.radians(c0[1])); return lambda lon,lat:(W*ox+(lon-c0[0])*q*s,H*oy-(lat-c0[1])*s)
def harta(c,P,k="apr",hl={},a=1.,lw=1.8):
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    for n,R in geo(k).items():
        h=hl.get(n)
        for q in R:
            c.new_path(); [c.line_to(*P(*p)) for p in q]; c.close_path(); c.set_source_rgba(*(h or (.21,.27,.32)),(.55 if h else .62)*a); c.fill_preserve(); c.set_source_rgba(*(h or (.74,.79,.84)),(.95 if h else .38)*a); c.set_line_width(lw*(1.4 if h else 1)); c.stroke()
def lbl(c,P,lon,lat,s,t,sub=None,al="l",col=INK,z=54,r=9,dx=26,dy=0,pinc=None):
    x,y=P(lon,lat); p=eo(t*3)
    if p<=0: return x,y
    if r: pin(c,x,y,t,pinc or col,r)
    X=x+dx if al=="l" else x-dx if al=="r" else x; text(c,s,X,y+z*.34+dy,z,col,p,B,al,2)
    if sub: text(c,sub,X,y+z*.34+dy+42,38,INK if col!=INK else GREY,p,MD,al)
    return x,y
def arc(c,p0,p1,u,h,col=ORG,w=6,a=1.,dash=None):
    n=80; pts=[]
    for i in range(int(n*u)+1): v=i/n; pts.append((p0[0]+(p1[0]-p0[0])*v,p0[1]+(p1[1]-p0[1])*v-h*math.sin(math.pi*v)))
    if len(pts)<2: return pts[-1] if pts else p0
    c.set_dash(dash or [])
    for ww,aa in((w*3.4,.15),(w,1)): c.new_path(); [c.line_to(*q) for q in pts]; c.set_source_rgba(*col,aa*a); c.set_line_width(ww); c.stroke()
    c.set_dash([]); return pts[-1]
HAV=(-82.35,23.14); KW=(-81.80,24.56); MIA=(-80.2,25.77); GT=(-75.15,19.95); TPA=(-82.5,27.85); JAX=(-81.88,30.2); CAR=(-66.9,10.5)
def jet(c,x,y,s,ang,col=INK,a=1.):
    c.save(); c.translate(x,y); c.rotate(ang); c.scale(s,s); c.new_path(); P=[(38,0),(22,-5),(6,-7),(-14,-28),(-22,-28),(-15,-8),(-26,-7),(-35,-17),(-40,-17),(-36,0)]; c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; [c.line_to(x_,-y_) for x_,y_ in P[::-1]]; c.close_path(); c.set_source_rgba(*col,a); c.fill(); c.restore()
def cist(c,x,y,s,col=INK,a=1.):
    c.save(); c.translate(x,y); c.scale(s,s); c.set_source_rgba(*col,a); c.new_path(); P=[(46,0),(38,-6),(12,-7),(-12,-44),(-22,-44),(-8,-7),(-34,-6),(-44,-20),(-51,-20),(-46,0)]; c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; [c.line_to(x_,-y_) for x_,y_ in P[::-1]]; c.close_path(); c.fill(); c.restore()
def drona(c,x,y,s,col=INK,a=1.):
    c.save(); c.translate(x,y); c.scale(s,s); c.set_source_rgba(*col,a); c.new_path(); P=[(0,-22),(6,-14),(8,-2),(34,14),(34,20),(6,15),(4,20),(-4,20),(-6,15),(-34,20),(-34,14),(-8,-2),(-6,-14)]; c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.close_path(); c.fill(); c.restore()
def bomb(c,x,y,s,ang=0,w=1.,col=INK,a=1.):
    """GBU-39 schematic: corp subțire, aripi care se deschid (w 0..1), aripioare"""
    c.save(); c.translate(x,y); c.rotate(ang); c.scale(s,s); c.set_line_width(2)
    for sg in(-1,1): c.new_path(); q=w*78; c.move_to(14,sg*5); c.line_to(-4,sg*(5+q)); c.line_to(-12,sg*(5+q)); c.line_to(-4,sg*5); c.close_path(); c.set_source_rgba(*col,.55*a); c.fill()
    c.new_path(); c.move_to(100,0); c.curve_to(92,-9,80,-10,70,-10); c.line_to(-78,-10); c.line_to(-90,-6); c.line_to(-90,6); c.line_to(-78,10); c.line_to(70,10); c.curve_to(80,10,92,9,100,0); c.close_path(); c.set_source_rgba(*col,a); c.fill()
    for sg in(-1,1): c.new_path(); c.move_to(-70,sg*9); c.line_to(-88,sg*24); c.line_to(-94,sg*24); c.line_to(-88,sg*6); c.close_path(); c.fill()
    c.restore()
def ceasf(c,x,y,r,h,m,a=1.,col=INK):
    circ(c,x,y,r,(.04,.05,.07),.72*a); circ(c,x,y,r,col,a,6)
    for i in range(60):
        g=i*math.pi/30; l=.16 if i%5==0 else .06; line(c,x+math.sin(g)*r*.93,y-math.cos(g)*r*.93,x+math.sin(g)*r*(.93-l),y-math.cos(g)*r*(.93-l),col,(.95 if i%5==0 else .4)*a,5 if i%5==0 else 2)
    for g,l,w,cc in(((h%12+m/60)*math.pi/6,.52,13,col),(m*math.pi/30,.80,8,ORG)): line(c,x,y,x+math.sin(g)*r*l,y-math.cos(g)*r*l,cc,a,w)
    circ(c,x,y,13,ORG,a)
def big(c,s,x,y,z,t,a0=0.,col=ORG,al="c",sub=None,sz=64): p=eo(pr(t,a0,.3)); text(c,s,x,y,z*(1.05-.05*p),col,p,B,al); (text(c,sub,x,y+sz*1.35,sz,INK,eo(pr(t,a0+.15,.3)),SB,al,2) if sub else None)
def sub_(c,s,t,a0=.5,y=H-70): text(c,s,W/2,y,34,GREY,eo(pr(t,a0,.4)),MD,"c",1)
# ================== grafice
def ceas(c,t,d,T): a=eo(t/.35); ceasf(c,480,540,285,1,25,a); big(c,"01:25",1330,590,330,t,.15,INK,sub="28 decembrie, ora Washingtonului",sz=56)
def harta_port(c,t,d,T):
    u=eo(t/d); a=eo(t/.35); z=300+900*u*u; c0=(-82.2+(HAV[0]+82.2)*u,24.6+(23.18-24.6)*u); P=cam(c0,z); harta(c,P,"apr",{"CUB":(.95,.62,.30)},a); q=at(T,"a2","portul",2.9)
    x,y=P(*HAV); k=max(0,t-q+.15)
    for i in range(3):
        v=(k*.9-i*.33)
        if v>0: circ(c,x,y,20+230*(v%1),RED,.7*(1-v%1),5)
    pin(c,x,y,t,RED,13); text(c,"HAVANA",x+40,y+72,96,INK,a,B,tr=3); text(c,"01:57",x+40,y-52,150,RED,eo(pr(t,q-.1,.3)),B); text(c,"32 de minute mai târziu",120,150,60,ORG,eo(t/.3),SB,tr=1)
def cifre(c,t,d,T):
    for i,(n,s,w,f) in enumerate((("4","AVIOANE","4",lambda x,y,p:[jet(c,x-150+k*100,y,1.15,-math.pi/2,INK,p) for k in range(4)]),("32","DE BOMBE","32",lambda x,y,p:[bomb(c,x-168+(k%16)*22.4,y-26+(k//16)*62,.26,-math.pi/2,0,INK,p) for k in range(32)]),("4","DEPOZITE","4",lambda x,y,p:[(rect(c,x-178+k*96,y-26,72,54,INK,.85*p),c.new_path(),c.move_to(x-184+k*96,y-26),c.line_to(x-142+k*96,y-54),c.line_to(x-100+k*96,y-26),c.close_path(),c.set_source_rgba(*INK,.85*p),c.fill()) for k in range(4)]))):
        q=max(.0,at(T,"a3",w+(" " if 0 else ""),[0,1.4,3.][i],-1. if i<2 else 1.5)-.05); p=eo(pr(t,q,.3)); x=360+i*600; text(c,n,x,560,360,ORG,p,B,"c"); text(c,s,x,650,66,INK,p,SB,"c",3); f(x,780,p)
        if i: line(c,x-300,330,x-300,800,INK,.22,2,eo(t/.5))
def inapoi(c,t,d,T):
    a=eo(t/.3); u=eo(t/(d-.6)); L_=["DECEMBRIE","NOIEMBRIE","OCTOMBRIE","SEPTEMBRIE","AUGUST","IULIE","IUNIE","MAI","APRILIE","MARTIE","FEBRUARIE","IANUARIE"]; f=u*11
    for i,s in enumerate(L_):
        dy=(i-f); 
        if abs(dy)<2.6: k=max(0,1-abs(dy)/2.6); text(c,s,W/2,570+dy*170,60+130*k*k,ORG if abs(dy)<.5 else INK,a*k*k,B,"c",4)
    text(c,"2026",W/2,200,70,GREY,a,SB,"c",6)
def venezuela(c,t,d,T):
    u=eo(t/d); a=eo(t/.35); P=cam((-73.5+2*u,14.5-1.5*u),44+8*u); harta(c,P,"larg",{"VEN":RED,"CUB":(.95,.62,.30)},a); lbl(c,P,*CAR,"CARACAS",t-.2,"3 ianuarie: Maduro, capturat",col=INK,z=66,pinc=RED,al="l",dx=34); x,y=P(-79,21.8); text(c,"CUBA",x,y-34,56,INK,a,B,"c",3)
def petrol(c,t,d,T):
    a=eo(t/.35); u=eo(t/d); P=cam((-74.5,15.8),50+2*u); harta(c,P,"larg",{"VEN":(.55,.60,.66),"CUB":(.95,.62,.30)},a); p0=P(-66.6,10.8); p1=P(-79.4,22.0); q=at(T,"b3","nu",4.2); cut=eo(pr(t,max(2.6,q-1.6),.3)); e=arc(c,p0,p1,eo(pr(t,.2,1.2)),150,ORG if cut<.5 else RED,8,1-.55*cut,[22,14] if cut>.5 else None)
    for k in range(6):
        v=((t*.32+k/6)%1); 
        if cut<.5 and t>1.0: circ(c,p0[0]+(p1[0]-p0[0])*v,p0[1]+(p1[1]-p0[1])*v-150*math.sin(math.pi*v),11,INK,.95)
    mx,my=(p0[0]+p1[0])/2,(p0[1]+p1[1])/2-150; [line(c,mx-46,my-46*s,mx+46,my+46*s,RED,cut,16,cut) for s in(-1,1)]; text(c,"VENEZUELA",p0[0],p0[1]+110,60,INK,a,B,"c",3); text(c,"CUBA",p1[0]-10,p1[1]-46,64,INK,a,B,"c",3); text(c,"PETROL",mx+90,my-20,76,ORG if cut<.5 else RED,eo(pr(t,.5,.4)),B,tr=4)
def satelit(c,t,d,T): text(c,"22 MARTIE 2026",120,H-150,84,INK,eo(t/.3),B,tr=2); text(c,"Cuba văzută din satelit, după a doua cădere a rețelei",122,H-100,40,INK,eo(pr(t,.2,.3)),MD); text(c,"Imagine: CSU/CIRA și NOAA/NESDIS",W-70,84,28,INK,.9,MD,"r")
def satelit2(c,t,d,T): text(c,"NICIO BOMBĂ ÎNCĂ",W/2,H/2+40,170,INK,eo(pr(t,.2,.4)),B,"c",6); line(c,W/2-420,H/2+86,W/2+420,H/2+86,ORG,1,5,eo(pr(t,.4,.5)))
def d300(c,t,d,T):
    q=at(T,"c2","300",.4); a=eo(pr(t,max(0,q-.1),.3)); r=random.Random(2)
    for k in range(300): x=250+(k%30)*49; y=215+(k//30)*66; drona(c,x,y,.62,INK,.32*eo((cl(t/1.4)*340-k)/20))
    rect(c,W/2-420,400,840,330,(.02,.03,.04),.78*a); text(c,"300+",W/2,620,290,ORG,a,B,"c"); text(c,"DE DRONE, potrivit Axios",W/2,700,58,INK,eo(pr(t,q+.2,.3)),SB,"c",2)
def km150(c,t,d,T):
    u=eo(t/d); a=eo(t/.35); P=cam((-81.6,24.15+.05*u),215+25*u); harta(c,P,"apr",{"CUB":(.95,.62,.30),"USA":(.36,.52,.68)},a); q=at(T,"c4","150",3.2); A=P(-81.9,23.18); B_=P(-81.55,24.62); p=eo(pr(t,.8,1.0)); line(c,*A,A[0]+(B_[0]-A[0])*p,A[1]+(B_[1]-A[1])*p,ORG,1,7); [circ(c,*z,12,ORG,1) for z in(A,B_) if p>.9 or z==A]; text(c,"~150 km",A[0]+70,(A[1]+B_[1])/2+40,150,ORG,eo(pr(t,q-.1,.3)),B); text(c,"FLORIDA",P(-81.1,25.95)[0],P(-81.1,25.95)[1],74,INK,a,B,"c",4); text(c,"CUBA",P(-80.2,22.35)[0],P(-80.2,22.35)[1],74,INK,a,B,"c",4); lbl(c,P,*HAV,"Havana",t,z=44,al="r",r=8); schema(c,a)
def schema(c,a): text(c,"hartă: Natural Earth",W-70,H-56,24,GREY,.8*a,MONO,"r",sh=False)
def cuvinte(c,t,d,T):
    text(c,"CUBA",W/2-40,560,300,INK,eo(pr(t,max(0,at(T,"c7","Cuba",.7)-.1),.3)),B,"r",6); text(c,"+",W/2,530,170,GREY,eo(pr(t,.9,.3)),B,"c"); text(c,"RACHETĂ",W/2+50,560,200,ORG,eo(pr(t,at(T,"c7","rachetă",1.4)-.1,.3)),B,"l",4)
def doua(c,t,d,T):
    for i,(s,u,col) in enumerate((("WASHINGTON","„Un program de arme de atac”",(.45,.70,.92)),("HAVANA","„O înscenare, ca pretext”",ORG))):
        x=510+i*900; p=eo(pr(t,.1+i*.5,.4)); text(c,s,x,440,120,col,p,B,"c",4); text(c,u,x,530,54,INK,p,MD,"c")
        q=eo(pr(t,1.2,1.6)); c.new_path(); X=W/2; c.move_to(X,H-60); c.curve_to(X,H-220,x,H-190,x+(i*2-1)*160*1.,620); 
        c.set_dash([1400*q,2000]); c.set_source_rgba(*col,.9); c.set_line_width(9); c.stroke(); c.set_dash([])
    line(c,W/2,300,W/2,640,INK,.25,2,eo(t/.6))
def turcia(c,t,d,T):
    a=eo(t/.35); u=eo(t/d); P=cam((-25,34),16.6+.6*u); harta(c,P,"larg",{"CUB":ORG,"TUR":(.45,.70,.92)},a); p0=P(*HAV); p1=P(32.8,39.9); e=arc(c,p0,p1,eo(pr(t,.2,1.3)),190,INK,6); jet(c,e[0],e[1],1.2,.25*(1 if t>1.2 else -1),INK,1) if t<1.5 else None; text(c,"CUBA",p0[0]+10,p0[1]+90,70,ORG,a,B,"c",3); text(c,"TURCIA",W-60,p1[1]+120,90,(.45,.70,.92),eo(pr(t,1.2,.35)),B,"r",4); text(c,"exil sau soarta lui Maduro, potrivit New York Times",W/2,H-90,48,INK,eo(pr(t,.9,.4)),MD,"c",1)
def basme(c,t,d,T): q=at(T,"d4","Basme",2.4); text(c,"Carlos Fernández de Cossío" if 0 else "Ministru adjunct de externe, Havana",W/2,350,54,GREY,eo(t/.3),MD,"c",1); text(c,"„BASME”",W/2,640,330,ORG,eo(pr(t,q-.08,.25)),B,"c",6)
def putine(c,t,d,T):
    q=at(T,"d8","puține",2.6); a=eo(t/.3); k=eo(pr(t,q-.1,.7))
    for i in range(60): x=330+(i%12)*114; y=300+(i//12)*108; drona(c,x,y,1.15,ORG if i in(17,30,43) else INK,a*(1 if i in(17,30,43) else 1-.90*k))
    text(c,"PUȚINE",W/2,930,130,ORG,eo(pr(t,q-.05,.3)),B,"c",6); text(c,"oficiali americani, citați de Wall Street Journal",W/2,995,42,INK,eo(pr(t,q+.2,.3)),MD,"c")
def trei(c,t,d,T): text(c,"3",W/2,680,560,ORG,eo(t/.25),B,"c"); text(c,"ZILE",W/2,810,110,INK,eo(pr(t,.15,.3)),SB,"c",12)
def cisterne(c,t,d,T):
    u=eo(t/d); a=eo(t/.35); P=cam((-83.2,27.4),108+6*u); harta(c,P,"larg",{"USA":(.36,.52,.68)},a); q=at(T,"e1","22",2.4); r=random.Random(4); Q=[TPA,JAX]
    for k in range(22):
        g=r.uniform(-1.9,-1.1); D_=Q[k%2]; x1,y1=P(*D_); sx,sy=x1-900*math.cos(.55+r.uniform(-.35,.35)),y1-620*math.sin(.6+r.uniform(-.4,.3)); v=eo(pr(t,.2+k*.13,1.5)); x,y=sx+(x1-sx)*v,sy+(y1-sy)*v; cist(c,x,y,.66,INK,cl(v*4)*(1 if v<.99 else .0),) if 0 else None
        if 0<v<.985: c.save(); c.translate(x,y); c.rotate(math.atan2(y1-sy,x1-sx)); cist(c,0,0,.72,INK,cl(v*5)); c.restore()
    lbl(c,P,*TPA,"MacDill",t-.3,z=50,al="l"); lbl(c,P,*JAX,"Cecil",t-.5,z=50,al="l"); text(c,"22",330,640,420,ORG,eo(pr(t,q-.1,.3)),B,"c"); text(c,"DE AVIOANE-CISTERNĂ",330,730,50,INK,eo(pr(t,q+.1,.3)),SB,"c",1); text(c,"într-o singură zi (AFP)",330,785,40,GREY,eo(pr(t,q+.25,.3)),MD,"c"); schema(c,a)
def ordin(c,t,d,T): a=eo(t/.25); q=at(T,"e4","Ordinul",1.8); q=min(q,1.9); text(c,"01:25",W/2,600,430,INK,a,B,"c",4); text(c,"ORDINUL",W/2,760,130,RED,eo(pr(t,q-.05,.25)),B,"c",16)
def distanta(c,t,d,T):
    a=eo(t/.35); u=eo(t/d); P=cam((-82.2,23.75),300+16*u); harta(c,P,"apr",{"CUB":(.95,.62,.30),"USA":(.36,.52,.68)},a); x,y=P(*HAV); r=abs(P(HAV[0],HAV[1]+.2)[1]-y); c.set_dash([16,12]); circ(c,x,y,r*1.9,RED,.0,4); c.set_dash([])
    c.save(); c.set_dash([18,14]); c.new_path(); [c.line_to(*P(l,23.36+.05*math.sin((l+83)*2)+(.0 if l<-81.5 else (l+81.5)*.02))) for l in [-84.4+.1*i for i in range(50)]]; c.set_source_rgba(*RED,.9*a); c.set_line_width(4); c.stroke(); c.restore(); text(c,"spațiul aerian cubanez",P(-80.95,23.42)[0],P(-80.95,23.42)[1]-26,40,RED,a,MD)
    for k in range(4): X,Y=P(-82.9+k*.42,24.35-.10*(k%2)); X+=60*t; jet(c,X,Y,1.35,.0,INK,a); v=eo(pr(t,.5+k*.12,1.3)); bx,by=X+(x+(k-1.5)*16-X)*v,Y+(y-Y)*v; (bomb(c,bx,by,.34,math.atan2(y-Y,x-X),cl(v*4),ORG,1-.9*eo(pr(v,.9,.1))) if v>0 else None)
    pin(c,x,y,t,RED,11); text(c,"HAVANA",x-30,y+62,56,INK,a,B,"r",2); schema(c,a)
def bomba(c,t,d,T):
    q=at(T,"e6","120",1.9); w=at(T,"e6","aripile",4.); a=eo(t/.35); bomb(c,W/2-60,430+8*math.sin(t*1.6),6.2,-.05,eo(pr(t,max(1.6,min(d-1.1,w-.7)),.7)),INK,a); text(c,"~120 kg",W/2,850,210,ORG,eo(pr(t,q-.1,.3)),B,"c"); text(c,"GBU-39, bombă planoare",W/2,925,52,INK,eo(pr(t,q+.2,.3)),MD,"c",1)
def impact(c,t,d,T):
    a=eo(t/.25); P=cam((-82.30,23.20),1050+120*t/d); harta(c,P,"apr",{"CUB":(.95,.62,.30)},a,2.6); x,y=P(-82.339,23.137); q=at(T,"e7","Impactul.",1.8); q=min(q,2.1)
    if t>q-.05:
        k=t-q+.05; c.set_source_rgba(1,.95,.85,.55*max(0,1-k/.35)); c.paint()
        for i in range(4): v=k*.8-i*.25; (circ(c,x,y,20+360*v,RED,max(0,.8-v),7) if 0<v<1 else None)
        circ(c,x,y,20,RED,1)
    text(c,"01:57",150,360,300,INK,a,B); text(c,"IMPACTUL",156,480,120,RED,eo(pr(t,q-.05,.2)),B,tr=8); text(c,"portul Havanei",x+46,y+16,54,INK,a,SB); schema(c,a)
def m20(c,t,d,T):
    a=eo(t/.35); q=at(T,"e10","20",1.6); y=700; rect(c,250,y-230,420,230,(.55,.36,.30),.9*a); rect(c,250,y-230,420,230,INK,.8*a,3); c.new_path(); c.move_to(220,y-230); c.line_to(460,y-320); c.line_to(700,y-230); c.close_path(); c.set_source_rgba(.42,.28,.24,a); c.fill(); text(c,"depozit",460,y-90,56,INK,a,SB,"c")
    x=1290; rect(c,x,y-200,330,200,(.30,.44,.48),.95*a); rect(c,x,y-200,330,200,INK,.8*a,3); rect(c,x+40,y-140,70,60,(1,.82,.5),.9*a); rect(c,x+220,y-140,70,60,(1,.82,.5),.9*a); rect(c,x+135,y-110,62,110,(.16,.22,.24),a); text(c,"casa lui",x+165,y+70,50,INK,a,MD,"c"); line(c,150,y,1770,y,INK,.7*a,4)
    p=eo(pr(t,.5,.8)); line(c,670,y-420+300,670+(x-670)*p,y-120,ORG,1,5); text(c,"~20 m",(670+x)/2,y-150,130,ORG,eo(pr(t,q-.1,.3)),B,"c")
def lipsa(c,t,d,T):
    R=[("ASAMBLATE?",at(T,"f4","neasamblate,",1.8)),("EXPLOZIBILI?",at(T,"f4","explozibili,",3.2)),("MOTOARE MONTATE?",at(T,"f4","motoare",4.2))]
    text(c,"CE SPUN ANALIȘTII DESPRE FOTOGRAFII",W/2,250,52,GREY,eo(t/.3),SB,"c",3)
    for i,(s,q) in enumerate(R):
        q=min(q,d-.6); y=430+i*180; p=eo(pr(t,.15+i*.15,.3)); text(c,s,560,y,110,INK,p,B,tr=2); z=eo(pr(t,q,.25)); [line(c,420-36,y-36-36*k,420+36,y-36+36*k,RED,z,13,z) for k in(-1,1)]
def raza(c,t,d,T):
    a=eo(t/.35); u=eo(t/d); P=cam((-80.6,24.6),165+8*u); harta(c,P,"apr",{"CUB":(.95,.62,.30),"USA":(.36,.52,.68)},a); x,y=P(*HAV); k=P(HAV[0],HAV[1]+1)[1]; deg=y-k; p=eo(pr(t,.4,1.2)); gr=cairo.RadialGradient(x,y,0,x,y,deg*2.5*p+1); [gr.add_color_stop_rgba(q,*ORG,v*p) for q,v in((0,.55),(.35,.34),(.7,.10),(1,0))]; c.set_source(gr); c.new_path(); c.arc(x,y,deg*2.5*p+1,0,7); c.fill(); pin(c,x,y,t,RED,11); lbl(c,P,*MIA,"Miami",t-.4,z=50); lbl(c,P,*KW,"Key West",t-.6,z=44); text(c,"RAZĂ SCURTĂ SAU MEDIE",110,250,84,ORG,p,B,tr=2); text(c,"experți citați de New York Times",112,308,42,INK,p,MD); schema(c,a)
def aproape(c,t,d,T):
    a=eo(t/.35); u=eo(t/d); P=cam((-78.9,22.4),125+6*u); harta(c,P,"apr",{"CUB":(.95,.62,.30),"USA":(.36,.52,.68)},a); q=at(T,"f6","Vasele",2.4); lbl(c,P,*GT,"GUANTÁNAMO",t-q,"bază americană, chiar pe insulă",col=(.55,.78,1.),z=62,al="r",dy=74,dx=-60); lbl(c,P,*KW,"KEY WEST",t-q-.5,"bază navală",col=(.55,.78,1.),z=52)
    for i,(lo,la) in enumerate(((-84.6,23.9),(-79.2,24.0),(-74.3,21.6))): p=eo(pr(t,q+.3+i*.2,.3)); X,Y=P(lo,la); c.new_path(); c.move_to(X-34,Y); c.line_to(X+40,Y); c.line_to(X+26,Y+15); c.line_to(X-24,Y+15); c.close_path(); c.set_source_rgba(.55,.78,1.,p); c.fill(); rect(c,X-12,Y-16,24,16,(.55,.78,1.),p)
    schema(c,a)
def _ex(c,t,n,s,u,col=ORG):
    text(c,str(n),430,700,620,col,eo(t/.3)*.95,B,"c"); text(c,s,760,520,138 if len(s)<18 else 116,INK,eo(pr(t,.15,.35)),B,tr=2); line(c,764,562,764+640,562,col,1,6,eo(pr(t,.25,.5))); text(c,u,762,640,58,GREY,eo(pr(t,.35,.35)),MD)
def ex1(c,t,d,T): _ex(c,t,1,"PROGRAMUL DE ARME","explicația oficială a Washingtonului",(.45,.70,.92))
def ex2(c,t,d,T): _ex(c,t,2,"PRESIUNEA","petrol, exil, apoi bombe")
def ex3(c,t,d,T): _ex(c,t,3,"SCHIMBAREA REGIMULUI","ce scrie Trump chiar în ziua atacului",RED)
def ex4(c,t,d,T): _ex(c,t,4,"POLITICA DE ACASĂ","acuzația adversarilor lui, nu o dovadă",(.75,.75,.78))
def cercuri(c,t,d,T):
    for i,(x,y,col,s) in enumerate(((760,430,(.45,.70,.92),"arme"),(1160,430,ORG,"presiune"),(960,740,RED,"regim"))):
        p=eo(pr(t,.1+i*.35,.5)); c.new_path(); c.arc(x,y,285*p,0,7); c.set_source_rgba(*col,.26); c.fill_preserve(); c.set_source_rgba(*col,.95*p); c.set_line_width(5); c.stroke(); text(c,s,[610,1300,960][i],[380,380,930][i],64,INK,p,SB,"c",1)
    text(c,"toate trei?",960,560,84,INK,eo(pr(t,1.7,.4)),B,"c",2)
def end2(c,t,d,T):
    a=eo(t/.4)*(1-eo(pr(t,d-.9,.9))); text(c,"RECONSTITUIT",W/2,190,96,INK,a,B,"c",9); line(c,W/2-240,220,W/2+240,220,ORG,a,4)
    rect(c,250,360,800,450,(0,0,0),.45*a); rect(c,250,360,800,450,INK,.55*a,3); text(c,"URMĂTORUL DOSAR",650,860,46,INK,a,SB,"c",3)
    circ(c,1430,585,172,(0,0,0),.45*a); circ(c,1430,585,172,ORG,a,5); text(c,"ABONEAZĂ-TE",1430,860,46,ORG,a,SB,"c",3)
# ---- etichete peste scenele 3D (pozițiile vin din Blender: m3d/<plan>.json)
_J={}
def loc3(p,t):
    if p not in _J: _J[p]=json.load(open(os.environ.get("ASSETS","r")+f"/m3d/{p}.json"))
    J=_J[p]; x=max(1,min(len(J),1+t*30)); i=int(x); f=x-i; A=J[str(i)]; Z=J[str(min(len(J),i+1))]
    return lambda k:((A[k][0]*(1-f)+Z[k][0]*f)*W,(1-(A[k][1]*(1-f)+Z[k][1]*f))*H)
def sursa3(c,a): text(c,"relief: ETOPO1, SRTM · lumini: NASA Black Marble, 2016",W-64,H-40,24,GREY,.85*a,MONO,"r")
def et(c,x,y,s,t,z=60,col=INK,dx=0,dy=-90,tr=3,al="c",sub=None):
    """etichetă cu fir vertical până la punctul de pe hartă"""
    p=eo(t*2.6)
    if p<=0: return
    line(c,x,y,x+dx,y+dy,col,.75*p,3,p); circ(c,x,y,8,col,p); text(c,s,x+dx,y+dy-18,z,col,p,B,al,tr); (text(c,sub,x+dx,y+dy-22-z,z*.52,ORG,p,SB,al,1) if sub else None)
def m_port(c,t,d,T):
    L=loc3("m_port",t); q=at(T,"a2","portul",2.9); a=eo(t/.35); x,y=L("fla"); k=1-eo(pr(t,1.5,.5)); text(c,"FLORIDA",x,y,74,INK,a*k,B,"c",6); x,y=L("hav"); et(c,x,y,"HAVANA",t-1.7,92,dy=-150); text(c,"32 de minute mai târziu",96,150,60,ORG,a,SB,tr=1); text(c,"01:57",W-96,190,170,RED,eo(pr(t,q-.1,.3)),B,"r"); sursa3(c,a)
def m_150(c,t,d,T):
    L=loc3("m_150",t); a=eo(t/.35); q=at(T,"c4","150",3.2); x,y=L("mid150"); text(c,"~150 km",x,y-46,150,ORG,eo(pr(t,q-.15,.3)),B,"c",2); x,y=L("a150"); et(c,x,y,"CUBA",t-.3,82,dx=-30,dy=-190); x,y=L("b150"); et(c,x,y,"FLORIDA",t-1.6,82,dx=30,dy=-170,sub="Key West"); sursa3(c,a)
def m_zbor(c,t,d,T):
    L=loc3("m_zbor",t); a=eo(t/.35); x,y=L("hav"); et(c,x,y,"HAVANA",t-.25,64,dy=-150); x,y=L("air"); x=min(x,W-330); text(c,"SPAȚIUL AERIAN CUBANEZ",120,660,46,(1.,.45,.38),eo(pr(t,.35,.4)),SB,tr=2); sursa3(c,a)
def m_impact(c,t,d,T):
    a=eo(t/.25); q=min(at(T,"e7","Impactul.",1.8),2.1); L=loc3("m_impact",t)
    if t>q-.05: c.set_source_rgba(1,.93,.82,.42*max(0,1-(t-q+.05)/.35)); c.paint()
    text(c,"01:57",110,250,260,INK,a,B); text(c,"IMPACTUL",116,366,116,RED,eo(pr(t,q-.05,.2)),B,tr=8); x,y=L("hav"); et(c,x,y,"portul Havanei",t-.3,56,dx=230,dy=-250,tr=1); sursa3(c,a)
def m_golful(c,t,d,T):
    L=loc3("m_golful",t); a=eo(t/.35); x,y=L("pig"); et(c,x,y,"GOLFUL PORCILOR",t-max(.3,at(T,"c4b","Golful",3.2)-.4),92,dy=-230,sub="aprilie 1961"); x,y=L("hav"); et(c,x,y,"Havana",t-.5,50,dy=-90,tr=1); sursa3(c,a)
def m_final(c,t,d,T): sursa3(c,eo(t/.35))
def m_bomba(c,t,d,T):
    q=at(T,"e6","120",1.9); text(c,"~120 kg",110,900,200,ORG,eo(pr(t,q-.1,.3)),B); text(c,"GBU-39, bombă planoare · model schematic",116,970,48,INK,eo(pr(t,q+.2,.3)),MD,tr=1)
def iminent(c,t,d,T):
    text(c,"Cuba nu pregătea",W/2,440,130,INK,eo(pr(t,.05,.35)),B,"c",2); text(c,"UN ATAC IMINENT",W/2,620,210,ORG,eo(pr(t,.45,.35)),B,"c",4); text(c,"oficiali americani, în fața liderilor din Congres, potrivit ABC News, 28 dec. 2026",W/2,740,42,GREY,eo(pr(t,.8,.4)),MD,"c",1)
def calendar(c,t,d,T):
    a=eo(t/.3)
    for m,(nm,x0,zile,start) in enumerate((("DECEMBRIE 2026",210,31,1),("IANUARIE 2027",1050,31,4))):
        text(c,nm,x0,215,70,INK,a,B,tr=3); [text(c,z,x0+40+i*98,285,34,GREY,a,SB,"c") for i,z in enumerate("LMMJVSD")]
        for z in range(1,zile+1):
            k=start+z-1; x=x0+40+(k%7)*98; y=370+(k//7)*104; al=eo(cl((t-.15-.012*(z+m*31))*4)); r=(m==0 and z==28); g=(m==1 and z==3); q=t-(1.2 if r else 1.9)
            if r or g: circ(c,x,y-15,45,RED if r else ORG,eo(q*3) if q>0 else 0)
            text(c,str(z),x,y,50,INK,al*(1 if r or g else .62),B if r or g else MD,"c",sh=False)
def camere(c,t,d,T):
    """120 th Congress: Senat 56–44; Camera, majoritate democrată"""
    a=eo(t/.3); text(c,"DIN 3 IANUARIE",W/2,210,64,ORG,a,SB,"c",3)
    for i,(nm,n,tot,lab) in enumerate((("SENAT",56,100,"56 din 100"),("CAMERA REPREZENTANȚILOR",260,435,"260 din 435"))):
        cx=520+i*880; cy=720; R0=[330-26*j for j in range(5)] if i==0 else [360-21*j for j in range(9)]; tt=sum(R0); P=[]
        for r in R0:
            m=round(tot*r/tt); P+=[(math.pi*(k+.5)/m,r) for k in range(m)]
        P=sorted(P)[:tot]; pz=eo(pr(t,.2,1.1))
        for k,(g,r) in enumerate(P): circ(c,cx-r*math.cos(g),cy-r*math.sin(g),9 if i==0 else 6.5,BLU if k<n else (.80,.36,.32),a if k<len(P)*pz else .12*a)
        text(c,nm,cx,820,56,INK,a,B,"c",2); text(c,lab+" democrați",cx,884,46,BLU,eo(pr(t,.9,.3)),SB,"c",1)
def coincid(c,t,d,T): q=at(T,"h7","coincidență.",2.6); text(c,"DOVADĂ?",W/2,470,190,INK,eo(pr(t,.15,.3))*(1-.65*eo(pr(t,1.2,.3))),B,"c",5); line(c,W/2-360,410,W/2+360,410,RED,1,12,eo(pr(t,1.1,.3))); text(c,"COINCIDENȚĂ?",W/2,730,230,ORG,eo(pr(t,q-.1,.3)),B,"c",5)
def ruine(c,t,d,T):
    q=at(T,"h9","ce",3.9); a=eo(t/.3); text(c,"4 DEPOZITE",W/2,215,130,INK,a,B,"c",5)
    for i in range(4):
        x=250+i*370; p=eo(pr(t,.15+.12*i,.35)); g=eo(pr(t,1.2+.15*i,.4)); c.set_dash([18,14] if g>.5 else []); rect(c,x,380,310,330,RED if g>.5 else INK,.95*p,5); c.set_dash([]); [line(c,x+m,380,x+m,710,INK,.25*p*(1-g),2) for m in(77,155,232)]
        text(c,"?",x+155,625,230,ORG,eo(pr(t,q-.1+.1*i,.3)),B,"c")
    text(c,"nicio verificare independentă",W/2,860,64,GREY,eo(pr(t,2.6,.4)),MD,"c",2)
BG=dict(ceas="a_order",harta_port="",cifre="e_fighters",inapoi="c_strait",venezuela="",petrol="",satelit="@lumini",satelit2="b_dark",d300="c_file",km150="",cuvinte="c_strait",doua="d_hearing",turcia="",basme="a_phone",putine="f_boats",trei="d_xmas",cisterne="",ordin="a_order",distanta="",bomba="f35_a",impact="",m20="e_crack",lipsa="f_lens",raza="",aproape="",iminent="x_senate",calendar="y_clock",camere="",coincid="x_secret",ruine="",ex1="g_ware",ex2="b_valve",ex3="amb_n",ex4="d_podium",cercuri="g_files",end2="c_strait")
# ---- graficele pentru replicile în plus și cap. 8
def golful(c,t,d,T):
    u=eo(t/d); a=eo(t/.35); P=cam((-81.6,22.9-.35*u),205+40*u); harta(c,P,"apr",{"CUB":(.95,.62,.30),"USA":(.36,.52,.68)},a); x,y=P(-81.19,22.07); k=eo(pr(t,.6,.4))
    for i in range(2): v=(t*.6-i*.5); circ(c,x,y,16+120*(v%1),RED,.6*(1-v%1)*k,4) if v>0 else None
    pin(c,x,y,t-.4,RED,12); line(c,x,y+18,x,y+150,INK,.7*k,3); text(c,"GOLFUL PORCILOR",x-40,y+250,110,INK,k,B,"c",2); text(c,"aprilie 1961",x-40,y+318,58,ORG,eo(pr(t,.9,.3)),SB,"c",1); lbl(c,P,*HAV,"Havana",t,z=44,al="r",r=8); schema(c,a)
def aeroporturi(c,t,d,T): big(c,"9",560,690,520,t,.1,ORG); text(c,"AEROPORTURI",880,520,150,INK,eo(pr(t,.35,.3)),B,tr=3); text(c,"fără combustibil pentru avioane",884,600,62,INK,eo(pr(t,.6,.3)),MD); text(c,"din 10 februarie 2026",884,672,44,GREY,eo(pr(t,.8,.3)),MD)
def congres(c,t,d,T):
    a=eo(t/.3); x0,x1=260,W-260; y=560; p=eo(pr(t,.2,1.1)); line(c,x0,y,x1,y,INK,.35*a,5); line(c,x0,y,x0+(x1-x0)*p,y,ORG,a,8)
    circ(c,x0,y,15,RED,a); circ(c,x1,y,15,INK,eo(pr(t,1.2,.2)))
    for i in range(1,6): circ(c,x0+(x1-x0)*i/6,y,6,INK,.6*a)
    text(c,"28 DECEMBRIE",x0-30,y-64,84,INK,a,B,tr=2); text(c,"atacul",x0-28,y+84,56,RED,a,SB); text(c,"3 IANUARIE",x1+30,y-64,84,INK,eo(pr(t,1.1,.3)),B,"r",2); text(c,"Congres nou",x1+28,y+84,56,ORG,eo(pr(t,1.25,.3)),SB,"r"); text(c,"6 ZILE",W/2,y-150,190,INK,eo(pr(t,1.5,.3)),B,"c",4)
# ================== suprapuneri
def over(c,s,t,d,T):
    o=s["o"]
    if "cr" in o and o["cr"]:
        a=.9*eo(pr(t,.1,.4)); g=cairo.LinearGradient(0,H-150,0,H); g.add_color_stop_rgba(0,0,0,0,0); g.add_color_stop_rgba(1,0,0,0,.6*a); c.set_source(g); c.paint(); text(c,"Foto: "+o["cr"],W-64,H-44,27,INK,a,MD,"r")
    elif "title" not in o:
        lab="RECONSTITUIRE"; a=.80*eo(pr(t,.1,.4)); w=tw(c,lab,MONO,22,2); rect(c,64,54,w+52,42,(0,0,0),.38*a); circ(c,84,75,5,ORG,a); text(c,lab,100,83,22,INK,a,MONO,tr=2,sh=False)
    if "nume" in o: p=eo(pr(t,.3,.4)); line(c,1010,470,1010,640,ORG,p,7,p); text(c,o["nume"],1050,560,110,INK,p,B); text(c,o["rol"],1052,626,56,GREY,p,MD)
    if "date" in o:
        p=eo(pr(t,.25,.45)); q=1-eo(pr(t,3.4,.5)); shade(c,.55*p*q,"b"); line(c,96,H-150,96,H-92,ORG,p*q,6,p); text(c,o["date"],124,H-98,76,INK,p*q,B,tr=2)
    if "title" in o:
        a=eo(pr(t,.5,1.0))*(1-eo(pr(t,d-.55,.5))); rect(c,0,0,W,H,(0,0,0),.30*a); text(c,"DE CE CUBA?",W/2,H/2+10,270,INK,a,B,"c",12); line(c,W/2-460,H/2+60,W/2+460,H/2+60,ORG,a,5,eo(pr(t,.9,.8))); text(c,"de ce tocmai acum",W/2,H/2+140,72,INK,a*eo(pr(t,1.2,.6)),MD,"c",3)
