"""Harta 3D a Cubei: relief real (ETOPO1/SRTM) și lumini de noapte (NASA Black Marble 2016), Cycles pe CPU.
PLAN=m_zbor FR=1-109 SB_RES=1920x1080 SB_SAMPLES=48 SB_OUT=/tmp/m3/ REL=r/relief python blender/harta3d.py
Scrie cadrele și <plan>.json cu poziția pe ecran a punctelor (etichetele se desenează în gfx.py). 1 unitate = 1 grad de latitudine."""
import bpy,json,math,os,sys,time,random
import numpy as np
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as w2c
D=bpy.data; REL=os.environ.get("REL","r/relief"); ST=int(os.environ.get("ST","2")); Q=math.cos(math.radians(23.6)); L0,B0=-82.,23.6
def X(lon,lat,z=0.): return Vector(((lon-L0)*Q,lat-B0,z))
def ss(t): t=max(0.,min(1.,t)); return t*t*(3-2*t)
def ss5(t): t=max(0.,min(1.,t)); return t*t*t*(t*(6*t-15)+10)
def mix(a,b,u): return tuple(p+(q-p)*u for p,q in zip(a,b))
HAV=(-82.345,23.137); KW=(-81.80,24.555); EX=6/111000   # relief exagerat de 6 ori
FOG=(.010,.020,.042)
# cam(u): (lon,lat,z) -> țintă (lon,lat,z), lentilă ; u = 0..1
P={
"m_port":  dict(n=142,cam=lambda u:(mix((-80.6,28.3,2.3),(-82.20,24.02,.42),ss5(u*.97+.03)),mix((-81.3,25.2,0),(-82.36,23.10,0),ss5(u*1.12)),mix((26,),(34,),u)[0])),
"m_150":   dict(n=129,arc=1,cam=lambda u:(mix((-79.35,24.15,1.02),(-79.65,23.45,.92),ss(u)),(-81.62,23.86,0),32)),
"m_zbor":  dict(n=112,jets=1,wall=1,cam=lambda u:(mix((-81.55,25.12,.62),(-81.95,24.78,.50),ss(u)),mix((-82.20,23.55,.04),(-82.28,23.35,.02),ss(u)),31)),
"m_impact":dict(n=132,rings=1,cam=lambda u:(mix((-82.05,23.82,.34),(-82.17,23.66,.27),ss(u)),mix((-82.36,23.09,0),(-82.35,23.11,0),u),36)),
"m_golful":dict(n=135,pig=1,cam=lambda u:(mix((-81.9,20.95,.95),(-81.45,21.35,.70),ss(u)),mix((-81.1,22.5,0),(-81.15,22.28,0),ss(u)),32)),
"m_final": dict(n=165,off=1,cam=lambda u:(mix((-82.1,24.35,.55),(-80.7,25.5,2.05),ss(u)),mix((-82.0,23.0,0),(-80.4,22.6,0),ss(u)),30)),
}
PUNCTE=dict(hav=(*HAV,0),kw=(*KW,0),mia=(-80.2,25.77,0),cub=(-79.9,22.2,0),fla=(-81.1,26.1,0),a150=(-81.9,23.17,0),b150=(-81.62,24.58,0),mid150=(-81.76,23.9,.30),pig=(-81.17,22.17,0),air=(-81.35,23.62,.10))
def node(nt,t,**k):
    n=nt.nodes.new(t)
    for a,b in k.items(): setattr(n,a,b)
    return n
def img(n,a,cs="sRGB"):
    h,w=a.shape[:2]; i=D.images.new(n,w,h,float_buffer=cs!="sRGB"); i.colorspace_settings.name=cs; b=np.ones((h,w,4),np.float32); b[...,:3]=a if a.ndim==3 else a[...,None]; i.pixels.foreach_set(b[::-1].ravel()); i.pack(); return i
def blur(a,r):
    k=np.exp(-.5*(np.arange(-3*r,3*r+1)/r)**2); k/=k.sum(); p=3*r
    for ax in(0,1): b=np.pad(a,[(p,p) if i==ax else (0,0) for i in range(a.ndim)],mode="edge"); a=np.apply_along_axis(lambda v:np.convolve(v,k,"valid"),ax,b)
    return a.astype(np.float32)
def lerp(x,xs,ys): return np.stack([np.interp(x,xs,[y[i] for y in ys]) for i in range(3)],-1).astype(np.float32)
def srgb(a): a=np.clip(a,0,1); return np.where(a<=.0031308,a*12.92,1.055*a**(1/2.4)-.055).astype(np.float32)
def date():
    h=np.load(REL+"/relief.npy").astype(np.float32); H,W=h.shape; lon=np.linspace(-86,-77.5,W); lat=np.linspace(27.4,20.4,H)
    z=(lat[:,None]<24.2)&(lat[:,None]>23.35)&(lon[None]>-80.7)&(lon[None]<-79.)&(h<60)&(h>0); h[z]=-8   # cusături false pe Cay Sal
    return h,lon,lat
def lumini():
    im=D.images.load(os.path.abspath(REL+"/lumini_VIIRS_Black_Marble.png")); w,hh=im.size; a=np.empty(w*hh*4,np.float32); im.pixels.foreach_get(a); a=a.reshape(hh,w,4)[::-1,:,:3]
    l=np.clip((a[...,0]*.7+a[...,1]*.3)-.13,0,1)/.87; return l**1.5
def culori(h,relh=None):
    """culoare de bază (liniar): uscat ocru stins, apă după adâncime"""
    hs=h if relh is None else relh
    sea=lerp(hs,[-4500,-1500,-300,-40,0],[(.0025,.007,.018),(.004,.013,.032),(.007,.026,.055),(.016,.075,.105),(.022,.095,.12)])
    land=lerp(h,[0,60,300,900,1500],[(.060,.066,.040),(.082,.080,.045),(.115,.098,.058),(.17,.14,.09),(.24,.21,.16)])
    return sea,land
def ceata(nt,sh,out,f0,f1,k=1.):
    """ceață după distanța până la cameră, ca marginea hărții să se piardă în noapte"""
    cd=node(nt,"ShaderNodeCameraData"); mr=node(nt,"ShaderNodeMapRange"); mr.interpolation_type="SMOOTHSTEP"; mr.inputs[1].default_value=f0; mr.inputs[2].default_value=f1; mr.inputs[4].default_value=k; nt.links.new(cd.outputs["View Distance"],mr.inputs[0])
    e=node(nt,"ShaderNodeEmission"); e.inputs[0].default_value=(*FOG,1); m=node(nt,"ShaderNodeMixShader"); nt.links.new(mr.outputs[0],m.inputs[0]); nt.links.new(sh,m.inputs[1]); nt.links.new(e.outputs[0],m.inputs[2]); nt.links.new(m.outputs[0],out.inputs[0])
def mat_harta(n,col,mask,lum,fog):
    m=D.materials.new(n); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); out=node(nt,"ShaderNodeOutputMaterial"); uv=node(nt,"ShaderNodeUVMap")
    def T(i,ip="Cubic"): t=node(nt,"ShaderNodeTexImage",image=i,interpolation=ip,extension="EXTEND"); nt.links.new(uv.outputs[0],t.inputs[0]); return t.outputs[0]
    b=node(nt,"ShaderNodeBsdfPrincipled"); nt.links.new(T(col),b.inputs["Base Color"]); mk=T(mask,"Linear")
    r=node(nt,"ShaderNodeMapRange"); nt.links.new(mk,r.inputs[0]); r.inputs[3].default_value=.30; r.inputs[4].default_value=.92; nt.links.new(r.outputs[0],b.inputs["Roughness"])
    # valuri mărunte doar pe apă
    g=node(nt,"ShaderNodeNewGeometry"); ns=node(nt,"ShaderNodeTexNoise"); ns.inputs["Scale"].default_value=75; ns.inputs["Detail"].default_value=6; ns.inputs["Roughness"].default_value=.62; nt.links.new(g.outputs["Position"],ns.inputs["Vector"])
    iv=node(nt,"ShaderNodeMath",operation="SUBTRACT"); iv.inputs[0].default_value=1; nt.links.new(mk,iv.inputs[1]); bp=node(nt,"ShaderNodeBump"); bp.inputs["Distance"].default_value=.0007; nt.links.new(iv.outputs[0],bp.inputs["Strength"]); nt.links.new(ns.outputs[0],bp.inputs["Height"]); nt.links.new(bp.outputs[0],b.inputs["Normal"])
    lt=node(nt,"ShaderNodeSeparateColor"); nt.links.new(T(lum),lt.inputs[0]); v=node(nt,"ShaderNodeValue"); v.name="CUBA"; v.outputs[0].default_value=1
    a=node(nt,"ShaderNodeMath",operation="MULTIPLY"); nt.links.new(lt.outputs[0],a.inputs[0]); nt.links.new(v.outputs[0],a.inputs[1]); s=node(nt,"ShaderNodeMath",operation="ADD"); nt.links.new(a.outputs[0],s.inputs[0]); nt.links.new(lt.outputs[1],s.inputs[1])
    e=node(nt,"ShaderNodeEmission"); e.inputs[0].default_value=(1,.47,.13,1); nt.links.new(s.outputs[0],e.inputs[1]); ad=node(nt,"ShaderNodeAddShader"); nt.links.new(b.outputs[0],ad.inputs[0]); nt.links.new(e.outputs[0],ad.inputs[1]); ceata(nt,ad.outputs[0],out,*fog); return m
def grila(n,h,l0,l1,b0,b1,mat,st=1,zo=0.,gol=None):
    z=np.maximum(h[::st,::st],0)*EX+zo; H,W=z.shape; lo=np.linspace(l0,l1,W); la=np.linspace(b1,b0,H); V=np.empty((H*W,3),np.float32); V[:,0]=np.tile((lo-L0)*Q,H); V[:,1]=np.repeat(la-B0,W); V[:,2]=z.ravel()
    i=np.arange(H*W).reshape(H,W); F=np.stack([i[1:,:-1],i[1:,1:],i[:-1,1:],i[:-1,:-1]],-1).reshape(-1,4)
    if gol: g0,g1,c0,c1=gol; X_,Y_=np.meshgrid((lo[1:]+lo[:-1])/2,(la[1:]+la[:-1])/2); F=F[~((X_>g0)&(X_<g1)&(Y_>c0)&(Y_<c1)).ravel()]
    me=D.meshes.new(n); me.vertices.add(len(V)); me.vertices.foreach_set("co",V.ravel()); me.loops.add(F.size); me.loops.foreach_set("vertex_index",F.ravel().astype(np.int32)); me.polygons.add(len(F)); me.polygons.foreach_set("loop_start",np.arange(0,F.size,4,dtype=np.int32)); me.polygons.foreach_set("use_smooth",np.ones(len(F),bool)); me.update(calc_edges=True)
    u=me.uv_layers.new(name="UVMap"); vi=F.ravel(); uv=np.stack([(vi%W)/(W-1),1-(vi//W)/(H-1)],-1).astype(np.float32); u.data.foreach_set("uv",uv.ravel()); me.materials.append(mat); o=D.objects.new(n,me); bpy.context.scene.collection.objects.link(o); return o
def emis(n,c,s,alpha=None):
    m=D.materials.new(n); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); o=node(nt,"ShaderNodeOutputMaterial"); e=node(nt,"ShaderNodeEmission"); e.inputs[0].default_value=(*c,1); e.inputs[1].default_value=s
    if alpha is None: nt.links.new(e.outputs[0],o.inputs[0]); return m
    t=node(nt,"ShaderNodeBsdfTransparent"); x=node(nt,"ShaderNodeMixShader"); nt.links.new(t.outputs[0],x.inputs[1]); nt.links.new(e.outputs[0],x.inputs[2]); nt.links.new(x.outputs[0],o.inputs[0])
    if alpha=="uv": uv=node(nt,"ShaderNodeUVMap"); sp=node(nt,"ShaderNodeSeparateXYZ"); nt.links.new(uv.outputs[0],sp.inputs[0]); pw=node(nt,"ShaderNodeMath",operation="POWER"); pw.inputs[1].default_value=2.; nt.links.new(sp.outputs[1],pw.inputs[0]); ml=node(nt,"ShaderNodeMath",operation="MULTIPLY"); ml.inputs[1].default_value=.20; nt.links.new(pw.outputs[0],ml.inputs[0]); nt.links.new(ml.outputs[0],x.inputs[0])
    else: v=node(nt,"ShaderNodeValue"); v.name="A"; v.outputs[0].default_value=alpha; nt.links.new(v.outputs[0],x.inputs[0])
    return m
def curba(n,pts,r,m):
    c=D.curves.new(n,"CURVE"); c.dimensions="3D"; c.bevel_depth=r; c.bevel_resolution=2; s=c.splines.new("POLY"); s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts): p.co=(*q,1)
    c.materials.append(m); o=D.objects.new(n,c); bpy.context.scene.collection.objects.link(o); return o
def plasa(n,V,F,m,smooth=False):
    me=D.meshes.new(n); me.from_pydata([tuple(v) for v in V],[],F); me.materials.append(m); me.polygons.foreach_set("use_smooth",[smooth]*len(me.polygons)); me.update(); o=D.objects.new(n,me); bpy.context.scene.collection.objects.link(o); return o
def avion(n,m):
    """siluetă de avion invizibil, schematică (fără însemne), nasul spre +x, lungime 1"""
    V=[(.5,0,.0),(.30,.055,.02),(.30,-.055,.02),(.30,0,.075),(.05,.10,.02),(.05,-.10,.02),(.05,0,.095),(-.42,.09,.02),(-.42,-.09,.02),(-.42,0,.07),(.12,.10,.02),(-.12,.36,.02),(-.21,.36,.02),(-.22,.09,.02),(.12,-.10,.02),(-.12,-.36,.02),(-.21,-.36,.02),(-.22,-.09,.02),(-.30,.09,.02),(-.44,.24,.02),(-.51,.24,.02),(-.46,.08,.02),(-.30,-.09,.02),(-.44,-.24,.02),(-.51,-.24,.02),(-.46,-.08,.02),(-.20,.07,.06),(-.36,.07,.06),(-.45,.15,.20),(-.36,.15,.20),(-.20,-.07,.06),(-.36,-.07,.06),(-.45,-.15,.20),(-.36,-.15,.20),(.30,0,-.02),(.05,0,-.035),(-.42,0,-.02)]
    F=[(0,1,3),(0,3,2),(1,4,6,3),(2,3,6,5),(4,7,9,6),(5,6,9,8),(7,8,9),(0,34,1),(0,2,34),(1,34,35,4),(2,5,35,34),(4,35,36,7),(5,8,36,35),(7,36,8),(10,11,12,13),(17,16,15,14),(18,19,20,21),(25,24,23,22),(26,27,28,29),(33,32,31,30)]
    return plasa(n,V,F,m)
def frontiera(h,lon,lat):
    """limita de 12 mile marine (0,2 grade) în nordul Cubei, din linia reală a coastei"""
    L=(h>0)&(lat[:,None]<23.6); top=np.array([lat[np.argmax(L[:,j])] if L[:,j].any() else np.nan for j in range(len(lon))]); R=[]
    for l in np.linspace(-85.3,-79.6,230):
        dx=(lon-l)*Q; k=(np.abs(dx)<.2)&~np.isnan(top); R.append((l,np.max(top[k]+np.sqrt(.04-dx[k]**2))) if k.any() else None)
    R=[r for r in R if r]; y=np.convolve(np.pad([r[1] for r in R],6,mode="edge"),np.ones(13)/13,"valid"); return [(r[0],b) for r,b in zip(R,y)]
def scena(pn):
    S=P[pn]; bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; h,lon,lat=date(); sea,land=culori(h); mk=blur((h>0).astype(np.float32),1)[...,None]; col=sea*(1-mk)+land*mk
    lm=lumini(); cb=((lat[:,None]<23.75)&(lon[None]<-77.4)&~((lat[:,None]>22.9)&(lon[None]>-79.3))).astype(np.float32); hl=blur(lm,7); E=.95*lm+.30*hl; la=np.stack([E*cb,E*(1-cb),0*E],-1)
    fog=dict(m_port=(2.2,6.6),m_final=(3.,8.)).get(pn,(1.6,5.6))
    m=mat_harta("harta",img("col",srgb(col)),img("mask",mk[...,0],"Non-Color"),img("lum",la.astype(np.float32),"Non-Color"),fog)
    gol=(-83.1,-81.6,22.7,23.5) if pn in("m_port","m_zbor","m_impact") else None
    grila("harta",h,-86,-77.5,20.4,27.4,m,ST,gol=(gol[0]+.012,gol[1]-.012,gol[2]+.012,gol[3]-.012) if gol else None)
    if gol:   # Havana la rezoluție mai mare
        g=np.load(REL+"/havana.npy").astype(np.float32); Hh,Wh=g.shape; yi=np.interp(np.linspace(23.5,22.7,Hh),lat[::-1],np.arange(len(lat))[::-1]); xi=np.interp(np.linspace(-83.1,-81.6,Wh),lon,np.arange(len(lon)))
        def rs(a): i=np.clip(yi.astype(int),0,a.shape[0]-2); j=np.clip(xi.astype(int),0,a.shape[1]-2); f=(yi-i)[:,None]; t=(xi-j)[None]; f=f[...,None] if a.ndim==3 else f; t=t[...,None] if a.ndim==3 else t; return a[i][:,j]*(1-f)*(1-t)+a[i+1][:,j]*f*(1-t)+a[i][:,j+1]*(1-f)*t+a[i+1][:,j+1]*f*t
        s2,l2=culori(g,np.minimum(rs(h),-1)); k2=blur((g>0).astype(np.float32),1)[...,None]; c2=s2*(1-k2)+l2*k2; ll=rs(lm); e2=(.95*ll+.30*rs(hl))
        rg=np.random.default_rng(4); gr=np.zeros((Hh,Wh),np.float32); n=52000; yy=rg.integers(2,Hh-2,n); xx=rg.integers(2,Wh-2,n); ok=rg.random(n)<ll[yy,xx]*1.1; gr[yy[ok],xx[ok]]=1; gr=blur(gr,1)*9   # puncte de lumină după densitatea reală
        e2=np.where(g>0,e2*.55+.32*gr*np.sqrt(ll),e2*.22).astype(np.float32); m2=mat_harta("havana",img("col2",srgb(c2)),img("mask2",k2[...,0].astype(np.float32),"Non-Color"),img("lum2",np.stack([e2,0*e2,0*e2],-1).astype(np.float32),"Non-Color"),fog)
        grila("havana",g,-83.1,-81.6,22.7,23.5,m2,ST+1,zo=.00012)
    # marea din jur
    mp=D.materials.new("mare"); mp.use_nodes=True; nt=mp.node_tree; nt.nodes.clear(); o=node(nt,"ShaderNodeOutputMaterial"); b=node(nt,"ShaderNodeBsdfPrincipled"); b.inputs["Base Color"].default_value=(.004,.013,.032,1); b.inputs["Roughness"].default_value=.3; ceata(nt,b.outputs[0],o,*fog); plasa("mare",[(-30,-30,-.004),(30,-30,-.004),(30,30,-.004),(-30,30,-.004)],[(0,1,2,3)],mp)
    # lumină: lună + cer
    lu=D.lights.new("luna","SUN"); lu.energy=2.3; lu.angle=.02; lu.color=(.62,.76,1); lo=D.objects.new("luna",lu); lo.rotation_euler=(math.radians(58),0,math.radians(150)); sc.collection.objects.link(lo)
    w=D.worlds.new("w"); sc.world=w; w.use_nodes=True; nt=w.node_tree; nt.nodes.clear(); bg=node(nt,"ShaderNodeBackground"); wo=node(nt,"ShaderNodeOutputWorld"); tc=node(nt,"ShaderNodeTexCoord"); sp=node(nt,"ShaderNodeSeparateXYZ"); r=node(nt,"ShaderNodeValToRGB"); nt.links.new(tc.outputs["Generated"],sp.inputs[0]); nt.links.new(sp.outputs[2],r.inputs[0]); r.color_ramp.elements[0].color=(*FOG,1); r.color_ramp.elements[0].position=.0; r.color_ramp.elements[1].color=(.002,.005,.014,1); r.color_ramp.elements[1].position=.35; nt.links.new(r.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=1; nt.links.new(bg.outputs[0],wo.inputs[0])
    OR=(1.,.33,.06); RO=(1.,.05,.035); A={}
    if S.get("wall"):
        fr=frontiera(h,lon,lat); mw=emis("perete",RO,.9,"uv"); V=[]; [V.extend((X(l,b,.001),X(l,b,.17))) for l,b in fr]; F=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(len(fr)-1)]; o=plasa("perete",V,F,mw); u=o.data.uv_layers.new(name="UVMap")
        for p in o.data.polygons:
            for li in p.loop_indices: u.data[li].uv=(0,1-(o.data.loops[li].vertex_index%2))
        curba("linie",[X(l,b,.003) for l,b in fr],.0022,emis("linie",RO,1.5)); PUNCTE["air"]=(-81.2,[b for l,b in fr if l<-81.2][-1],.12)
    if S.get("jets"):
        mj=D.materials.new("avion"); mj.use_nodes=True; b=mj.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value=(.17,.19,.22,1); b.inputs["Roughness"].default_value=.42; b.inputs["Emission Color"].default_value=(.5,.62,.8,1); b.inputs["Emission Strength"].default_value=.10
        A["j"]=[(avion(f"av{k}",mj),curba(f"dr{k}",[(0,0,0)]*24,.0009,emis(f"dr{k}",(.5,.7,.9),1.1,.45)),k) for k in range(4)]
        A["b"]=[(curba(f"bm{k}",[(0,0,0)]*30,.0016,emis(f"bm{k}",OR,6.,.8)),plasa(f"bp{k}",[(.008,0,0),(-.008,0,0),(0,.008,0),(0,-.008,0),(0,0,.008),(0,0,-.008)],[(0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)],emis(f"bp{k}",(1,.62,.25),14.)),k) for k in range(8)]
    if S.get("arc"): A["a"]=curba("arc",[(0,0,0)]*60,.0075,emis("arc",OR,1.5)); [plasa(f"cap{i}",[X(*q,0)+Vector((.03*math.cos(k*math.pi/16),.03*math.sin(k*math.pi/16),.006)) for k in range(32)],[tuple(range(32))],emis(f"cap{i}",OR,2.)) for i,q in enumerate(((-81.9,23.17),(-81.62,24.58)))]
    if S.get("rings") or S.get("pig"):
        A["r"]=[]
        for i in range(4): o=curba(f"inel{i}",[Vector((math.cos(k*math.pi/48),math.sin(k*math.pi/48),0)) for k in range(97)],.02,emis(f"inel{i}",RO if S.get("rings") else OR,1.5,1.)); A["r"].append(o)
        A["q"]=HAV if S.get("rings") else (-81.17,22.17)
        if S.get("rings"): l=D.lights.new("fulger","POINT"); l.energy=0; l.color=(1,.55,.25); l.shadow_soft_size=.01; o=D.objects.new("fulger",l); o.location=X(*HAV,.03); sc.collection.objects.link(o); A["f"]=l
    c=D.cameras.new("c"); co=D.objects.new("c",c); sc.collection.objects.link(co); sc.camera=co; c.clip_start=.001; c.clip_end=100; return sc,co,A
def pune(cv,pts):
    for p,q in zip(cv.data.splines[0].points,pts): p.co=(*q,1)
def cadru(pn,sc,co,A,f):
    S=P[pn]; n=S["n"]; t=(f-1)/30; u=(f-1)/(n-1); (cx,tx,le)=S["cam"](u); co.location=X(*cx); co.rotation_euler=(X(*tx)-co.location).to_track_quat("-Z","Y").to_euler(); co.data.lens=le
    if "j" in A:
        for o,dr,k in A["j"]:
            r=k//2; s=k%2; g=lambda q:X(-82.75+.235*q+.13*s-.20*r,24.02+.17*s-.035*r,.215+.012*s); p=g(t); o.location=p; o.scale=(.135,)*3; o.rotation_euler=(0,0,0); pune(dr,[g(t-.085*i)+Vector((-.066,0,.006)) for i in range(24)])
        for o,pt,k in A["b"]:
            q=k//2; r=q//2; s=q%2; t0=.72+.13*q+.07*(k%2); T=1.75; a=X(-82.75+.235*t0+.13*s-.20*r,24.02+.17*s-.035*r,.205); b=X(HAV[0]+.012*(k%4-1.5),HAV[1]+.006*(k%2),.004)
            def pz(v): v=max(0.,min(1.,v)); return a.lerp(b,v)+Vector((.03*(k-3.5)/3.5*math.sin(math.pi*v),0,-.02*math.sin(math.pi*v)))
            v=(t-t0)/T; hid=v<=0; o.hide_render=pt.hide_render=hid
            if not hid: pune(o,[pz(v-.17*i/29) for i in range(30)]); pt.location=pz(v)
    if "a" in A:
        v=ss((t-.7)/1.2); a,b=X(-81.9,23.17,.006),X(-81.62,24.58,.006); pune(A["a"],[a.lerp(b,v*i/59)+Vector((0,0,.26*math.sin(math.pi*v*i/59))) for i in range(60)])
    if "r" in A:
        q0=S.get("q0",float(os.environ.get("Q0","2.05")) if S.get("rings") else .5); tk=t-q0
        for i,o in enumerate(A["r"]):
            v=tk*.62-i*.26; w=(v%1. if S.get("pig") else v); on=0<v and w<1; o.hide_render=not on
            if on: R=.012+(.34 if S.get("rings") else .30)*w; o.scale=(R,R,1); o.location=X(*A["q"],.006); o.data.bevel_depth=.0032/1; o.active_material.node_tree.nodes["A"].outputs[0].default_value=(1-w)**1.3
        if "f" in A: A["f"].energy=0 if tk<0 else .055*sum(math.exp(-max(0,tk-d)*7) for d in(0,.16,.34,.5) if tk>=d)
    if S.get("off"):
        for m in D.materials:
            if m.use_nodes and "CUBA" in m.node_tree.nodes: m.node_tree.nodes["CUBA"].outputs[0].default_value=1.4*(.02+.98*(1-ss((t-.6)/2.6)))
def main():
    pn=os.environ["PLAN"]; fr=os.environ.get("FR","1"); a,b=(int(v) for v in(fr.split("-") if "-" in fr else (fr,fr))); W,H=(int(v) for v in os.environ.get("SB_RES","1920x1080").split("x")); out=os.environ.get("SB_OUT","/tmp/m3/"); os.makedirs(out,exist_ok=True); t0=time.time()
    sc,co,A=scena(pn); r=sc.render; r.engine="CYCLES"; y=sc.cycles; y.device="CPU"; y.samples=int(os.environ.get("SB_SAMPLES","48")); y.use_adaptive_sampling=True; y.adaptive_threshold=.02; y.use_denoising=True; y.denoiser="OPENIMAGEDENOISE"; y.max_bounces=4; y.transparent_max_bounces=12; y.sample_clamp_indirect=3; r.use_persistent_data=True; r.resolution_x,r.resolution_y=W,H; r.fps=30; r.image_settings.file_format="JPEG"; r.image_settings.quality=95; sc.view_settings.view_transform="AgX"; sc.view_settings.look="AgX - Medium High Contrast"; sc.view_settings.exposure=.55
    print("scena",round(time.time()-t0,1),flush=True)
    if os.environ.get("DOARJSON") or a==1:
        J={}
        for f in range(1,P[pn]["n"]+1):
            cadru(pn,sc,co,A,f); bpy.context.view_layer.update(); J[f]={k:[round(v,4) for v in w2c(sc,co,X(*q))] for k,q in PUNCTE.items()}
            if "j" in A: J[f]["jet"]=[round(v,4) for v in w2c(sc,co,A["j"][1][0].location)]
        json.dump(J,open(out+pn+".json","w"))
    for f in range(a,b+1,int(os.environ.get("PAS","1"))):
        cadru(pn,sc,co,A,f); r.filepath=f"{out}{pn}_{f:04d}.jpg"; bpy.ops.render.render(write_still=True); print("cadru",f,round(time.time()-t0,1),flush=True)
if __name__=="__main__": main()
