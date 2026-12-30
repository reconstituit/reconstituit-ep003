"""Planurile cu USS Maine, 15 februarie 1898, portul Havanei. PLAN=m_maine_noapte|m_maine_aproape|m_maine_explozie; FR, SB_RES, SB_SAMPLES, SB_OUT ca la harta3d.py
Portul: doar siluete de dealuri și lumini, fiindcă nu avem planul lui din 1898 (ADR 008, punctul 6)."""
import bpy,math,os,sys,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import maine
from mathutils import Vector as V
D=bpy.data; PLAN=os.environ.get("PLAN","m_maine_noapte")
def ss(x): x=min(1,max(0,x)); return x*x*(3-2*x)
def mix(a,b,t): return tuple(p+(q-p)*t for p,q in zip(a,b))
def nod(nt,k,**a):
    n=nt.nodes.new(k)
    for i,j in a.items(): setattr(n,i,j)
    return n
def apa():
    m=D.materials.new("apa"); m.use_nodes=True; nt=m.node_tree; b=next(n for n in nt.nodes if n.type=="BSDF_PRINCIPLED"); b.inputs["Base Color"].default_value=(.004,.012,.018,1); b.inputs["Roughness"].default_value=.06; b.inputs["IOR"].default_value=1.33
    g=nod(nt,"ShaderNodeNewGeometry"); h=None
    for i,(sc,am,sp) in enumerate(((.09,1.,.35),(.35,.42,.6),(1.6,.13,1.1))):
        n=nod(nt,"ShaderNodeTexNoise",noise_dimensions="4D"); n.name=f"val{i}"; n.inputs["Scale"].default_value=sc; n.inputs["Detail"].default_value=3; nt.links.new(g.outputs["Position"],n.inputs["Vector"]); q=nod(nt,"ShaderNodeMath",operation="MULTIPLY"); q.inputs[1].default_value=am; nt.links.new(n.outputs[0],q.inputs[0])
        if h: a=nod(nt,"ShaderNodeMath",operation="ADD"); nt.links.new(h.outputs[0],a.inputs[0]); nt.links.new(q.outputs[0],a.inputs[1]); h=a
        else: h=q
    bp=nod(nt,"ShaderNodeBump"); bp.inputs["Strength"].default_value=.55; bp.inputs["Distance"].default_value=1.1; nt.links.new(h.outputs[0],bp.inputs["Height"]); nt.links.new(bp.outputs[0],b.inputs["Normal"])
    me=D.meshes.new("apa"); r=1500; me.from_pydata([(-r,-r,0),(r,-r,0),(r,r,0),(-r,r,0)],[],[(0,1,2,3)]); me.materials.append(m); o=D.objects.new("apa",me); bpy.context.scene.collection.objects.link(o); return m
def emis(n,c,e):
    m=D.materials.new(n); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); o=nod(nt,"ShaderNodeOutputMaterial"); s=nod(nt,"ShaderNodeEmission"); s.name="E"; s.inputs[0].default_value=(*c,1); s.inputs[1].default_value=e; nt.links.new(s.outputs[0],o.inputs[0]); return m
def tarm():
    rnd=random.Random(1898); sc=bpy.context.scene
    for k,(dist,h,c) in enumerate(((620,34,(.010,.017,.030)),(430,15,(.005,.009,.016)))):
        n=140; v=[]
        for i in range(n+1):
            a=math.radians(-20+220*i/n); z=h*(.35+.35*math.sin(i*.21+k*2)+.2*math.sin(i*.53+1)+.1*rnd.random()); v+=[(dist*math.cos(a),dist*math.sin(a),-1),(dist*math.cos(a),dist*math.sin(a),max(2,z))]
        me=D.meshes.new("deal"); me.from_pydata(v,[],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)]); me.materials.append(emis(f"deal{k}",c,1.)); sc.collection.objects.link(D.objects.new("deal",me))
    m=[emis("lum1",(1,.55,.2),22),emis("lum2",(1,.72,.4),14)]; v=[[],[]]; f=[[],[]]
    for i in range(150):
        a=math.radians(rnd.uniform(-10,190)); d=rnd.uniform(405,425); z=abs(rnd.gauss(2.5,3.))+1; s=rnd.uniform(.22,.5); j=i%2; c=V((d*math.cos(a),d*math.sin(a),z)); t=V((-math.sin(a),math.cos(a),0))*s; b=len(v[j]); v[j]+=[tuple(c-t-V((0,0,s))),tuple(c+t-V((0,0,s))),tuple(c+t+V((0,0,s))),tuple(c-t+V((0,0,s)))]; f[j].append((b,b+1,b+2,b+3))
    for j in(0,1): me=D.meshes.new("lumini"); me.from_pydata(v[j],[],f[j]); me.materials.append(m[j]); sc.collection.objects.link(D.objects.new("lumini",me))
def lampa(n,t,e,c,loc,to,s):
    l=D.lights.new(n,t); l.energy=e; l.color=c; o=D.objects.new(n,l); o.location=loc; o.rotation_euler=(V(to)-V(loc)).to_track_quat("-Z","Y").to_euler(); setattr(l,{"SUN":"angle","POINT":"shadow_soft_size"}.get(t,"size"),s); bpy.context.scene.collection.objects.link(o); return o
def cer():
    w=D.worlds.new("w"); bpy.context.scene.world=w; w.use_nodes=True; nt=w.node_tree; nt.nodes.clear(); o=nod(nt,"ShaderNodeOutputWorld"); b=nod(nt,"ShaderNodeBackground"); tc=nod(nt,"ShaderNodeTexCoord"); sp=nod(nt,"ShaderNodeSeparateXYZ"); r=nod(nt,"ShaderNodeValToRGB"); nt.links.new(tc.outputs["Generated"],sp.inputs[0]); nt.links.new(sp.outputs[2],r.inputs[0]); a,z=r.color_ramp.elements; a.color=(.030,.050,.085,1); z.color=(.004,.009,.022,1); z.position=.5
    ns=nod(nt,"ShaderNodeTexNoise"); ns.inputs["Scale"].default_value=2.6; ns.inputs["Detail"].default_value=9; mp=nod(nt,"ShaderNodeMapping"); mp.inputs["Scale"].default_value=(1,1,4); mp.name="nori"; nt.links.new(tc.outputs["Generated"],mp.inputs[0]); nt.links.new(mp.outputs[0],ns.inputs["Vector"]); q=nod(nt,"ShaderNodeMapRange"); q.inputs[1].default_value=.5; q.inputs[2].default_value=.75; q.inputs[4].default_value=.05; nt.links.new(ns.outputs[0],q.inputs[0]); ad=nod(nt,"ShaderNodeVectorMath",operation="ADD"); nt.links.new(r.outputs[0],ad.inputs[0]); nt.links.new(q.outputs[0],ad.inputs[1]); nt.links.new(ad.outputs[0],b.inputs[0]); nt.links.new(b.outputs[0],o.inputs[0])
def barca_mica():
    """barca cu vâsle și felinar care trece prin port"""
    e=D.objects.new("luntre",None); bpy.context.scene.collection.objects.link(e); old=maine.ROOT; maine.ROOT=e; maine.boat(1103,1155,130,34,660,0,"lemn",False)
    for dx in(-1.2,.9): maine.lathe("om",dx,0,[(.26,.35),(.3,.8),(.24,1.15),(.09,1.22),(.13,1.32),(.13,1.5),(.02,1.58)],"negru",12)
    v=[maine.tube("vasla",(0.,s*.5,.75),(-.5,s*2.5,.0),.035,"lemn",n=6) for s in(-1,1)]; maine.lathe("felinar",2.4,0,[(.09,.9),(.12,1.),(.12,1.18),(.03,1.26)],"hublou",10); maine.ROOT=old
    l=lampa("felinar","POINT",120,(1,.6,.25),(2.4,0,1.5),(0,0,0),.1); l.parent=e; return e,v
def foc():
    """bula de foc și fum: un singur volum procedural, cu raza și temperatura schimbate la fiecare cadru"""
    m=D.materials.new("foc"); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); o=nod(nt,"ShaderNodeOutputMaterial"); pv=nod(nt,"ShaderNodeVolumePrincipled"); nt.links.new(pv.outputs[0],o.inputs["Volume"]); g=nod(nt,"ShaderNodeNewGeometry")
    c=nod(nt,"ShaderNodeVectorMath",operation="SUBTRACT"); c.name="C"; nt.links.new(g.outputs["Position"],c.inputs[0]); s=nod(nt,"ShaderNodeVectorMath",operation="DIVIDE"); s.name="Rz"; nt.links.new(c.outputs[0],s.inputs[0]); ln=nod(nt,"ShaderNodeVectorMath",operation="LENGTH"); nt.links.new(s.outputs[0],ln.inputs[0])
    n1=nod(nt,"ShaderNodeTexNoise",noise_dimensions="4D"); n1.name="N"; n1.inputs["Scale"].default_value=.17; n1.inputs["Detail"].default_value=7; n1.inputs["Roughness"].default_value=.62; nt.links.new(c.outputs[0],n1.inputs["Vector"])
    a=nod(nt,"ShaderNodeMath",operation="MULTIPLY_ADD"); a.inputs[1].default_value=-1.9; a.inputs[2].default_value=1.95; nt.links.new(n1.outputs[0],a.inputs[0]); d=nod(nt,"ShaderNodeMath",operation="SUBTRACT"); nt.links.new(a.outputs[0],d.inputs[0]); nt.links.new(ln.outputs["Value"],d.inputs[1])
    r=nod(nt,"ShaderNodeMapRange"); r.inputs[2].default_value=.16; nt.links.new(d.outputs[0],r.inputs[0]); q=nod(nt,"ShaderNodeMath",operation="MULTIPLY"); q.name="Dn"; nt.links.new(r.outputs[0],q.inputs[0]); nt.links.new(q.outputs[0],pv.inputs["Density"]); pv.inputs["Color"].default_value=(.22,.20,.185,1)
    t=nod(nt,"ShaderNodeMapRange"); t.name="T"; t.inputs[1].default_value=0.; t.inputs[2].default_value=.62; nt.links.new(d.outputs[0],t.inputs[0]); nt.links.new(t.outputs[0],pv.inputs["Temperature"]); pv.name="PV"; pv.inputs["Blackbody Intensity"].default_value=1.
    bpy.ops.mesh.primitive_cube_add(size=1); b=bpy.context.object; b.scale=(150,150,110); b.location=(28,0,55.2); b.data.materials.append(m); return m
def rupe():
    """taie nava la nivelul turelei din prova; partea din față devine un corp separat"""
    import bmesh
    xc=maine.X(1460); e=D.objects.new("prova",None); bpy.context.scene.collection.objects.link(e); e.parent=maine.ROOT; e.location=(xc,0,0); bpy.context.view_layer.update()
    for o in list(maine.ROOT.children_recursive):
        if o.type!="MESH" or o.parent!=maine.ROOT: continue
        xs=[v.co.x for v in o.data.vertices]
        if not xs or max(xs)<xc: continue
        if min(xs)<xc-1 and max(xs)>xc+1:
            q=o.copy(); q.data=o.data.copy(); bpy.context.scene.collection.objects.link(q)
            for w,inn,out in((o,False,True),(q,True,False)):
                b=bmesh.new(); b.from_mesh(w.data); bmesh.ops.bisect_plane(b,geom=b.verts[:]+b.edges[:]+b.faces[:],plane_co=(xc,0,0),plane_no=(1,0,0),clear_inner=inn,clear_outer=out); b.to_mesh(w.data); b.free()
            o=q
        o.parent=e; o.matrix_parent_inverse.identity(); o.location=(-xc,0,0)
    for o in D.objects:
        if o.name.startswith("turela_prova"): o.parent=e; o.location.x-=xc
    return e
def main():
    fr=os.environ.get("FR","1"); a,b=(int(v) for v in(fr.split("-") if "-" in fr else (fr,fr))); W,H=(int(v) for v in os.environ.get("SB_RES","1920x1080").split("x")); out=os.environ.get("SB_OUT","/tmp/m3/"); os.makedirs(out,exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; R=maine.build(); w=apa(); cer(); tarm(); L,vas=barca_mica()
    lampa("luna","SUN",1.15,(.62,.76,1),(-120,160,110),(0,0,0),.012); lampa("umplere","AREA",5200,(.38,.55,.95),(60,-150,70),(0,0,5),90)
    c=D.cameras.new("c"); co=D.objects.new("c",c); sc.collection.objects.link(co); sc.camera=co; c.clip_end=3000
    r=sc.render; r.engine="CYCLES"; y=sc.cycles; y.device="CPU"; y.samples=int(os.environ.get("SB_SAMPLES","44")); y.use_adaptive_sampling=True; y.adaptive_threshold=.03; y.use_denoising=True; y.denoiser="OPENIMAGEDENOISE"; y.max_bounces=5; y.volume_bounces=1; y.sample_clamp_indirect=4; r.use_persistent_data=True; r.resolution_x,r.resolution_y=W,H; r.fps=30; r.image_settings.file_format="JPEG"; r.image_settings.quality=95; sc.view_settings.view_transform="AgX"; sc.view_settings.look="AgX - Medium High Contrast"; sc.view_settings.exposure=.9
    ex=PLAN in("m_maine_explozie","m_maine_foc")
    if ex:
        F=foc(); P=rupe(); fl=lampa("fulger","POINT",0,(1,.70,.38),(24,-14,16),(0,0,0),9); fl.visible_glossy=False; rnd=random.Random(7); bits=[]
        for i in range(130):
            s=rnd.uniform(.12,.9); o=maine.box("bucata",-s,s,-s*rnd.uniform(.1,.6),s*.3,-.06,.09,rnd.choice(["negru","alb","lemn","otel"])); o.parent=None; an=rnd.uniform(0,6.283); v=rnd.uniform(5,24); bits.append((o,V((rnd.uniform(18,38),rnd.uniform(-7,7),6)),V((v*math.cos(an),v*math.sin(an),rnd.uniform(14,44))),V((rnd.uniform(-7,7),rnd.uniform(-7,7),rnd.uniform(-7,7)))))
    for f in range(a,b+1):
        sc.frame_set(f); t=(f-1)/30+(1.9 if PLAN=="m_maine_foc" else 0)
        for i,k in enumerate((.35,.6,1.1)): w.node_tree.nodes[f"val{i}"].inputs["W"].default_value=t*k
        sc.world.node_tree.nodes["nori"].inputs["Location"].default_value=(t*.012,0,0)
        R.rotation_euler=(math.radians(.75*math.sin(t*1.05)),math.radians(.22*math.sin(t*.8+1)),0); R.location=(0,0,.10*math.sin(t*.9))
        L.location=(-30+t*2.1,-34,-.32+.05*math.sin(t*2.3)); L.rotation_euler=(math.radians(2*math.sin(t*2)),math.radians(1.5*math.sin(t*2.6)),0)
        for k,v in enumerate(vas): v.rotation_euler=(math.radians(9*max(0,math.sin(t*3.2))*(1 if k else -1)),0,math.radians(22*math.cos(t*3.2)*(-1 if k else 1)))
        for o in D.objects:
            if o.name.startswith("turela_pupa"): o.rotation_euler=(0,0,0)
        e=D.materials["maine_hublou"].node_tree; e=next(n for n in e.nodes if n.type=="BSDF_PRINCIPLED"); e.inputs["Emission Strength"].default_value=(9+.9*math.sin(t*7)+.6*math.sin(t*17))
        if PLAN=="m_maine_noapte": p=mix((-74,-82,9),(-66,-80,8.4),ss(t/5)); to=(4,0,9.5); c.lens=33
        elif PLAN=="m_maine_aproape": p=mix((46,-27,4.2),(41,-26,4.),ss(t/4.5)); to=(12,-3,7.); c.lens=30; L.location=(8+t*2.1,-19,-.32+.05*math.sin(t*2.3))
        elif PLAN=="m_maine_prova": p=mix((76,21,2.6),(69,18,2.9),ss(t/4.5)); to=(30,0,8.6); c.lens=29; L.location=(40-t*2.1,34,-.32); L.rotation_euler[2]=math.pi
        elif PLAN=="m_maine_foc": p=mix((128,88,9),(122,84,9),ss((t-1.9)/5)); to=(16,0,17); c.lens=36
        else: p=(-52,-112,10); to=(12,0,17); c.lens=30
        if ex:
            u=max(0,t-.8); L.location=(-52+t*2.1,-52,-.32)
            k=1-math.exp(-u*3.4); rx=.6+25*k+2.2*u; hz=.6+27*k+6.5*u; n=F.node_tree.nodes; n["C"].inputs[1].default_value=(maine.X(1560),0,2+hz*.62); n["Rz"].inputs[1].default_value=(rx,rx*.86,hz); n["N"].inputs["W"].default_value=u*.75; n["Dn"].inputs[1].default_value=(.42*math.exp(-u*.22) if u>0 else 0); n["T"].inputs[4].default_value=(4700*math.exp(-u*.20) if u>0 else 0); n["PV"].inputs["Blackbody Intensity"].default_value=.9*math.exp(-u*.16)
            fl.data.energy=(2.6e6*math.exp(-u*5)+4.2e5*math.exp(-u*.45)*(1+.18*math.sin(u*31)+.12*math.sin(u*53))) if u>0 else 0
            z=ss(u/1.5); P.rotation_euler=(math.radians(4*z),math.radians(-13*z+5*ss((u-1.6)/2.4)),0); P.location=(maine.X(1460)+1.2*z,0,1.2*z-4.*ss((u-1.5)/2.6)); R.rotation_euler[0]+=math.radians(3.2*math.exp(-u*.8)*math.sin(u*3.2)) if u>0 else 0
            for o,q,v,w0 in bits:
                g=q+v*u+V((0,0,-4.9*u*u)); o.hide_render=u<=0 or g.z<-.3; o.location=g; o.rotation_euler=w0*u
            sh=.55*math.exp(-u*2.2) if u>0 else 0; p=(p[0]+sh*math.sin(t*61),p[1],p[2]+sh*math.sin(t*47+1)); sc.view_settings.exposure=.9-.75*(math.exp(-u*1.4) if u>0 else 0)
        co.location=p; co.rotation_euler=(V(to)-V(p)).to_track_quat("-Z","Y").to_euler()
        r.filepath=f"{out}/{PLAN}_{f:04d}.jpg"; bpy.ops.render.render(write_still=True)
main()
