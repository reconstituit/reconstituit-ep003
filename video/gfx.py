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

# --- timpul unui cuvânt, cu rezervă
def at(T,l,w,df,after=-1.):
    try: return T(l,w,after)
    except KeyError: print("cuvânt lipsă",l,w); return df
# --- harta reală (Natural Earth): granițe, Dunărea, calea ferată
_G=None
LOC=dict(zarnesti=(25.33,45.56,"ZĂRNEȘTI"),brasov=(25.61,45.66,"Brașov"),predeal=(25.58,45.50,"Predeal"),ploiesti=(26.02,44.93,""),chitila=(25.98,44.51,"CHITILA"),buc=(26.10,44.43,"București"),videle=(25.53,44.29,"RĂDULEȘTI"),giurgiu=(25.96,43.90,"GIURGIU"))
RUTA=[(25.33,45.56),(25.47,45.60),(25.61,45.66),(25.57,45.58),(25.58,45.50),(25.54,45.41),(25.62,45.28),(25.72,45.13),(25.88,45.00),(26.02,44.93),(26.04,44.75),(26.00,44.60),(25.98,44.51),(25.96,44.44),(25.82,44.38),(25.66,44.31),(25.53,44.29),(25.60,44.18),(25.74,44.07),(25.86,43.99),(25.96,43.90)]
OPR={"zarnesti":0,"brasov":2,"predeal":4,"chitila":12,"videle":16,"stanesti":19,"giurgiu":20}
def geo():
    global _G
    if _G is None: _G=json.load(open(os.path.dirname(os.path.abspath(__file__))+"/harta.json"))
    return _G
def spl(P,n=10):
    Q=[P[0]]+P+[P[-1]]; o=[]
    for a,b,c_,d in zip(Q,Q[1:],Q[2:],Q[3:]):
        for k in range(n): t=k/n; o.append(tuple(.5*(2*b[i]+(c_[i]-a[i])*t+(2*a[i]-5*b[i]+4*c_[i]-d[i])*t*t+(3*b[i]-a[i]-3*c_[i]+d[i])*t**3) for i in(0,1)))
    return o+[P[-1]]
RS=spl(RUTA)
def cam(c0,s,ox=.5): return lambda lon,lat:(W*ox+(lon-c0[0])*math.cos(math.radians(44.7))*s,H/2-(lat-c0[1])*s)
def harta(c,P,a=1.,z=1.):
    G=geo(); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for k,f,al in(("ROU",(.20,.26,.31),.62),("BGR",(.14,.17,.20),.55)):
        for q in G[k]:
            c.new_path(); [c.line_to(*P(*p)) for p in q]; c.close_path(); c.set_source_rgba(*f,al*a); c.fill_preserve(); c.set_source_rgba(.78,.82,.86,.40*a); c.set_line_width(2.4); c.stroke()
    for k,col,w,al in(("rau",(.30,.50,.66),2.2,.55),("rail",(.66,.70,.74),1.2,.20)):
        c.set_source_rgba(*col,al*a); c.set_line_width(w); c.new_path()
        for l in G[k]: c.new_sub_path(); [c.line_to(*P(*p)) for p in l]
        c.stroke()
def drum(c,P,p0,p1,col=ORG,a=1.,w=6,glow=True):
    """porțiunea p0..p1 (0..1) din traseu"""
    n=len(RS)-1; i0,i1=p0*n,p1*n
    if i1<=i0: return
    def q(i): k=min(n-1,int(i)); f=i-k; A,B_=RS[k],RS[k+1]; return P(A[0]+(B_[0]-A[0])*f,A[1]+(B_[1]-A[1])*f)
    pts=[q(i0)]+[P(*RS[k]) for k in range(int(i0)+1,int(math.ceil(i1)))]+[q(i1)]
    for ww,aa in(((w*3.6,.16),(w,1)) if glow else ((w,1),)):
        c.new_path(); [c.line_to(*p) for p in pts]; c.set_source_rgba(*col,aa*a); c.set_line_width(ww); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    return pts[-1]
def pz(k): return OPR[k]*10/(len(RS)-1)
def loc(c,P,k,t,s=None,sub=None,al="l",col=INK,z=54,r=9,dy=0,dx=26):
    x,y=P(*RUTA[OPR[k]]); p=eo(t*3); 
    if p<=0: return
    pin(c,x,y,t,col,r); X=x+dx if al=="l" else x-dx; text(c,s or LOC[k][2],X,y+z*.34+dy,z,col,p,B,al,2)
    if sub: text(c,sub,X,y+z*.34+dy+42,38,INK if col!=INK else GREY,p,MD,al)
def schema(c,a): text(c,"hartă reală, traseu aproximativ",W-70,H-56,24,GREY,.8*a,MONO,"r",sh=False)
# --- semne
def fuze(c,x,y,s,col=INK,a=1.):
    """focos schematic: con cu inele"""
    c.save(); c.translate(x,y); c.scale(s,s); c.set_source_rgba(*col,a); c.new_path(); c.move_to(-3,-34); c.curve_to(-1,-38,1,-38,3,-34); c.line_to(13,14); c.line_to(-13,14); c.close_path(); c.fill(); rect(c,-15,17,30,5,col,a); rect(c,-13,24,26,9,col,a); c.restore()
def lada(c,x,y,s,col=INK,a=1.,fill=.18):
    c.save(); c.translate(x,y); c.scale(s,s); rect(c,-58,-22,116,44,col,fill*a); rect(c,-58,-22,116,44,col,a,3)
    for q in(-7,8): line(c,-58,q,58,q,col,.5*a,1.5)
    for q in(-40,40): rect(c,q-6,-22,12,44,col,.35*a)
    c.restore()
def vagon(c,x,y,s,col=INK,a=1.,open_=0.,k13=False,w=230):
    c.save(); c.translate(x,y); c.scale(s,s); c.new_path(); r=16; c.arc(-w/2+r,-86+r,r,math.pi,1.5*math.pi); c.arc(w/2-r,-86+r,r,1.5*math.pi,0); c.line_to(w/2,0); c.line_to(-w/2,0); c.close_path(); c.set_source_rgba(*col,(.26 if not k13 else .34)*a); c.fill_preserve(); c.set_source_rgba(*col,a); c.set_line_width(3); c.stroke()
    n=int(w/23)
    for i in range(1,n): line(c,-w/2+i*w/n,-70,-w/2+i*w/n,-4,col,.35*a,1.6)
    if open_>0: rect(c,w*.06,-72,w*.38*open_,70,(.02,.03,.04),.96*a); rect(c,w*.06,-72,w*.38*open_,70,ORG,a,3)
    for q in(-w*.36,-w*.24,w*.24,w*.36): circ(c,q,13,10,col,a,3)
    line(c,-w/2-9,2,w/2+9,2,col,a,4); c.restore()
def loco(c,x,y,s,col=INK,a=1.):
    c.save(); c.translate(x,y); c.scale(s,s); c.new_path(); c.move_to(-110,0); c.line_to(-110,-76); c.line_to(88,-76); c.line_to(112,-34); c.line_to(112,0); c.close_path(); c.set_source_rgba(*col,.45*a); c.fill_preserve(); c.set_source_rgba(*col,a); c.set_line_width(3); c.stroke(); rect(c,70,-64,24,24,col,.8*a)
    for q in(-84,-58,-32,32,58,84): circ(c,q,13,11,col,a,3)
    c.restore()
def cifra(c,n,s,t,sub=None,col=ORG,y=640,z=470,a0=0.,unit=""):
    a=eo(pr(t,a0,.3)); k=1.06-.06*a; text(c,n+unit,W/2,y,z*k,col,a,B,"c"); text(c,s,W/2,y+104,72,INK,eo(pr(t,a0+.18,.35)),SB,"c",4)
    if sub: text(c,sub,W/2,y+168,46,GREY,eo(pr(t,a0+.35,.35)),MD,"c",1)
# ================== grafice
def zece(c,t,d,T):
    for i in range(10): sil(c,195+i*170,650,.92,(.10,.13,.17),eo(pr(t,i*.05,.3)),INK,.5)
    text(c,"10 JANDARMI",W/2,300,190,ORG,eo(pr(t,at(T,"a5","10",.0)-.05,.3)),B,"c",6); text(c,"pe un singur tren",W/2,372,56,INK,eo(pr(t,.35,.35)),MD,"c",1)
def harta1(c,t,d,T):
    a=eo(t/.4); u=eo(t/d); P=cam((25.72-.05*u,44.70+.01*u),478+12*u); harta(c,P,a); drum(c,P,0,1,INK,.22*a,4,False)
    q=at(T,"b1","refaci",2.4); k=1-eo(pr(t,.35,max(1.2,d-1.0))); drum(c,P,k,1)
    loc(c,P,"giurgiu",t,sub="lipsa e descoperită",col=RED); loc(c,P,"predeal",t-1.7,"PREDEAL",al="r",z=40,r=6); loc(c,P,"zarnesti",t-2.1,sub="de aici pleacă trenul",al="r",col=ORG); x,y=P(*LOC["buc"][:2]); circ(c,x,y,26,INK,.10*a); text(c,"București",x+36,y+12,40,GREY,a,MD); text(c,"BULGARIA",P(26.5,43.72)[0],P(26.5,43.72)[1],44,GREY,.7*a,SB,"c",8); schema(c,a)
def racheta(c,t,d,T):
    a=eo(t/.4); y=560; x0,x1=300,1500; c.save(); c.translate(0,-6*eo(t/d))
    c.new_path(); c.rectangle(x0,y-46,x1-x0-170,92); c.set_source_rgba(.62,.66,.70,.30*a); c.fill_preserve(); c.set_source_rgba(*INK,a); c.set_line_width(3); c.stroke()
    for q in(x0+330,x0+640,x0+980): line(c,q,y-46,q,y+46,INK,.5*a,2)
    for s in(-1,1):
        c.new_path(); c.move_to(x0+10,y+s*46); c.line_to(x0+190,y+s*46); c.line_to(x0+90,y+s*120); c.line_to(x0-20,y+s*120); c.close_path(); c.set_source_rgba(.62,.66,.70,.30*a); c.fill_preserve(); c.set_source_rgba(*INK,a); c.stroke()
    g=eo(pr(t,.45,.5)); c.translate(34*g,0); c.new_path(); c.move_to(x1-166,y-46); c.line_to(x1-40,y-22); c.curve_to(x1+8,y-14,x1+8,y+14,x1-40,y+22); c.line_to(x1-166,y+46); c.close_path(); c.set_source_rgba(*ORG,(.35+.5*g)*a); c.fill_preserve(); c.set_source_rgba(*ORG,a); c.set_line_width(4); c.stroke(); c.restore()
    p=eo(pr(t,.7,.4)); line(c,x1-52,y-70,x1-52,y-190,ORG,p,4,p); text(c,"FOCOSUL",x1-52,y-215,110,ORG,p,B,"c",4); text(c,"racheta, schematic",W/2-200,y+230,44,GREY,a,MD,"c",1)
def doi(c,t,d,T):
    q=at(T,"b7","2",2.); text(c,"REGULA",W/2,230,56,ORG,eo(t/.35),SB,"c",8)
    for i in range(4):
        x=330+i*420; a=eo(pr(t,i*.10,.35)); vagon(c,x,760,1.55,INK,a)
        for j in(0,1): sil(c,x-62+j*124,520,.62,(.12,.16,.20),eo(pr(t,q-.05+i*.13+j*.06,.3)),ORG,.9)
    text(c,"2 JANDARMI LA FIECARE VAGON",W/2,960,84,INK,eo(pr(t,q,.4)),B,"c",3)
def harta2(c,t,d,T):
    u=eo(t/d); a=eo(t/.35); P=cam((25.86-.18*u,44.62-.22*u),760+260*u); harta(c,P,a); drum(c,P,0,1,INK,.22*a,4,False); drum(c,P,0,pz("chitila")+(pz("videle")-pz("chitila"))*eo(pr(t,.1,1.3))); x,y=P(*LOC["buc"][:2]); circ(c,x,y,60,INK,.10*a); text(c,"București",x+74,y+14,48,GREY,a,MD); loc(c,P,"videle",t-1.1,sub="județul Teleorman",al="r",col=ORG,z=84); schema(c,a)
def _axa(c,t,a,pct=True):
    y=600; line(c,190,y,1730,y,INK,.75*a,5,eo(t/1.1)); R=[(250,"BRAȘOV","plecare, ~02:00"),(520,"PREDEAL","o oră"),(1110,"RĂDULEȘTI","aproape 3 ore"),(1440,"STĂNEȘTI","15 minute"),(1680,"GIURGIU","15:30")]
    ex=[640,730,815,905,990,1290]
    for i,(x,s,u) in enumerate(R):
        p=eo(pr(t,.15+i*.16,.35)); (circ(c,x,y,15*p,ORG,1) if pct or i==0 else None); text(c,s,x,y-70,50,INK,p*a,B,"c",1); text(c,u,x,y-28 if 0 else y+74,40,GREY,p*a,MD,"c")
    return y,ex,R
def opriri(c,t,d,T):
    y,ex,R=_axa(c,t,1.); q=at(T,"c5","10",1.1)
    for i,x in enumerate(ex): circ(c,x,y,10*eo(pr(t,q+i*.12,.25)),INK,1)
    p=eo(pr(t,q-.05,.35)); text(c,"~10 OPRIRI ȘI ÎNCETINIRI",W/2,330,130,ORG,p,B,"c",3); text(c,"sâmbătă, 16 iulie 2011",W/2,880,46,GREY,eo(pr(t,.6,.4)),MD,"c",1)
def opriri2(c,t,d,T):
    y,ex,R=_axa(c,t+9,.45,False); X=sorted(ex+[r[0] for r in R[1:]]); n=len(X); k=int(cl(t/.34,0,n-1)); x=X[k]
    for i,q in enumerate(X): text(c,"?",q,y+22,72,ORG,1 if i<=k else .15,B,"c")
    f=eo(pr(t,k*.34,.2)); vagon(c,W/2,370,2.3,INK,eo(t/.3),open_=eo(pr(t,.25,.7)),k13=True); text(c,"13",W/2-130,340,96,INK,eo(t/.3),B,"c"); circ(c,x,y,34+10*f,ORG,.9*(1-.5*f),4); text(c,"ORICARE DINTRE ELE",W/2,890,84,INK,eo(pr(t,.3,.4)),B,"c",3)
def litri(c,t,d,T): cifra(c,"70",  "LITRI DE MOTORINĂ",t,"recunoscuți de mecanic")
def ipoteza(c,t,d,T):
    a=eo(t/.3); c.save(); c.translate(W/2,H/2); c.scale(1+.03*t/d,1+.03*t/d); text(c,"IPOTEZA DIN PRIMELE ZILE",W/2-W/2,-40,150,INK,a,B,"c",4); line(c,-430,6,430,6,ORG,a,6,eo(pr(t,.2,.5))); text(c,"nu s-a confirmat",0,96,70,ORG,eo(pr(t,.5,.4)),SB,"c",2); c.restore()
def _grila(c,n,lit,x0,y0,col,p,per=16,dx=92,dy=104,s=1.05):
    for k in range(n): a=eo((p*(n+14)-k)/10); fuze(c,x0+(k%per)*dx,y0+(k//per)*dy,s,col if k<lit else GREY,a if k<lit else .3*a)
def n64(c,t,d,T):
    q=at(T,"e1","64",.8); text(c,"64",420,640,460,ORG,eo(pr(t,q-.1,.3)),B,"c"); text(c,"de focoase",420,730,70,INK,eo(pr(t,q+.1,.3)),SB,"c",2); _grila(c,64,64,880,250,INK,cl(t/1.1),8,112,88,1.0)
def mm122(c,t,d,T):
    a=eo(t/.35); x,y=620,560; circ(c,x,y,235,(.05,.06,.08),.75*a); circ(c,x,y,235,INK,a,6,eo(t/.8)); circ(c,x,y,205,INK,.35*a,2)
    for i in range(24): g=i*math.pi/12; line(c,x+math.cos(g)*205,y+math.sin(g)*205,x+math.cos(g)*222,y+math.sin(g)*222,INK,.5*a,2)
    p=eo(pr(t,.3,.5)); line(c,x-235*p,y,x+235*p,y,ORG,1,5); [line(c,x+s*235*p,y-22,x+s*235*p,y+22,ORG,p,5) for s in(-1,1)]; text(c,"122 mm",980,610,230,ORG,eo(pr(t,.35,.35)),B); text(c,"diametrul rachetei",988,690,64,INK,eo(pr(t,.55,.35)),MD)
def n80(c,t,d,T):
    q=at(T,"e7","80",1.45); z=eo(pr(t,q-.05,.25)); text(c,"64",420,600,430,GREY if z>.1 else INK,eo(t/.3)*(1-.65*z),B,"c"); line(c,190,455,650,455,RED,.95,16,eo(pr(t,max(.1,q-.75),.3))); text(c,"80",1250,650,560*(1.1-.1*z),ORG,z,B,"c"); text(c,"DE FOCOASE",1250,750,76,INK,eo(pr(t,q+.12,.3)),SB,"c",4); text(c,"4 lăzi × 20",1250,815,52,GREY,eo(pr(t,q+.3,.3)),MD,"c",1)
def sud(c,t,d,T):
    q0=at(T,"f5","Rădulești,",2.1); q=at(T,"f5","sud,",3.2); a=eo(t/.4); u=eo(t/d); P=cam((25.70,44.28-.10*u),900+80*u); harta(c,P,a); drum(c,P,0,1,INK,.22*a,4,False); drum(c,P,pz("videle"),pz("videle")+(1-pz("videle"))*eo(pr(t,q-.2,1.6)),RED); x,y=P(*LOC["buc"][:2]); circ(c,x,y,66,INK,.10*a); text(c,"București",x+80,y+14,50,GREY,a,MD)
    loc(c,P,"videle",t-q0+.15,sub="sigiliile, întregi (spun jandarmii)",al="r",col=INK,z=66); loc(c,P,"giurgiu",t-q-.6,sub="ușa e găsită deschisă",col=RED,z=66); p=eo(pr(t,q+.3,.4)); text(c,"SPRE SUD",P(25.98,44.12)[0]+40,P(25.98,44.12)[1],110,RED,p,B,tr=4); schema(c,a)
def nord(c,t,d,T):
    q=at(T,"f6","nord.",1.4); a=eo(t/.25); u=eo(t/d); P=cam((25.70,44.26+.10*u),940); harta(c,P,a); drum(c,P,0,1,INK,.22*a,4,False); drum(c,P,pz("videle"),1,RED,.55); x,y=P(*LOC["buc"][:2]); circ(c,x,y,66,INK,.10*a); text(c,"București",x+80,y+14,50,GREY,a,MD); loc(c,P,"videle",t+1,al="r",z=50); loc(c,P,"giurgiu",t+1,z=50,col=RED); loc(c,P,"chitila",t-q+.25,sub="aici apar lăzile",al="r",col=ORG,z=96,r=13); schema(c,a)
def n19(c,t,d,T):
    q=at(T,"g5","20.",.8); text(c,"19",470,640,460,INK,eo(t/.3),B,"c"); text(c,"din 20",470,735,84,ORG,eo(pr(t,q-.1,.3)),SB,"c",2)
    for k in range(20):
        x,y=960+(k%5)*165,300+(k//5)*165; a=eo((cl(t/.8)*30-k)/8)
        if k<19: fuze(c,x,y,1.75,INK,a)
        else: p=eo(pr(t,q,.3)); fuze(c,x,y,1.75,ORG,.18*p); circ(c,x,y,66,ORG,p*(.7+.3*math.sin(t*5)),4); text(c,"?",x,y+26,84,ORG,p,B,"c")
def harta3(c,t,d,T):
    q=at(T,"g8","Chitila",3.2); r=at(T,"g8","rădulești.",q+1.6); a=eo(t/.4); u=eo(t/d); P=cam((25.80-.02*u,44.62-.14*u),640+190*u); harta(c,P,a); drum(c,P,0,1,INK,.22*a,4,False)
    p=pz("chitila")*eo(pr(t,.3,max(.8,q-.3)))+(pz("videle")-pz("chitila"))*eo(pr(t,r-.75,.9)); e=drum(c,P,0,p)
    if e: circ(c,*e,13,INK,1)
    x,y=P(*LOC["buc"][:2]); circ(c,x,y,46,INK,.10*a); text(c,"București",x+60,y+14,44,GREY,a,MD)
    k=eo(pr(t,q-.05,.3)); loc(c,P,"chitila",t-q+.1,col=ORG,z=84,r=12,dy=-26,dx=34); X,Y=P(*RUTA[OPR["chitila"]]); text(c,"1",X-70,Y+20,120,ORG,k,B,"c"); m=eo(pr(t,r-.05,.3)); loc(c,P,"videle",t-r+.1,al="r",z=84,r=12,dx=34,dy=60); X,Y=P(*RUTA[OPR["videle"]]); text(c,"2",X+66,Y+34,120,INK,m,B,"c"); schema(c,a)
def doua(c,t,d,T):
    q=at(T,"g10","ori",2.4,1.); 
    for i,(s,u,t0,col) in enumerate((("LĂZILE S-AU ÎNTORS","de la sud, înapoi la Chitila",.05,INK),("UȘA ERA DEJA DESCHISĂ","și la Rădulești n-a văzut nimeni",q-.05,ORG))):
        x=490+i*940; p=eo(pr(t,t0,.35)); dim=1-.55*eo(pr(t,q,.4)) if i==0 else 1; text(c,"AB"[i],x,330,130,col,p*dim,B,"c")
        if i==0:
            for k in range(4): lada(c,x-150+(k%2)*300+0,480+(k//2)*110,1.15,INK,p*dim)
            c.save(); c.translate(x,535); f=40*math.sin(min(1,t/2)*math.pi); line(c,120,0,-120,0,INK,.8*p*dim,7); line(c,-120,0,-84,-28,INK,.8*p*dim,7); line(c,-120,0,-84,28,INK,.8*p*dim,7); c.restore()
        else: vagon(c,x,620,2.3,INK,p,open_=eo(pr(t,q+.5,.6)),k13=True); text(c,"13",x-130,590,96,INK,p,B,"c")
        text(c,s,x,780,78,col if i else INK,p*dim,B,"c",2); text(c,u,x,840,44,GREY,p*dim,MD,"c")
    line(c,W/2,300,W/2,860,INK,.3,3,eo(pr(t,.2,.6)))
def varste(c,t,d,T):
    q=at(T,"h11","12.",2.5); 
    for n,x,t0 in(("15",560,at(T,"h11","15",.6)),("12",1360,q)): p=eo(pr(t,t0-.08,.35)); text(c,n,x,650,470,ORG if n=="12" else INK,p,B,"c"); text(c,"ANI",x,755,84,INK,p,SB,"c",8)
    text(c,"potrivit procurorilor",W/2,930,46,GREY,eo(pr(t,1.0,.4)),MD,"c",1)
def kile(c,t,d,T):
    q=at(T,"h12","25.",2.6); z=eo(pr(t,q-.05,.35)); text(c,"„peste 100 kg”",W/2,330,130,GREY,eo(t/.3)*(1-.35*z),B,"c"); text(c,"ce scrisese presa",W/2,390,44,GREY,eo(pr(t,.15,.3)),MD,"c"); line(c,W/2-400,290,W/2+400,290,RED,.9,12,eo(pr(t,max(.3,q-.7),.35))); lada(c,420,700,2.7,INK,z); text(c,"~25 kg",1180,770,300,ORG,z,B,"c"); text(c,"calculul nostru",1180,850,54,INK,eo(pr(t,q+.15,.3)),MD,"c")
def kile2(c,t,d,T):
    q=at(T,"h12a","14",1.6); r=at(T,"h12a","Restul",3.1); x0,wd,y=260,1400,560; p=eo(pr(t,q-.1,.5)); z=eo(pr(t,r,.5)); text(c,"O LADĂ, ~25 kg",W/2,270,84,INK,eo(t/.3),B,"c",3)
    rect(c,x0,y,wd,150,INK,.10); rect(c,x0,y,wd*.56*p,150,ORG,.95); rect(c,x0+wd*.56,y,wd*.44*z,150,(.42,.46,.36),.95); rect(c,x0,y,wd,150,INK,.8,3)
    for k in range(20): fuze(c,x0+42+k*37.5,y-56,.72,ORG,eo((cl(t/1.2)*28-k)/8))
    text(c,"20 de focoase",x0,y+226,66,ORG,p,B); text(c,"~14 kg",x0,y+292,58,INK,p,SB); text(c,"lemn și tablă",x0+wd,y+226,66,(.70,.76,.60),z,B,"r"); text(c,"~11 kg",x0+wd,y+292,58,INK,z,SB,"r")
def peste100(c,t,d,T):
    a=eo(t/.35); u=eo(t/d); P=cam((25.62,44.24-.04*u),900); harta(c,P,a); drum(c,P,0,pz("chitila"),INK,.35*a,4,False); e=drum(c,P,pz("chitila"),pz("chitila")+(1-pz("chitila"))*eo(pr(t,.2,2.2)),ORG); circ(c,*e,14,INK,1); loc(c,P,"chitila",t+1,sub="ușa se deschide",col=ORG,z=60,dy=-30); loc(c,P,"giurgiu",t-2.1,sub="cineva observă",col=RED,z=60); text(c,"PESTE",170,430,80,INK,eo(pr(t,.4,.3)),SB,tr=4); text(c,"100 km",160,610,220,ORG,eo(pr(t,.5,.35)),B); text(c,"dacă procurorii au dreptate",170,680,52,INK,eo(pr(t,.8,.35)),MD); schema(c,a)
def neaflat(c,t,d,T):
    a=eo(t/.35)
    for i,(s,u) in enumerate((("SUSPECȚII","unul trimis în judecată, minor"),("JANDARMII","trimiși în judecată, 2013"))):
        y=360+i*190; p=eo(pr(t,i*.2,.35)); text(c,s,330,y,96,INK,p,B,tr=3); text(c,u,334,y+52,44,GREY,p,MD); q=eo(pr(t,.6+i*.3,.3)); w=tw(c,"SENTINȚA: NEGĂSITĂ",B,66,2); rect(c,1590-w-50,y-62,w+50,92,ORG,.16*q); rect(c,1590-w-50,y-62,w+50,92,ORG,q,3); text(c,"SENTINȚA: NEGĂSITĂ",1590-25,y+7,66,ORG,q,B,"r",2)
    line(c,330,460,1590,460,INK,.2,2,a); text(c,"nevinovați până la proba contrarie",W/2,830,60,INK,eo(pr(t,1.4,.4)),SB,"c",2)
def n1(c,t,d,T):
    q=at(T,"k5","lipsea.",1.2)
    for k in range(80):
        x,y=330+(k%16)*84,290+(k//16)*118; L=k!=79
        if L: fuze(c,x,y,1.2,GREY,.42*eo(t/.3))
        else: p=eo(pr(t,.3,.35)); fuze(c,x,y,1.2,ORG,1); circ(c,x,y,58,ORG,p*(.75+.25*math.sin(t*5)),4)
    text(c,"79 GĂSITE  ·  1 LIPSĂ",W/2,980,92,INK,eo(pr(t,.45,.35)),B,"c",4)
def end2(c,t,d,T):
    a=eo(t/.4)*(1-eo(pr(t,d-.9,.9))); text(c,"RECONSTITUIT",W/2,190,96,INK,a,B,"c",9); line(c,W/2-240,220,W/2+240,220,ORG,a,4)
    rect(c,250,360,800,450,(0,0,0),.45*a); rect(c,250,360,800,450,INK,.55*a,3); text(c,"URMĂTORUL DOSAR",650,860,46,INK,a,SB,"c",3)
    circ(c,1430,585,172,(0,0,0),.45*a); circ(c,1430,585,172,ORG,a,5); text(c,"ABONEAZĂ-TE",1430,860,46,ORG,a,SB,"c",3)
BG=dict(zece="a5_gend",harta1="",racheta="b3_rocket",doi="b6_patrol",harta2="",opriri="d6_field",opriri2="d6_field",litri="d10_cans",ipoteza="d8_jump",n64="e8_crates",mm122="e1a_truck",n80="e7_fax",sud="",nord="",n19="g4_sack",harta3="",doua="g3_empty",varste="h5_feet",kile="h12_scale",kile2="h12_scale",peste100="",neaflat="k4_archive",n1="k8_water",end2="d6_field")
# ================== suprapuneri pe cadrele realiste
def over(c,s,t,d,T):
    o=s["o"]
    if "title" not in o:
        lab="DIALOG RECONSTITUIT" if o.get("dlg") else "IPOTEZĂ NECONFIRMATĂ" if o.get("hyp") else "RECONSTITUIRE, DUPĂ ACUZAȚIE" if o.get("hyp2") else "RECONSTITUIRE"; a=.80*eo(pr(t,.1,.4)); w=tw(c,lab,MONO,22,2); rect(c,64,54,w+52,42,(0,0,0),.38*a); circ(c,84,75,5,ORG,a); text(c,lab,100,83,22,INK,a,MONO,tr=2,sh=False)
    a0=o.get("at",.25)
    if "date" in o or "sub" in o:
        p=eo(pr(t,a0,.45)); q=1-eo(pr(t,a0+3.2,.5)); shade(c,.55*p*q,"b"); two="date" in o and "sub" in o; line(c,96,H-(190 if two else 140),96,H-86,ORG,p*q,6,p); text(c,o.get("date",o.get("sub","")),124,H-(134 if two else 92),76 if "date" in o else 64,INK,p*q,B if "date" in o else SB,tr=2)
        if two: text(c,o["sub"],126,H-88,42,INK,.9*p*q,MD)
    if "title" in o:
        a=eo(pr(t,.5,1.0))*(1-eo(pr(t,d-.55,.5))); rect(c,0,0,W,H,(0,0,0),.26*a); text(c,"JAFUL DIN VAGONUL 13",W/2,H/2-20,190,INK,a,B,"c",8); line(c,W/2-520,H/2+26,W/2+520,H/2+26,ORG,a,5,eo(pr(t,.9,.8))); text(c,"Zărnești – Giurgiu, iulie 2011",W/2,H/2+104,66,INK,a*eo(pr(t,1.2,.6)),MD,"c",3)
