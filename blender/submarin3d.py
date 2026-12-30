"""Submarinul B-59 (proiect 641), sub apă, 27 octombrie 1962. PLAN=m_sub (coboară, marea se închide deasupra) | m_sub_semnal (încărcăturile de semnalizare) | m_sub_urca (iese la suprafață)
Cote: 91,3 x 7,5 m, pescaj ~5 m. Profilul citit punct cu punct din „Foxtrot class SS.svg” (Wikimedia Commons, folosit doar pentru cote): 1437 px = 91,3 m, x=0 la pupă."""
import bpy,math,os,sys,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import maine as K
from mathutils import Vector as V, noise
D=bpy.data; NUME=os.environ.get("PLAN","m_sub"); VERT=NUME.endswith("_v"); PLAN=NUME[:-2] if VERT else NUME; S=1437/91.3; X=lambda p:(p-720)/S; Z=lambda p:(298-p)/S
ss=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x))); mix=lambda a,b,t:tuple(p+(q-p)*t for p,q in zip(a,b))
PUNTE=[(2,305),(10,293),(80,284),(270,270),(520,266),(740,264),(935,262),(1150,257),(1350,254),(1400,254),(1425,258),(1438,268)]
CHILA=[(2,368),(20,376),(60,378),(1385,378),(1398,372),(1407,356),(1408,322),(1413,300),(1430,282),(1438,270)]
LAT=[(2,.10),(60,.55),(150,1.4),(300,2.6),(450,3.4),(600,3.75),(900,3.75),(1050,3.6),(1200,2.9),(1320,1.85),(1390,.95),(1425,.45),(1438,.12)]
SEC=[(0,.10),(.03,.30),(.12,.58),(.26,.88),(.40,.99),(.52,1.),(.64,.96),(.75,.80),(.84,.58),(.90,.47),(.96,.42),(1,.36)]
def it(T,x):
    for (a,p),(b,q) in zip(T,T[1:]):
        if a<=x<=b: return p+(q-p)*(x-a)/(b-a)
    return T[0][1] if x<T[0][0] else T[-1][1]
def nod(nt,k,**a):
    n=nt.nodes.new(k)
    for i,j in a.items(): setattr(n,i,j)
    return n
def mats():
    K.mats(); K.mat("cauciucat",(.022,.024,.027),.55); K.mat("carena",(.085,.022,.014),.7); K.mat("alb3",(.55,.55,.5),.6); K.mat("bronz",(.45,.28,.10),.3,.9); K.mat("gol",(.003,.003,.004),.9); K.mat("inox",(.35,.36,.37),.3,.8)
    m=K.M["cauciucat"]; nt=m.node_tree; b=next(n for n in nt.nodes if n.type=="BSDF_PRINCIPLED"); g=nod(nt,"ShaderNodeNewGeometry"); n=nod(nt,"ShaderNodeTexNoise"); n.inputs["Scale"].default_value=1.4; n.inputs["Detail"].default_value=9; nt.links.new(g.outputs["Position"],n.inputs["Vector"]); r=nod(nt,"ShaderNodeValToRGB"); r.color_ramp.elements[0].position=.35; r.color_ramp.elements[1].position=.72; r.color_ramp.elements[0].color=(.017,.019,.021,1); r.color_ramp.elements[1].color=(.05,.053,.052,1); nt.links.new(n.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],b.inputs["Base Color"])
def corp():
    e=D.objects.new("b59",None); bpy.context.scene.collection.objects.link(e); K.ROOT=e; v=[];f=[]; n=150; m=len(SEC); xs=[2+1436*(.5-.5*math.cos(math.pi*i/n)) for i in range(n+1)]
    for x in xs:
        zt,zb,w=Z(it(PUNTE,x)),Z(it(CHILA,x)),it(LAT,x)
        for s in(1,-1): v+=[(X(x),s*w*q,zb+(zt-zb)*h) for h,q in SEC]
    for i in range(n):
        for s in range(2):
            for j in range(m-1): a=i*2*m+s*m+j; q=(a,a+1,a+2*m+1,a+2*m); f.append(q if s else q[::-1])
        a=i*2*m; f+=[(a+m-1,a+2*m-1,a+4*m-1,a+3*m-1),(a,a+2*m,a+3*m,a+m)]
    o=K.add("corp",v,f,"cauciucat",True); o.data.materials.append(K.M["carena"])
    for p in o.data.polygons: p.material_index=1 if p.center.z<Z(331) else 0
    o.data.update()
    def sail(pts,w,nume="chiosc"):   # profil lateral extrudat, cu muchiile din față și din spate rotunjite
        xs=[p[0] for p in pts]; x0,x1=min(xs),max(xs); v=[];f=[]; N=30; top=lambda x:max(p for p in [Z(it(TS,x))])
        for i in range(N+1):
            u=.5-.5*math.cos(math.pi*i/N); x=x0+(x1-x0)*u
            for k in range(7): h=k/6; zz=Z(266)+(top(x)-Z(266))*h; ww=w*(1-abs(2*u-1)**3.2)**.5*(1-.16*h)+.02; v+=[(X(x),ww,zz),(X(x),-ww,zz)]
        for i in range(N):
            for k in range(6): a=i*14+2*k; f+=[(a,a+2,a+16,a+14),(a+1,a+15,a+17,a+3)]
            a=i*14+12; f.append((a,a+1,a+15,a+14))
        return K.add(nume,v,f,"cauciucat",True)
    TS=[(738,262),(765,182),(770,178),(815,178),(820,190),(925,192),(933,198),(937,212)]; sail([(738,0),(937,0)],1.35)
    for s in(-1,1):   # hublourile punții de comandă și fantele
        for k in range(4): o=K.box("hub",X(902+k*8),X(907+k*8),s*1.02-.35+.02*k,s*1.02+.02,Z(213),Z(205),"gol")
        for grp in((235,274),(294,341),(346,369),(418,468),(506,533),(584,624),(635,707),(792,900),(975,1020),(1037,1118),(1145,1217)):
            x=grp[0]
            while x<grp[1]:
                if x>740 and x<935: x+=9; continue
                zc=Z(280); zt,zb,w=Z(it(PUNTE,x)),Z(it(CHILA,x)),it(LAT,x); h=(zc-zb)/(zt-zb); y=w*it(SEC,h); K.box("fanta",X(x),X(x+6),s*y-.10,s*y+.03,zc-.2,zc+.2,"gol"); x+=9.5
        for x0,x1,z0,z1 in((1350,1392,346,374),(140,215,336,350)): pass
        # cârmele de adâncime: prova (pliate la 1240) și pupa
        K.prism("plan_prova",[(X(1222),s*it(LAT,1230)*.75),(X(1272),s*it(LAT,1272)*.75),(X(1262),s*(it(LAT,1262)+2.1)),(X(1232),s*(it(LAT,1232)+2.1))],Z(279),Z(274),"cauciucat")
        K.prism("plan_pupa",[(X(18),s*.2),(X(110),s*.8),(X(92),s*2.9),(X(30),s*2.9)],Z(338),Z(332),"carena")
        K.tube("ax",(X(215),s*1.75,Z(343)),(X(118),s*1.95,Z(345)),.26,"carena",.14,16)
    K.prism("carma",[(X(4),-.14),(X(50),-.2),(X(50),.2),(X(4),.14)],Z(370),Z(332),"carena")
    K.lathe("sonar",X(1366),0,[(1.05,Z(256)),(1.05,Z(238)),(.95,Z(234)),(0,Z(233))],"alb3",28,1.,.6); K.lathe("sonar2",X(1377),0,[(.32,Z(234)),(.28,Z(222)),(0,Z(220))],"alb3",18)
    for x,zt,q in((811,100,.05),(825,125,.09),(843,122,.16),(857,135,.24),(866,142,.12),(878,120,.05),(896,117,.05)): K.tube("catarg",(X(x),0,Z(192)),(X(x),0,Z(zt)),q,"inox",q*.8,14)
    K.tube("antena",(X(760),.9,Z(262)),(X(760),.9,Z(98)),.12,"inox",.05,12)
    for a,b in(((760,.9,110),(1400,0,254)),((760,-.9,110),(30,0,290))): K.tube("fir",(X(a[0]),a[1],Z(a[2])),(X(b[0]),b[1],Z(b[2])),.02,"inox",n=5)
    E=[]
    for x,y,z,q in((62,0,350,1.0),(117,1.95,345,.92),(117,-1.95,345,.92)):
        g=D.objects.new("elice",None); bpy.context.scene.collection.objects.link(g); g.parent=e; g.location=(X(x),y,Z(z)); K.ROOT=g; K.tube("but",(-.35,0,0),(.3,0,0),.09,"bronz",.2,16); E.append(g)
        for k in range(6 if y==0 else 6):
            a=k*math.pi/3; v=[]; c=5
            for i in range(c+1):
                r=.12+(q-.12)*i/c; w=.30*math.sin(math.pi*(i/c*.8+.2))+.03; tw=1.0-.65*i/c; da=.22*(i/c)**2
                for s in(-1,1): u=s*w; an=a+da+u*math.cos(tw)/max(r,.25); v.append((u*math.sin(tw),r*math.cos(an),r*math.sin(an)))
            K.add("pala",v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(c)],"bronz",True)
        K.ROOT=e
    K.ROOT=None; return e,E
def suprafata():
    """marea văzută de dedesubt: luminoasă în dreptul soarelui, cu valuri care se mișcă"""
    m=D.materials.new("supr"); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); o=nod(nt,"ShaderNodeOutputMaterial"); em=nod(nt,"ShaderNodeEmission"); g=nod(nt,"ShaderNodeNewGeometry"); h=None
    for i,(sc,am) in enumerate(((.05,1.),(.17,.55),(.6,.22))):
        n=nod(nt,"ShaderNodeTexNoise",noise_dimensions="4D"); n.name=f"v{i}"; n.inputs["Scale"].default_value=sc; n.inputs["Detail"].default_value=4; n.inputs["Distortion"].default_value=.7; nt.links.new(g.outputs["Position"],n.inputs["Vector"]); q=nod(nt,"ShaderNodeMath",operation="MULTIPLY_ADD"); q.inputs[1].default_value=am; nt.links.new(n.outputs[0],q.inputs[0])
        if h: nt.links.new(h.outputs[0],q.inputs[2])
        else: q.inputs[2].default_value=0
        h=q
    ln=nod(nt,"ShaderNodeVectorMath",operation="DISTANCE"); ln.inputs[1].default_value=(20,60,0); nt.links.new(g.outputs["Position"],ln.inputs[0]); fo=nod(nt,"ShaderNodeMapRange",interpolation_type="SMOOTHERSTEP"); fo.inputs[1].default_value=8; fo.inputs[2].default_value=95; fo.inputs[3].default_value=1; fo.inputs[4].default_value=.012; nt.links.new(ln.outputs["Value"],fo.inputs[0])
    r=nod(nt,"ShaderNodeMapRange",interpolation_type="SMOOTHSTEP"); r.inputs[1].default_value=.72; r.inputs[2].default_value=1.12; r.inputs[3].default_value=.10; r.inputs[4].default_value=1.; nt.links.new(h.outputs[0],r.inputs[0]); mu=nod(nt,"ShaderNodeMath",operation="MULTIPLY"); nt.links.new(r.outputs[0],mu.inputs[0]); nt.links.new(fo.outputs[0],mu.inputs[1]); k=nod(nt,"ShaderNodeMath",operation="MULTIPLY"); k.inputs[1].default_value=2.6; nt.links.new(mu.outputs[0],k.inputs[0]); nt.links.new(k.outputs[0],em.inputs[1]); em.inputs[0].default_value=(.42,.85,.95,1); nt.links.new(em.outputs[0],o.inputs[0])
    me=D.meshes.new("supr"); q=600; me.from_pydata([(-q,-q,0),(q,-q,0),(q,q,0),(-q,q,0)],[],[(0,1,2,3)]); me.materials.append(m); ob=D.objects.new("supr",me); ob.visible_shadow=False; bpy.context.scene.collection.objects.link(ob); return m
def apa(dens=.011):
    m=D.materials.new("vol"); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); o=nod(nt,"ShaderNodeOutputMaterial"); s=nod(nt,"ShaderNodeVolumeScatter"); s.inputs["Color"].default_value=(.10,.42,.52,1); s.inputs["Density"].default_value=dens; s.inputs["Anisotropy"].default_value=.55; a=nod(nt,"ShaderNodeVolumeAbsorption"); a.inputs["Color"].default_value=(.05,.45,.6,1); a.inputs["Density"].default_value=.010; q=nod(nt,"ShaderNodeAddShader"); nt.links.new(s.outputs[0],q.inputs[0]); nt.links.new(a.outputs[0],q.inputs[1]); nt.links.new(q.outputs[0],o.inputs["Volume"])
    bpy.ops.mesh.primitive_cube_add(size=1,location=(0,0,-75.05)); b=bpy.context.object; b.scale=(420,420,150); b.data.materials.append(m); return m
def raze():
    """grila de umbre de sub soare: din ea ies fasciculele de lumină"""
    m=D.materials.new("gobo"); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); o=nod(nt,"ShaderNodeOutputMaterial"); t=nod(nt,"ShaderNodeBsdfTransparent"); g=nod(nt,"ShaderNodeNewGeometry"); n=nod(nt,"ShaderNodeTexNoise",noise_dimensions="4D"); n.name="G"; n.inputs["Scale"].default_value=.13; n.inputs["Detail"].default_value=3; nt.links.new(g.outputs["Position"],n.inputs["Vector"]); r=nod(nt,"ShaderNodeMapRange",interpolation_type="SMOOTHSTEP"); r.inputs[1].default_value=.50; r.inputs[2].default_value=.62; r.inputs[3].default_value=.02; nt.links.new(n.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],t.inputs[0]); nt.links.new(t.outputs[0],o.inputs[0])
    me=D.meshes.new("gobo"); q=400; me.from_pydata([(-q,-q,3),(q,-q,3),(q,q,3),(-q,q,3)],[],[(0,1,2,3)]); me.materials.append(m); ob=D.objects.new("gobo",me); ob.visible_camera=False; bpy.context.scene.collection.objects.link(ob)
    l=D.lights.new("soare","SUN"); l.energy=9; l.color=(.75,.97,1); l.angle=.01; o=D.objects.new("soare",l); o.rotation_euler=V((.28,.42,.86)).to_track_quat("Z","Y").to_euler(); bpy.context.scene.collection.objects.link(o); return m
def bule(n,centru,imprast,rmin,rmax,seed):
    r=random.Random(seed); m=D.materials.get("bula") or D.materials.new("bula")
    if not m.use_nodes or "Emission" not in m.node_tree.nodes: m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); o=nod(nt,"ShaderNodeOutputMaterial"); e=nod(nt,"ShaderNodeEmission"); e.inputs[0].default_value=(.5,.9,1,1); e.inputs[1].default_value=1.6; f=nod(nt,"ShaderNodeFresnel"); f.inputs[0].default_value=1.9; mx=nod(nt,"ShaderNodeMixShader"); t=nod(nt,"ShaderNodeBsdfTransparent"); nt.links.new(f.outputs[0],mx.inputs[0]); nt.links.new(t.outputs[0],mx.inputs[1]); nt.links.new(e.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],o.inputs[0])
    if "bula" not in D.meshes: bpy.ops.mesh.primitive_uv_sphere_add(segments=12,ring_count=8); q=bpy.context.object; q.data.name="bula"; q.data.materials.append(m); [setattr(p,"use_smooth",True) for p in q.data.polygons]; D.objects.remove(q)
    L=[]
    for i in range(n): o=D.objects.new("b",D.meshes["bula"]); bpy.context.scene.collection.objects.link(o); L.append((o,V(centru)+V((r.gauss(0,imprast[0]),r.gauss(0,imprast[1]),r.gauss(0,imprast[2]))),r.uniform(rmin,rmax),r.uniform(.8,1.7),r.uniform(0,6.28)))
    return L
def main():
    fr=os.environ.get("FR","1"); a,b=(int(v) for v in(fr.split("-") if "-" in fr else(fr,fr))); W,H=(int(v) for v in os.environ.get("SB_RES","1920x1080").split("x")); out=os.environ.get("SB_OUT","/tmp/m3/"); os.makedirs(out,exist_ok=True)
    if VERT: W,H=min(W,H),max(W,H)
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; mats(); e,E=corp()
    w=D.worlds.new("w"); sc.world=w; w.use_nodes=True; bg=next(n for n in w.node_tree.nodes if n.type=="BACKGROUND"); bg.inputs[0].default_value=(.002,.012,.018,1); bg.inputs[1].default_value=1
    sm=suprafata(); apa(); gm=raze()
    l=D.lights.new("um","AREA"); l.energy=900; l.size=60; l.color=(.35,.8,.95); o=D.objects.new("um",l); o.location=(10,-45,-6); o.rotation_euler=(V((0,0,-22))-V(o.location)).to_track_quat("-Z","Y").to_euler(); sc.collection.objects.link(o)
    c=D.cameras.new("c"); co=D.objects.new("c",c); sc.collection.objects.link(co); sc.camera=co; c.clip_end=900
    r=sc.render; r.engine="CYCLES"; y=sc.cycles; y.device="CPU"; y.samples=int(os.environ.get("SB_SAMPLES","44")); y.use_adaptive_sampling=True; y.adaptive_threshold=.03; y.use_denoising=True; y.denoiser="OPENIMAGEDENOISE"; y.max_bounces=3; y.volume_bounces=0; y.volume_step_rate=2; y.transparent_max_bounces=6; y.sample_clamp_indirect=3; r.use_persistent_data=True; r.resolution_x,r.resolution_y=W,H; r.fps=30; r.image_settings.file_format="JPEG"; r.image_settings.quality=95; sc.view_settings.view_transform="AgX"; sc.view_settings.look="AgX - Medium High Contrast"; sc.view_settings.exposure=float(os.environ.get("EXPO","-.1"))
    semnal=PLAN=="m_sub_semnal"
    B=bule(900,(X(840),0,-6),(14,1.6,3),.015,.07,3) if not semnal else bule(1700,(0,0,0),(1,1,1),.015,.11,9)+bule(1700,(0,0,0),(1,1,1),.015,.11,11)
    lu=[]
    if semnal:
        for k in range(2): q=D.lights.new("fulg","POINT"); q.color=(.75,.95,1); q.shadow_soft_size=1.2; q.energy=0; o=D.objects.new("fulg",q); sc.collection.objects.link(o); lu.append(o)
    EXP=[(.9,(16,-9,-15)),(3.1,(-14,-7.5,-13))]
    for f in range(a,b+1):
        sc.frame_set(f); t=(f-1)/30
        for i,k in enumerate((.12,.25,.5)): sm.node_tree.nodes[f"v{i}"].inputs["W"].default_value=t*k
        gm.node_tree.nodes["G"].inputs["W"].default_value=t*.16
        for i,g in enumerate(E): g.rotation_euler=(t*7*(1 if i else -1),0,0)
        if not semnal:
            u=t/6; z=-7.5-15*ss(u*.9+.05); e.location=(-7+2.2*t,0,z); e.rotation_euler=(0,math.radians(7.5*math.sin(math.pi*min(1,u*.9+.1))),0)
            if PLAN=="m_sub_urca": u=t/5; z=-17+15.2*ss(u*.92+.04); e.location=(-7+2.6*t,0,z); e.rotation_euler=(0,-math.radians(8*math.sin(math.pi*min(1,u*.85+.12))),0)
            p=mix((60,-50,-29),(61,-45,-31),ss(u)); to=(9+1.7*t,0,z+1.5); c.lens=25
            if PLAN=="m_sub_urca": p=mix((-50,34,-33),(-44,31,-33),ss(u)); to=(6+2.2*t,0,z+1.5); c.lens=27
            for o,q,s,v,ph in B: h=q.z+v*1.7*((t+ph)%4.2); wx=q.x-1.2*((t+ph)%4.2)+e.location.x+6; o.location=(wx+.2*math.sin(t*4+ph),q.y+.2*math.cos(t*3.3+ph),z+8+h); o.scale=(s,s,s*.75); o.hide_render=o.location.z>-.2
        else:
            sh=V((0,0,0)); ro=0
            for (t0,c0) in EXP:
                q=t-t0
                if q>0: k=math.exp(-q*2.3); sh+=V((math.sin(q*41),math.sin(q*53+1),math.sin(q*47+2)))*.30*k; ro+=2.4*math.exp(-q*1.1)*math.sin(q*4.4)
            e.location=(-3+1.1*t,0,-19); e.rotation_euler=(math.radians(ro),math.radians(ro*.25),0)
            for k,(t0,c0) in enumerate(EXP):
                q=t-t0; lu[k].location=c0; lu[k].data.energy=5e5*math.exp(-q*8) if q>=0 else 0
                R0=(.2+4.6*(1-math.exp(-max(0,q)*5)))
                for o,d,s,v,ph in B[k*1700:(k+1)*1700]:
                    o.hide_render=q<=0; g=V((d.x*1.15,d.y,d.z*.8))*(R0*.52+.22*max(0,q))+d.normalized()*.5*noise.noise(d*1.7)*R0; o.location=V(c0)+g+V((.25*math.sin(q*3+ph),.25*math.cos(q*3+ph),max(0,q-.12)*v*1.5)); s2=s*(1.5 if d.length<1.2 else 1); o.scale=(s2,s2,s2*.8)
            p=V(mix((70,-20,-41),(66,-17,-40),ss(t/5)))+sh; to=(4+.8*t,0,-17.5); c.lens=29
        co.location=p; co.rotation_euler=(V(to)-V(p)).to_track_quat("-Z","Y").to_euler(); r.filepath=f"{out}/{NUME}_{f:04d}.jpg"; bpy.ops.render.render(write_still=True)
main()
