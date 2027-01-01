"""Patru F-35A spre Cuba, noaptea, cadru vertical (Short). Cote publice F-35A: lungime 15,7 m, anvergură 10,7 m, înălțime 4,4 m, suprafața aripii 42,7 m², ampenaj 6,9 m.
Harta, luminile și linia de 12 mile: harta3d.py. Avioanele sunt mărite față de hartă (ca în film). Fără însemne, fără bombe.
PLAN=m_jeturi_v|m_150_v FR=1-150 SB_RES=1080x1920 python blender/jeturi3d.py"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import harta3d as H3, bpy,bmesh,math
from mathutils import Vector,Matrix
X,mix,ss=H3.X,H3.mix,H3.ss; D=bpy.data
def f35(n,mat,dark,glass,glow):
    V=[];F=[];M=[]
    def add(vs,fs,m): b=len(V); V.extend(vs); F.extend([tuple(b+i for i in f) for f in fs]); M.extend([m]*len(fs))
    # fuzelaj: secțiuni (x de la bot, semilățime, sus, jos, linia muchiei)
    S=[(0,.02,.02,-.02,0),(.5,.22,.16,-.18,0),(1.3,.46,.36,-.36,0),(2.3,.68,.58,-.55,.0),(3.4,.88,.80,-.72,.02),(4.4,1.05,.96,-.86,.05),(5.0,1.62,1.02,-.95,.10),(6.2,1.80,1.06,-1.06,.12),(8.2,1.84,1.04,-1.10,.12),(10.2,1.74,.94,-1.04,.10),(12.0,1.42,.78,-.86,.05),(13.3,1.02,.66,-.68,0),(14.0,.74,.60,-.62,0)]
    R=[]
    for x,w,t,b,c in S:
        up=[(w*math.cos(a)**(.75),c+(t-c)*math.sin(a)**.9) for a in [i*math.pi/2/6 for i in range(7)]]; lo=[(w*max(0,math.cos(a))**.6,c-(c-b)*math.sin(a)**.8) for a in [i*math.pi/2/6 for i in range(1,7)]]
        r=up+[(-p,q) for p,q in up[::-1][1:]]; l=[(-p,q) for p,q in lo]+[(p,q) for p,q in lo[::-1][1:]]; R.append([(-x,p,q) for p,q in r+l])
    k=len(R[0]); add([p for r in R for p in r],[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(len(R)-1) for j in range(k)]+[tuple(range(k))[::-1]],0)
    def disc(x0,r0,x1,r1,m,cap=None,z=0.):
        q=24; add([(-x0,r0*math.cos(2*math.pi*i/q),z+r0*math.sin(2*math.pi*i/q)) for i in range(q)]+[(-x1,r1*math.cos(2*math.pi*i/q),z+r1*math.sin(2*math.pi*i/q)) for i in range(q)],[(i,(i+1)%q,q+(i+1)%q,q+i) for i in range(q)]+([tuple(range(q,2*q))] if cap else []),m)
    disc(13.7,.66,14.75,.52,1); disc(14.75,.47,14.2,.44,1); disc(14.3,.44,14.25,.40,3,1)
    # cabina
    C=[(2.55,.02,.56),(2.9,.26,.80),(3.5,.42,1.14),(4.1,.46,1.30),(4.8,.44,1.30),(5.5,.36,1.18),(6.3,.20,1.06)]; r=[]
    for x,w,t in C: r.append([(-x,w*math.cos(a),.50+(t-.50)*math.sin(a)) for a in [i*math.pi/10 for i in range(11)]])
    add([p for q in r for p in q],[(i*11+j,i*11+j+1,(i+1)*11+j+1,(i+1)*11+j) for i in range(len(r)-1) for j in range(10)],2)
    def placa(P,th,m=0):   # contur în plan (x de la bot, y, z) cu grosime pe normală
        a,b,c=(Vector((-p[0],p[1],p[2])) for p in P[:3]); nn=(b-a).cross(c-a).normalized(); Q=[Vector((-p[0],p[1],p[2])) for p in P]; ce=sum(Q,Vector())/len(Q); k=len(Q)
        T=[q.lerp(ce,.0)+nn*0 for q in Q]; U=[q.lerp(ce,.22)+nn*th for q in Q]; W=[q.lerp(ce,.22)-nn*th for q in Q]
        add([tuple(v) for v in T+U+W],[tuple(k+i for i in range(k)),tuple(2*k+i for i in range(k))[::-1]]+[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)]+[((i+1)%k,i,2*k+i,2*k+(i+1)%k) for i in range(k)],m)
    for s in(1,-1):
        le=lambda y:5.5+.70*y; te=lambda y:12.03-.25*y
        placa([(le(1.4),1.4*s,.10),(le(5.2),5.2*s,.10),(le(5.335)+.35,5.335*s,.10),(te(5.335),5.335*s,.10),(te(1.4),1.4*s,.10)],.085)
        placa([(11.9,1.15*s,.02),(13.75,3.43*s,.02),(14.75,3.43*s,.02),(15.7,2.35*s,.02),(15.1,1.05*s,.02)],.06)
        cy=math.sin(math.radians(25)); cz=math.cos(math.radians(25)); pv=lambda x,h:(x,(1.28+h*cy)*s,.62+h*cz)
        placa([pv(10.3,0),pv(12.75,2.75),pv(14.05,2.75),pv(14.35,1.5),pv(13.9,0)],.06)
        add([(-4.55,1.00*s,.42),(-4.95,1.66*s,.34),(-5.05,1.60*s,-.42),(-4.75,1.02*s,-.66)],[(0,1,2,3)],1)   # priza de aer
        placa([(4.45,.98*s,.16),(5.6,1.95*s,.14),(7.2,2.1*s,.14),(7.2,1.2*s,.14)],.05)
    me=D.meshes.new(n); me.from_pydata([((v[0]+7.85),v[1],v[2]) for v in V],[],F)
    for m in(mat,dark,glass,glow): me.materials.append(m)
    me.polygons.foreach_set("material_index",M); me.update(); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); me.polygons.foreach_set("use_smooth",[True]*len(me.polygons)); o=D.objects.new(n,me); bpy.context.scene.collection.objects.link(o)
    md=o.modifiers.new("n","EDGE_SPLIT"); md.split_angle=math.radians(32); return o
def mate():
    def pb(n,c,r,mt=0,e=None):
        m=D.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value=(*c,1); b.inputs["Roughness"].default_value=r; b.inputs["Metallic"].default_value=mt
        if e: b.inputs["Emission Color"].default_value=(*e[0],1); b.inputs["Emission Strength"].default_value=e[1]
        return m
    return pb("gri",(.105,.118,.135),.42,.25),pb("inchis",(.018,.020,.024),.5,.4),pb("geam",(.10,.055,.018),.08,.75),pb("jar",(.02,.01,.01),.6,0,((1,.30,.07),5.))
H3.P["m_jeturi_v"]=dict(n=150,wall=1,jv=1,cam=None)
H3.P["m_150_v"]=dict(n=129,arc=1,cam=lambda u:(mix((-78.9,23.55,1.55),(-79.25,23.35,1.38),ss(u)),(-81.72,23.84,.02),36))
E0=.0105   # 1 m de avion în unități de hartă
FORM=[(0,0,0),(-13.5,-9.2,-1.6),(-15,9.4,-1.2),(-29,.6,-3.4)]   # dispunerea (în lungul zborului, lateral, sus), în metri
_sc,_cd=H3.scena,H3.cadru
HD=math.radians(-101)   # direcția: spre sud, puțin spre vest (spre Havana)
def traseu(t): return Vector(X(-82.20,24.34,.36))+Vector((math.cos(HD),math.sin(HD),0))*(.115*t)
def scena(pn):
    sc,co,A=_sc(pn)
    if H3.P[pn].get("jv"):
        m=mate(); A["v"]=[(f35(f"f35_{k}",*m),None,k) for k in range(4)]
        l=D.lights.new("cheie","AREA"); l.energy=6.5; l.size=.5; l.use_shadow=False; l.color=(.66,.80,1); o=D.objects.new("cheie",l); sc.collection.objects.link(o); A["k"]=o
        l=D.lights.new("cald","AREA"); l.energy=1.1; l.size=.6; l.use_shadow=False; l.color=(1,.52,.20); o=D.objects.new("cald",l); sc.collection.objects.link(o); A["w"]=o
        col=D.collections.new('primesc'); [col.objects.link(v[0]) for v in A['v']]
        for o in(A['k'],A['w']): o.light_linking.receiver_collection=col
    return sc,co,A
def cadru(pn,sc,co,A,f):
    if pn!="m_jeturi_v": return _cd(pn,sc,co,A,f)
    t=(f-1)/30; u=(f-1)/(H3.P[pn]["n"]-1); p=traseu(t); fw=Vector((math.cos(HD),math.sin(HD),0)); sd=Vector((-fw.y,fw.x,0)); up=Vector((0,0,1))
    a=math.radians(float(os.environ.get("AZ0","20"))-15*ss(u)); d=(float(os.environ.get("DIST","72"))-8*ss(u))*E0; cen=p+fw*(-14*E0)
    co.location=cen-fw*(d*math.cos(a))+sd*(d*math.sin(a))+up*(d*float(os.environ.get("SUS",".40"))); tg=cen+fw*(float(os.environ.get("INAINTE","4"))*E0)+up*(float(os.environ.get("TU","7"))*E0)
    co.rotation_euler=(tg-co.location).to_track_quat("-Z","Y").to_euler(); co.data.lens=float(os.environ.get("LENS","40"))
    for o,dr,k in A["v"]:
        x,y,z=FORM[k]; w=lambda q:traseu(q)+fw*((x+.9*math.sin(.7*q+k*1.7))*E0)+sd*((y+.5*math.sin(.9*q+k*2.1))*E0)+up*((z+.45*math.sin(1.1*q+k*1.3))*E0)
        o.location=w(t); o.scale=(E0,)*3; o.rotation_euler=(math.radians(2.2*math.sin(.9*t+k*2.1)),math.radians(-1.5),HD)
    for n,off in(("k",-fw*.20+sd*.55+up*.75),("w",fw*.75-sd*.30-up*.06)): A[n].location=cen+off; A[n].rotation_euler=(cen-A[n].location).to_track_quat("-Z","Y").to_euler()
H3.scena,H3.cadru=scena,cadru
if __name__=="__main__": os.environ["SB_RES"]=os.environ.get("RES_V","1080x1920"); H3.main()
