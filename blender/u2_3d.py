"""Lockheed U-2, octombrie 1962, la ~21 km altitudine. PLAN=m_u2 (plutește deasupra norilor) | m_u2_sub (pe sub burtă: hubloul camerei se deschide)
Cote: 15,11 m lungime, 24,38 m anvergură. Conturul, aripa, ampenajul și rezervoarele citite din desenul în trei vederi de pe aviastar.org (doar cote): 658 px = 24,4 m."""
import bpy,math,os,sys,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import maine as K
from mathutils import Vector as V
D=bpy.data; PLAN=os.environ.get("PLAN","m_u2"); S=26.97
ss=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x))); mix=lambda a,b,t:tuple(p+(q-p)*t for p,q in zip(a,b))
# x = metri spre bot (0 la jumătatea lungimii), din vederea laterală (bot la px 142)
X=lambda p:7.56-(p-142)/S; Zs=lambda p:(713-p)/S
SUS=[(142,722),(148,716.5),(160,714.5),(185,711),(196,705),(206,700.5),(230,698.5),(300,697),(478,697),(520,699),(541,702)]
JOS=[(142,722),(148,726.5),(160,729),(190,732.5),(270,738),(380,740),(440,737),(500,728),(541,717)]
LAT=[(142,0),(148,5.5),(162,9.5),(197,16),(237,18),(241,18),(500-260,18)]
LATF=[(142,.0),(148,5.5),(162,9.5),(197,15.5),(237,18),(300,20),(400,22.5),(472,16),(537,9),(541,8.5)]
def it(T,x):
    for (a,p),(b,q) in zip(T,T[1:]):
        if a<=x<=b: return p+(q-p)*(x-a)/(b-a)
    return T[0][1] if x<T[0][0] else T[-1][1]
def nod(nt,k,**a):
    n=nt.nodes.new(k)
    for i,j in a.items(): setattr(n,i,j)
    return n
def lk(nt,a,b): nt.links.new(a,b)
def metal():
    K.mats(); m=K.mat("tabla",(.50,.52,.54),.30,.92); nt=m.node_tree; b=next(n for n in nt.nodes if n.type=="BSDF_PRINCIPLED"); tc=nod(nt,"ShaderNodeTexCoord"); br=nod(nt,"ShaderNodeTexBrick"); br.inputs["Scale"].default_value=1.; br.inputs["Mortar Size"].default_value=.004; br.inputs["Brick Width"].default_value=1.35; br.inputs["Row Height"].default_value=.62; br.inputs["Color1"].default_value=(.50,.52,.54,1); br.inputs["Color2"].default_value=(.42,.44,.47,1); br.inputs["Mortar"].default_value=(.10,.11,.12,1); lk(nt,tc.outputs["Object"],br.inputs["Vector"]); lk(nt,br.outputs["Color"],b.inputs["Base Color"])
    n=nod(nt,"ShaderNodeTexNoise"); n.inputs["Scale"].default_value=1.7; n.inputs["Detail"].default_value=8; lk(nt,tc.outputs["Object"],n.inputs["Vector"]); r=nod(nt,"ShaderNodeMapRange"); r.inputs[3].default_value=.22; r.inputs[4].default_value=.46; lk(nt,n.outputs[0],r.inputs[0]); lk(nt,r.outputs[0],b.inputs["Roughness"])
    K.mat("canopie",(.006,.008,.012),.04); K.mat("mat_negru",(.012,.012,.013),.75); K.mat("fildes",(.55,.53,.47),.5); K.mat("lentila",(.02,.03,.07),.02); K.mat("rama",(.18,.19,.2),.35,.9); K.mat("jet",(.05,.045,.04),.5,.8)
def avion():
    e=D.objects.new("u2",None); bpy.context.scene.collection.objects.link(e); K.ROOT=e; n=110; m=40; v=[];f=[]
    xs=[142+399*(i/n)**1.35 if i<40 else 0 for i in range(n+1)]; xs=[142+399*(i/n)**1.25 for i in range(n+1)]
    for p in xs:
        zt,zb,w=Zs(it(SUS,p)),Zs(it(JOS,p)),it(LATF,p)/S; zc,h=(zt+zb)/2,(zt-zb)/2
        for k in range(m): a=2*math.pi*k/m; v.append((X(p),w*math.copysign(abs(math.cos(a))**.92,math.cos(a)),zc+h*math.copysign(abs(math.sin(a))**.92,math.sin(a))))
    for i in range(n): f+=[(i*m+k,i*m+(k+1)%m,(i+1)*m+(k+1)%m,(i+1)*m+k) for k in range(m)]
    o=K.add("fuselaj",v,f,"tabla",True); o.data.materials.append(K.M["canopie"]); o.data.materials.append(K.M["mat_negru"])
    for q in o.data.polygons:
        px=142+(7.56-q.center.x)*S
        if 189<px<229 and q.center.z>Zs(708) : q.material_index=1
        elif 165<px<=189 and q.center.z>Zs(716) and abs(q.center.y)<.30: q.material_index=2   # panoul antireflex
    # montanții canopiei
    for px in(196,207,229): 
        zt,zb,w=Zs(it(SUS,px)),Zs(it(JOS,px)),it(LATF,px)/S; zc,h=(zt+zb)/2,(zt-zb)/2; P=[(X(px),w*1.01*math.cos(a),zc+h*1.012*math.sin(a)) for a in(math.radians(12+i*156/18) for i in range(19))]
        for a,b in zip(P,P[1:]): K.tube("mont",a,b,.022,"rama",n=6)
    K.tube("ajutaj",(X(538),0,Zs(709.5)),(X(543),0,Zs(709.5)),.30,"jet",.285,28,False); K.tube("jet",(X(530),0,Zs(709.5)),(X(531),0,Zs(709.5)),.27,"mat_negru",n=28)
    for s in(-1,1):   # prizele de aer, contopite cu fuzelajul
        vv=[];ff=[]; M=24; pr=[(240,1.),(243,1.03),(262,1.),(310,.97),(380,.86),(440,.5),(478,.1)]
        for px,g in pr:
            yc=(18+3.2*g)/S; w=8*g/S; h=11.5*(.5+.5*g)/S; vv+=[(X(px),s*(yc+w*math.cos(a)-.05),Zs(716)+h*math.sin(a)) for a in(2*math.pi*k/M for k in range(M))]
        for i in range(len(pr)-1): ff+=[(i*M+k,i*M+(k+1)%M,(i+1)*M+(k+1)%M,(i+1)*M+k) for k in range(M)]
        K.add("priza",vv,ff,"tabla",True); g=[(X(242),s*((21.2+6.9*math.cos(a))/S-.05),Zs(716)+10.2/S*math.sin(a)) for a in(2*math.pi*k/M for k in range(M))]; K.add("gura",g,[tuple(range(M))],"mat_negru")
        arip(s,(343-317)/S,(343-14)/S,X(142+595-432),X(142+595-342),X(142+595-384),X(142+595-367),Zs(720),.42,.09,.06); arip(s,.12,83/S,X(142+595-250),X(142+595-207),X(142+595-228),X(142+595-215),Zs(698),0,.075,.06)
        K.lathe_x=None; tanc(s*101/S,X(142+595-467),X(142+595-398),Zs(721)-.02,.235)
        K.box("cadru_sin",0,0,0,0,0,0,"rama") if False else None
    # deriva
    prof=lambda c,t:[(u*c,.5*t*c*2.6*(math.sqrt(u)*.96-.62*u-.34*u**2)) for u in(0,.01,.04,.1,.2,.35,.5,.7,.85,1)]
    st=[(476,543,697,.02),(486,543,694,.05),(497,544,686,.075),(530,545,618.5,.07)]; vv=[];ff=[]
    for le,te,z,t in st:
        c=(te-le)/S; P=prof(c,t); vv+=[(X(le)-a,b,Zs(z)) for a,b in P]+[(X(le)-a,-b,Zs(z)) for a,b in P[::-1]]
    k=20; ff=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(3) for j in range(k)]+[tuple(range(3*k,4*k))]; K.add("deriva",vv,ff,"tabla",True)
    K.tube("ant",(X(263),0,Zs(697)),(X(266),0,Zs(692)),.02,"rama",.012,8)
    # hublourile camerei sub Q-bay: trei ferestre și obturatorul
    cam=[]
    for px,q in((262,.24),(281,.17),(243,.17)):
        z=Zs(it(JOS,px)); K.lathe("rama",X(px),0,[(q+.05,z+.04),(q+.05,z-.022),(q,z-.026),(q,z+.02)],"rama",36); K.lathe("sticla",X(px),0,[(0,z-.020),(q*.25,z-.019),(q*.45,z-.013),(q*.62,z-.003)],"lentila",40); K.lathe("inel",X(px),0,[(q*.62,z+.0),(q*.64,z-.014),(q*.72,z-.014),(q*.74,z+.0),(q*.98,z+.003)],"rama",40)
        for a in range(8): o=K.add("lamela",[(0,0,0)]*4,[(0,1,2,3)],"mat_negru"); o.location=(X(px),0,z-.0225-.0002*a); cam.append((o,a*math.pi/4,q))
    K.ROOT=None; return e,cam
def arip(s,y0,y1,le0,te0,le1,te1,z,dih,t0,t1):
    U=[.5-.5*math.cos(math.pi*i/16) for i in range(17)]; T=lambda u,t:5*t*(.2969*math.sqrt(u)-.126*u-.3516*u*u+.2843*u**3-.1036*u**4); C=lambda u:.022*(1-(2*u-1)**2); v=[];N=14
    for i in range(N+1):
        k=i/N; y=y0+(y1-y0)*k; le=le0+(le1-le0)*k; te=te0+(te1-te0)*k; c=le-te; t=t0+(t1-t0)*k; zz=z+dih*k*k
        if i==N: t*=.45
        v+=[(le-u*c,s*y,zz+c*(C(u)+T(u,t))) for u in U]+[(le-u*c,s*y,zz+c*(C(u)-T(u,t))) for u in U[::-1]]
    m=34; f=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(N) for j in range(m)]+[tuple(range(N*m,N*m+m))]; return K.add("aripa",v,f,"tabla",True)
def tanc(y,x0,x1,z,r):
    M=28; pr=[(0,.02),(.03,.38),(.08,.66),(.18,.92),(.32,1),(.62,1),(.80,.82),(.93,.42),(1,.04)]; v=[(x0+(x1-x0)*u,y+r*q*math.cos(a),z+r*q*math.sin(a)) for u,q in pr for a in(2*math.pi*k/M for k in range(M))]; K.add("tanc",v,[(i*M+k,i*M+(k+1)%M,(i+1)*M+(k+1)%M,(i+1)*M+k) for i in range(len(pr)-1) for k in range(M)],"tabla",True)
def pamant():
    R=6.371e6; H=21000.; me=D.meshes.new("glob"); rr=[0]+[500*1.09**i for i in range(82)]; rr=[r for r in rr if r<620000]; M=128; v=[(0,0,-H)]; f=[]
    for r in rr[1:]: v+=[(r*math.cos(2*math.pi*k/M),r*math.sin(2*math.pi*k/M),-H-R+math.sqrt(R*R-r*r)) for k in range(M)]
    f=[(0,1+k,1+(k+1)%M) for k in range(M)]+[(1+i*M+k,1+(i+1)*M+k,1+(i+1)*M+(k+1)%M,1+i*M+(k+1)%M) for i in range(len(rr)-2) for k in range(M)]; me.from_pydata(v,[],f); [setattr(p,"use_smooth",True) for p in me.polygons]
    m=D.materials.new("glob"); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); o=nod(nt,"ShaderNodeOutputMaterial"); em=nod(nt,"ShaderNodeEmission"); lk(nt,em.outputs[0],o.inputs[0]); g=nod(nt,"ShaderNodeNewGeometry"); mp=nod(nt,"ShaderNodeMapping"); mp.name="M"; mp.inputs["Scale"].default_value=(1e-4,1e-4,0); lk(nt,g.outputs["Position"],mp.inputs[0])
    def zg(sc,det,ro=.55,dis=0,sx=None):
        n=nod(nt,"ShaderNodeTexNoise"); n.inputs["Scale"].default_value=sc; n.inputs["Detail"].default_value=det; n.inputs["Roughness"].default_value=ro; n.inputs["Distortion"].default_value=dis; lk(nt,mp.outputs[0],n.inputs["Vector"]); return n.outputs[0]
    def ra(x,a,b,c=0.,d=1.): r=nod(nt,"ShaderNodeMapRange",interpolation_type="SMOOTHSTEP"); r.inputs[1].default_value=a; r.inputs[2].default_value=b; r.inputs[3].default_value=c; r.inputs[4].default_value=d; lk(nt,x,r.inputs[0]); return r.outputs[0]
    def mx(k,a,b):
        q=nod(nt,"ShaderNodeMix",data_type="RGBA"); lk(nt,k,q.inputs["Factor"])
        for i,c in((6,a),(7,b)):
            if isinstance(c,tuple): q.inputs[i].default_value=(*c,1)
            else: lk(nt,c,q.inputs[i])
        return q.outputs[2]
    def ma(op,a,b):
        q=nod(nt,"ShaderNodeMath",operation=op)
        for i,c in enumerate((a,b)):
            if isinstance(c,(int,float)): q.inputs[i].default_value=c
            else: lk(nt,c,q.inputs[i])
        return q.outputs[0]
    # insula: o fâșie lungă, cu țărm neregulat, peste mare
    sp=nod(nt,"ShaderNodeSeparateXYZ"); lk(nt,mp.outputs[0],sp.inputs[0]); d=ma("ABSOLUTE",ma("ADD",ma("ADD",sp.outputs[1],-2.3),ma("MULTIPLY",sp.outputs[0],.22)),0); d=ma("ADD",d,ma("MULTIPLY",ma("SUBTRACT",zg(.55,12,.62),.5),4.2)); usc=ra(d,1.75,1.80,1,0); tarm=ra(d,1.75,2.15,1,0)
    ver=mx(ra(zg(3.2,10,.65),.38,.62),(.020,.042,.012),(.075,.085,.032)); ver=mx(ra(zg(11,6,.6),.55,.66),ver,(.13,.10,.055)); mare=mx(tarm,(.006,.028,.060),(.03,.16,.19)); sol=mx(usc,mare,ver)
    nor=ma("MULTIPLY",ra(zg(2.6,14,.68,.25),.50,.63),ra(zg(.42,4,.5),.36,.60)); sol=mx(nor,sol,(.80,.84,.90))
    ln=nod(nt,"ShaderNodeVectorMath",operation="LENGTH"); lk(nt,g.outputs["Position"],ln.inputs[0]); cz=ra(ln.outputs["Value"],30000,470000); sol=mx(ma("POWER",cz,.62),sol,(.36,.56,.86)); lk(nt,sol,em.inputs[0]); em.inputs[1].default_value=1.05; me.materials.append(m); ob=D.objects.new("glob",me); bpy.context.scene.collection.objects.link(ob); return m
def cer():
    w=D.worlds.new("w"); bpy.context.scene.world=w; w.use_nodes=True; nt=w.node_tree; b=next(n for n in nt.nodes if n.type=="BACKGROUND"); tc=nod(nt,"ShaderNodeTexCoord"); s=nod(nt,"ShaderNodeSeparateXYZ"); r=nod(nt,"ShaderNodeValToRGB"); lk(nt,tc.outputs["Generated"],s.inputs[0]); q=nod(nt,"ShaderNodeMapRange"); q.inputs[1].default_value=-.10; q.inputs[2].default_value=.9; lk(nt,s.outputs[2],q.inputs[0]); lk(nt,q.outputs[0],r.inputs[0]); E=r.color_ramp.elements; E[0].position=0; E[0].color=(.40,.60,.90,1); E[1].position=1; E[1].color=(.0015,.003,.009,1)
    for p,c in((.022,(.46,.66,.95)),(.05,(.20,.38,.75)),(.11,(.050,.12,.34)),(.24,(.011,.028,.095)),(.5,(.003,.007,.026))): x=E.new(p); x.color=(*c,1)
    lk(nt,r.outputs[0],b.inputs[0]); b.inputs[1].default_value=1.
def main():
    fr=os.environ.get("FR","1"); a,b=(int(v) for v in(fr.split("-") if "-" in fr else(fr,fr))); W,H=(int(v) for v in os.environ.get("SB_RES","1920x1080").split("x")); out=os.environ.get("SB_OUT","/tmp/m3/"); os.makedirs(out,exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; metal(); e,cam=avion(); gm=pamant(); cer()
    l=D.lights.new("soare","SUN"); l.energy=5.5; l.color=(1,.97,.92); l.angle=.009; o=D.objects.new("soare",l); o.rotation_euler=V((.35,-.62,.70)).to_track_quat("Z","Y").to_euler(); sc.collection.objects.link(o)
    if PLAN=="m_u2_sub": q=D.lights.new("reflex","SUN"); q.energy=2.3; q.color=(.65,.8,1); q.angle=1.5; o=D.objects.new("reflex",q); o.rotation_euler=V((.1,-.3,-1)).to_track_quat("Z","Y").to_euler(); sc.collection.objects.link(o)
    c=D.cameras.new("c"); co=D.objects.new("c",c); sc.collection.objects.link(co); sc.camera=co; c.clip_start=.05; c.clip_end=2e6
    r=sc.render; r.engine="CYCLES"; y=sc.cycles; y.device="CPU"; y.samples=int(os.environ.get("SB_SAMPLES","44")); y.use_adaptive_sampling=True; y.adaptive_threshold=.02; y.use_denoising=True; y.denoiser="OPENIMAGEDENOISE"; y.max_bounces=4; y.sample_clamp_indirect=4; r.use_persistent_data=True; r.resolution_x,r.resolution_y=W,H; r.fps=30; r.image_settings.file_format="JPEG"; r.image_settings.quality=95; sc.view_settings.view_transform="AgX"; sc.view_settings.look="AgX - Medium High Contrast"; sc.view_settings.exposure=.25
    for f in range(a,b+1):
        sc.frame_set(f); t=(f-1)/30; gm.node_tree.nodes["M"].inputs["Location"].default_value=(t*.021,0,0)   # ~210 m/s
        e.rotation_euler=(math.radians(1.6*math.sin(t*.55)-2.),math.radians(-1.2+.25*math.sin(t*.8)),0); e.location=(0,0,.10*math.sin(t*.7))
        if PLAN=="m_u2": u=ss(t/6); p=mix((17.5,-15.5,6.4),(12.5,-17.8,5.2),u); to=mix((-.6,.3,-1.1),(-1.2,.6,-.9),u); c.lens=31
        else:
            u=ss(t/4.6); p=mix((9.8,-6.4,-5.4),(4.6,-1.7,-2.55),u); to=mix((.5,0,-.4),(3.05,0,-.85),u); c.lens=30
        op=ss((t-2.4)/.55)*(1-ss((t-4.15)/.18))+ss((t-4.4)/.18) if PLAN=="m_u2_sub" else 1
        for o,an,q in cam:
            ri=q*.99*op; w=math.pi/8*1.04
            for n_,(r_,s_) in enumerate(((ri,-1),(q,-1),(q,1),(ri,1))): o.data.vertices[n_].co=(r_*math.cos(an+s_*w+.55*(1-r_/q)),r_*math.sin(an+s_*w+.55*(1-r_/q)),0)
            o.data.update(); o.hide_render=op>.985
        co.location=p; co.rotation_euler=(V(to)-V(p)).to_track_quat("-Z","Y").to_euler(); r.filepath=f"{out}/{PLAN}_{f:04d}.jpg"; bpy.ops.render.render(write_still=True)
main()
