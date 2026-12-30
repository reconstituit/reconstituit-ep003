"""Graficele „Totul despre Cuba”: cele noi (mai jos) + cele din varianta scurtă (vechi.py). Cifrele: core/plans/cuba-scenariu-v8.md și research/."""
import math
import vechi
from vechi import *
from gfx import text,line,rect,circ,pr,eo,cl,at,cam,harta,font,tw,ceasf,W,H,INK,ORG,GREY,RED,BLU,GRN,B,SB,MD,MONO,big,pin,fmt
from vechi import HAV,KW,MIA,GT,arc,lbl,et,loc3,sursa3
import gfx
HAR={"CUB":(.95,.62,.30),"USA":(.36,.52,.68)}
MOA=(-74.94,20.66)
def _bg(c,t):
    for i in range(9): y=(i*140+t*9)%(H+140)-70; line(c,0,y,W,y,(.5,.6,.7),.05,1)
def nota(c,s,t,a0=.6): text(c,s,W/2,H-60,40,GREY,eo(pr(t,a0,.4)),MD,"c",1)
def _duo(c,t,a,b,za=300,zb=100,ca=ORG,cb=INK,q=.35): text(c,a,W/2,H/2+60,za*(1.04-.04*eo(pr(t,.05,.3))),ca,eo(pr(t,.05,.3)),B,"c",6); text(c,b,W/2,H/2+60+zb*1.5,zb,cb,eo(pr(t,q,.3)),SB,"c",4)
def _harta(c,t,d,c0,s,k="larg",hl=HAR,dz=.04): _bg(c,t); P=cam(c0,s*(1+dz*t/d),.5,.52); harta(c,P,k,hl,eo(t/.3)); return P
def harta_noapte(c,t,d,T):
    P=_harta(c,t,d,(-80.2,22.6),150,"apr"); u=eo(pr(t,.2,d*.95)); lbl(c,P,*HAV,"Havana",t-.3,z=54)
    for i in range(4): a=(-84.6+.18*i,27.2-.12*i); b=(-82.75+.14*i,23.75+.05*i); q=(a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u); x,y=P(*q); x0,y0=P(*a); line(c,x0,y0,x,y,ORG,.35,3); vechi.jet(c,x,y,.55,math.atan2(P(*b)[1]-y0,P(*b)[0]-x0),INK,1.) if True else None
    text(c,"4 AVIOANE",W/2,H-110,110,INK,eo(pr(t,.6,.3)),B,"c",6); nota(c,"traseu schematic",t,.8)
def an61(c,t,d,T): _duo(c,t,"1961","ultimul atac direct până în 2026",420,90)
def trei_fire(c,t,d,T): [ (text(c,s,W/2,380+i*190,150,ORG if i==2 else INK,eo(pr(t,(.05,.3,1.25)[i],.3)),B,"c",6)) for i,s in enumerate(("O RACHETĂ","O UZINĂ","O DATORIE CĂTRE ROMÂNIA"))]
def ani400(c,t,d,T): _duo(c,t,"400 DE ANI","sub coroana Spaniei",330,100)
def sclavie(c,t,d,T):
    a=eo(t/.3); line(c,330,560,1590,560,INK,.5*a,6); k=eo(pr(t,.6,1.2)); line(c,330,560,330+1260*k,560,ORG,a,8)
    for x,an,s in((330,"1856","Țările Române"),(1590,"1886","Cuba")): q=eo(pr(t,.2 if x<900 else 1.5,.3)); circ(c,x,560,18,ORG,q); text(c,an,x,470,170,INK,q,B,"c"); text(c,s,x,670,72,GREY,q,SB,"c")
    text(c,"30 DE ANI",W/2,500,80,ORG,eo(pr(t,1.0,.3)),B,"c",4); nota(c,"sfârșitul robiei, respectiv al sclaviei",t)
def doua_luni(c,t,d,T): _duo(c,t,"2 LUNI","de la explozie la război",380,100)
def drept(c,t,d,T): text(c,"AMERICA POATE",W/2,430,110,INK,eo(t/.25),SB,"c",8); text(c,"INTERVENI",W/2,680,300,ORG,eo(pr(t,.5,.3)),B,"c",8); nota(c,"amendamentul Platt, 1901",t)
def guantanamo(c,t,d,T): P=_harta(c,t,d,(-76.2,20.6),420,"apr"); x,y=P(*GT); [circ(c,x,y,20+100*((t*.7+i*.5)%1),RED,.7*(1-((t*.7+i*.5)%1)),5) for i in(0,1)]; pin(c,x,y,t,RED,13); text(c,"GUANTÁNAMO",x-40,y+170,130,INK,eo(pr(t,.3,.3)),B,"c",4)
def chirie(c,t,d,T): v=int(4085*eo(pr(t,.3,1.2))); text(c,fmt(v)+" $",W/2,620,380,ORG,eo(t/.25),B,"c",6); text(c,"pe an, pentru toată baza",W/2,760,84,INK,eo(pr(t,1.2,.3)),SB,"c",2)
def nichel(c,t,d,T): rect(c,W/2-170,300,340,340,ORG,eo(t/.25)*.95); rect(c,W/2-170,300,340,340,INK,eo(t/.25),6); text(c,"Ni",W/2,540,230,(.06,.07,.09),eo(pr(t,.1,.3)),B,"c",sh=False); text(c,"28",W/2-140,360,50,(.06,.07,.09),1,B,sh=False); text(c,"oțel inoxidabil",W/2,780,110,INK,eo(pr(t,.5,.3)),SB,"c",3)
def granma(c,t,d,T): _duo(c,t,"GRANMA","„Bunica”",380,120)
def miliarde2(c,t,d,T): _duo(c,t,"~2 MILIARDE $","firme americane naționalizate",290,90)
def _inel(c,P,q,km,col,k):
    x,y=P(*q); r=abs(P(q[0],q[1]+km/111.)[1]-y)*k; circ(c,x,y,r,col,.12); circ(c,x,y,r,col,.95,5); return x,y,r
def raza62(c,t,d,T):
    P=_harta(c,t,d,(-80.5,30.5),36,"lume"); k=eo(pr(t,.2,1.1)); _inel(c,P,(-83.,22.7),2000,RED,k); lbl(c,P,-83.,22.7,"rampele",t-.2,z=54,al="r"); lbl(c,P,-77.04,38.9,"Washington",t-1.0,z=70,col=INK); text(c,"~2.000 km",W-110,470,130,ORG,eo(pr(t,1.0,.3)),B,"r",3); nota(c,"raza rachetelor R-12",t,1.)
def blocada(c,t,d,T):
    P=_harta(c,t,d,(-77.5,23.4),88,"lume"); u=eo(pr(t,.2,1.6)); x0,y0=P(-75.2,20.2)
    for i in range(19): g=-1.45+i*.115; k=eo(pr(t,.15+i*.06,.4)); x,y=x0+math.cos(g)*760,y0+math.sin(g)*640; line(c,x-22,y,x+22,y,INK,k,9); line(c,x-8,y-12,x+8,y-12,INK,k,7)
    text(c,"BLOCADA",330,900,140,ORG,eo(pr(t,.8,.3)),B,"l",4)
def schimb(c,t,d,T): text(c,"RACHETELE PLEACĂ",W/2,440,150,INK,eo(t/.25),B,"c",5); text(c,"AMERICA NU INVADEAZĂ",W/2,680,150,ORG,eo(pr(t,.9,.3)),B,"c",5)
def turcia62(c,t,d,T): P=_harta(c,t,d,(33,41),62,"eu",{"TUR":(.95,.62,.30),"USA":(.4,.5,.6)}); x,y=P(27.2,38.4); pin(c,x,y,t,RED,13); text(c,"TURCIA",*(lambda q:(q[0],q[1]+20))(P(35,39)),120,INK,eo(pr(t,.2,.3)),B,"c",8); text(c,"~30 DE ANI DE TĂCERE",W/2,H-110,110,ORG,eo(pr(t,1.0,.3)),B,"c",4)
def blocul(c,t,d,T): P=_harta(c,t,d,(24.5,48.5),66,"eu",{"ROU":(.95,.62,.30),"RUS":(.55,.30,.28),"POL":(.45,.36,.36),"HUN":(.45,.36,.36),"BGR":(.45,.36,.36),"CZE":(.45,.36,.36),"SVK":(.45,.36,.36)}); x,y=P(25,45.8); text(c,"ROMÂNIA",x,y+20,80,INK,eo(pr(t,.2,.3)),B,"c",4)
def mesaj1(c,t,d,T): text(c,"„N-AM ȘTIUT”",W/2,600,280,INK,eo(t/.25),B,"c",4); nota(c,"mesajul, după diplomatul american Raymond Garthoff",t)
def mesaj2(c,t,d,T): text(c,"„NU INTRĂM ÎN RĂZBOI”",W/2,590,178,ORG,eo(t/.25),B,"c",4); nota(c,"într-un conflict pornit de sovietici, fără acordul României",t)
def moa(c,t,d,T): P=_harta(c,t,d,(-76.6,21.),300,"apr"); x,y=P(*MOA); pin(c,x,y,t,ORG,14); line(c,x,y,x-120,y-190,INK,.8,4); text(c,"LAS CAMARIOCAS",x-120,y-215,120,INK,eo(pr(t,.2,.3)),B,"c",4); text(c,"Moa",x+36,y+20,60,ORG,eo(pr(t,.4,.3)),SB); lbl(c,P,*GT,"Guantánamo",t-.5,z=44,al="r",r=7)
def mil84(c,t,d,T): v=int(84*eo(pr(t,.4,1.6))); text(c,f"{v} MILIOANE",W/2,560,300,ORG,eo(t/.25),B,"c",5); text(c,"de ruble transferabile, credit din 1982",W/2,700,80,INK,eo(pr(t,1.4,.3)),SB,"c",2)
def tur(c,t,d,T):
    P=_harta(c,t,d,(-79.4,21.7),205,"apr"); R=[HAV,(-83.7,22.42),(-82.0,22.75),(-79.97,22.41),(-79.0,21.95),(-77.92,21.38),(-76.26,20.89),(-75.82,20.03),(-75.2,20.15),(-74.94,20.66),(-76.26,20.95),(-78.76,21.84),(-81.57,23.04),HAV]; D=[math.dist(a,b) for a,b in zip(R,R[1:])]; q=eo(pr(t,.1,d*.95))*sum(D); X=[P(*R[0])]
    for (a,b),l in zip(zip(R,R[1:]),D):
        k=cl(q/l); X.append(P(a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k)); q-=l
        if q<=0: break
    for w_,al in((22,.16),(8,1)): c.new_path(); [c.line_to(*z) for z in X]; c.set_source_rgba(*ORG,al); c.set_line_width(w_); c.set_line_join(1); c.stroke()
    [pin(c,*P(*z),t,INK,7) for z in R[:-1]]; circ(c,*X[-1],16,ORG,1); text(c,"35 DE ZILE",W/2,H-120,120,INK,eo(pr(t,.3,.3)),B,"c",5); nota(c,"traseu schematic",t)
def _bara(c,t,p0,p1,s,s2): k=eo(pr(t,.2,1.2)); rect(c,300,520,1320,130,(.16,.20,.25),.95); rect(c,300,520,1320*p0*k,130,ORG,1); rect(c,300+1320*p0*k,520,1320*(p1-p0)*k,130,ORG,.45); text(c,s,300,470,200,ORG,eo(pr(t,.2,.3))); text(c,s2,300,760,80,INK,eo(pr(t,.6,.3)),SB)
def proc75(c,t,d,T): _bara(c,t,.70,.80,"70–80%","gata. Atât s-a construit.")
def treime(c,t,d,T): a=eo(t/.3); [ (rect(c,460+i*350,320,300,360,ORG if i<2 else RED,(1. if i<2 else 1-.85*eo(pr(t,.7,.6)))*a),) for i in range(3)]; text(c,"–1/3 DIN ECONOMIE, ÎN 4 ANI",W/2,820,120,INK,eo(pr(t,.8,.3)),B,"c",4)
def plute(c,t,d,T):
    P=_harta(c,t,d,(-81.3,24.4),300,"apr"); a,b=HAV,(-81.2,24.75)
    for i in range(70): k=((t*.10+i*.0143*7)%1); w=((i*37)%23-11)/23.; x,y=P(a[0]+(b[0]-a[0])*k+w*1.1*math.sin(math.pi*k),a[1]+(b[1]-a[1])*k); circ(c,x,y,6,INK,.9*math.sin(math.pi*k)*eo(pr(t,i*.015,.3)))
    text(c,"PESTE 30.000 DE OAMENI",W/2,H-110,120,ORG,eo(pr(t,.3,.3)),B,"c",4)
def an97(c,t,d,T): text(c,"1997",W/2,600,420,ORG,eo(t/.25),B,"c",8); text(c,"trebuia să vină nichelul",W/2,730,84,INK,eo(pr(t,.4,.3)),SB,"c",2)
def gram0(c,t,d,T): _duo(c,t,"0 GRAME","nicio urmă găsită de noi",360,90,RED)
def datoria(c,t,d,T): v=int(1741566698*eo(pr(t,.15,1.9))); text(c,f"{v:,}".replace(",","."),W/2,560,250,ORG,eo(t/.25),B,"c",4); text(c,"de ruble transferabile",W/2,700,90,INK,eo(pr(t,1.2,.3)),SB,"c",2); nota(c,"datoria Cubei către România la 31 octombrie 2025 · raportul Curții de Conturi, octombrie 2026",t,1.6)
def sterge(c,t,d,T): text(c,"DATORIA",W/2,610,360,INK,eo(t/.2),B,"c",6); line(c,470,515,470+980*eo(pr(t,.45,.45)),490,RED,1,24)
def an2013(c,t,d,T): _duo(c,t,"2013","termenul promis de Venezuela",420,90)
def cartela(c,t,d,T): _duo(c,t,"1962","de atunci există cartela",420,90)
def chifla(c,t,d,T):
    k=eo(pr(t,1.2,.6))
    for i,(g,s) in enumerate(((80,"era"),(40,"2026"))): q=eo(pr(t,.1+i*1.1,.3)); x=600+i*720; r=170 if i==0 else 170*(1-.29*k); c.save(); c.translate(x,470); c.scale(1.25,1); circ(c,0,0,r,(.85,.62,.36),q); c.restore(); text(c,f"{g} g",x,800,200,INK if i==0 else ORG,q,B,"c"); text(c,s,x,880,64,GREY,q,MD,"c")
def salariu(c,t,d,T): text(c,"6.900 PESOS",W/2,470,250,INK,eo(t/.25),B,"c",4); text(c,"salariul mediu",W/2,560,72,GREY,eo(pr(t,.2,.3)),MD,"c",1); text(c,"3.000",W/2,790,200,ORG,eo(pr(t,1.6,.3)),B,"c",4); text(c,"30 de ouă",W/2,870,72,GREY,eo(pr(t,1.8,.3)),MD,"c",1)
def luna(c,t,d,T):
    n=0
    for q in range(3):
        for i in range(30):
            if q==2 and i>=9: break
            x=230+q*500+(i%6)*76; y=360+(i//6)*88; k=eo(pr(t,.05+n*.02,.15)); c.save(); c.translate(x,y); c.scale(.8,1); circ(c,0,0,34,(.93,.86,.76),k); c.restore(); n+=1
    text(c,"O LUNĂ DE MUNCĂ",W/2,H-130,130,ORG,eo(pr(t,1.2,.3)),B,"c",5)
def medici(c,t,d,T):
    P=_harta(c,t,d,(-5,12),6.0,"lume",{"CUB":(.95,.62,.30)}); Q=[(-66,8),(-90,15),(-86,13),(-72,19),(-47,-15),(-64,-17),(15,-4),(18,-12),(25,-29),(28,-26),(35,-18),(38,-5),(37,0),(39,9),(-15,12),(-8,8),(-1,8),(2,28),(10,34),(51,25),(45,24),(69,34),(85,28),(125,-9),(16,38),(16,41),(43,12),(-10,20),(30,15),(-61,14),(-59,13),(-61,10),(-77,18),(47,-19),(30,-2)]
    x0,y0=P(-79,22); [arc(c,(x0,y0),P(*q),eo(pr(t,.2+i*.06,.6)),60,ORG,2,.55) or circ(c,*P(*q),8,INK,eo(pr(t,.6+i*.06,.3))) for i,q in enumerate(Q)]; text(c,"24.000+ DE MEDICI · ~50 DE ȚĂRI",W/2,H-110,104,INK,eo(pr(t,.6,.3)),B,"c",3)
def pareri(c,t,d,T): q=at(T,"c14_10","Washingtonul,",3.); text(c,"„SOLIDARITATE”",W/2,440,190,INK,eo(pr(t,.5,.3)),B,"c",4); text(c,"Havana",W/2,520,64,GREY,eo(pr(t,.2,.3)),MD,"c"); text(c,"„MUNCĂ FORȚATĂ”",W/2,730,190,ORG,eo(pr(t,1.8,.3)),B,"c",4); text(c,"Washington",W/2,810,64,GREY,eo(pr(t,1.6,.3)),MD,"c")
def sugari(c,t,d,T): text(c,"MORTALITATEA INFANTILĂ",W/2,340,100,INK,eo(t/.3),SB,"c",5); [ (rect(c,620,430+i*170,680*v*eo(pr(t,.4+i*.3,.8)),110,col,1),text(c,s,590,512+i*170,80,INK,eo(pr(t,.3+i*.3,.3)),SB,"r")) for i,(s,v,col) in enumerate((("Cuba",.86,ORG),("SUA",1.,BLU)))]; nota(c,"cifre oficiale, începutul anilor 2000 · lungimile sunt schematice",t,.8)
def milion(c,t,d,T): _duo(c,t,"PESTE 1.000.000","au plecat, 2021–2026",236,100)
def rachetadrona(c,t,d,T): text(c,"1962",W/2-420,420,130,GREY,eo(t/.25),B,"c"); text(c,"RACHETE",W/2-420,620,190,INK,eo(pr(t,.1,.3)),B,"c",3); line(c,W/2,340,W/2,680,INK,.5,4); text(c,"2026",W/2+420,420,130,GREY,eo(pr(t,1.0,.3)),B,"c"); text(c,"DRONE",W/2+420,620,190,ORG,eo(pr(t,1.1,.3)),B,"c",3)
def granma2(c,t,d,T): text(c,"„GRANMA”",W/2,620,360,ORG,eo(t/.2),B,"c",6)
def ranit(c,t,d,T): text(c,"1 RĂNIT",W/2,600,320,INK,eo(t/.25),B,"c",5); text(c,"spune Cuba",W/2,720,84,GREY,eo(pr(t,.3,.3)),MD,"c",1)
def veto(c,t,d,T): _duo(c,t,"DREPT DE VETO","America poate bloca orice rezoluție",240,84)
def doua_versiuni(c,t,d,T): text(c,"„AM OPRIT UN PERICOL”",W/2,440,160,INK,eo(t/.25),B,"c",3); text(c,"Washington",W/2,520,60,GREY,eo(pr(t,.2,.3)),MD,"c"); text(c,"„PERICOLUL E INVENTAT”",W/2,730,160,ORG,eo(pr(t,1.3,.3)),B,"c",3); text(c,"Havana",W/2,810,60,GREY,eo(pr(t,1.5,.3)),MD,"c")
def m_32(c,t,d,T): text(c,"32 DE MINUTE",110,250,220,INK,eo(pr(t,.2,.3)),B,"l",4); text(c,"de la ordin la impact",116,340,72,ORG,eo(pr(t,.5,.3)),SB); sursa3(c,eo(t/.35))
def m_golful2(c,t,d,T):
    L=loc3("m_golful",t); a=eo(t/.35); x,y=L("pig"); et(c,x,y,"GOLFUL PORCILOR",t-.3,92,dy=-230,sub="aprilie 1961"); sursa3(c,a)

def nume_maine(c,t,d,T): text(c,"USS MAINE",110,H-210,190,INK,eo(pr(t,.35,.3)),B,"l",5); text(c,"după statul american Maine",116,H-120,70,ORG,eo(pr(t,.8,.3)),SB)
def t32(c,t,d,T): text(c,"32 DE MINUTE",110,250,220,INK,eo(pr(t,.2,.3)),B,"l",4); text(c,"de la ordin la impact",116,340,72,ORG,eo(pr(t,.5,.3)),SB)
