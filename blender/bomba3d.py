"""Bomba planoare (tip GBU-39), schematic: corp subțire de 1,8 m, aripi în romb care se deschid, coadă cu patru aripioare.
Noapte cu lună, nori jos; nu imită o filmare reală. PLAN=m_bomba, FR, SB_RES, SB_SAMPLES, SB_OUT ca la harta3d.py"""
import bpy,math,os,sys,time
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from harta3d import node,plasa,ss,ss5,mix
from mathutils import Vector
D=bpy.data; N=150; TW=float(os.environ.get("TW","3.3"))   # secunda la care se deschid aripile
def mat(n,col,r,met=0,bump=0):
    m=D.materials.new(n); m.use_nodes=True; nt=m.node_tree; b=nt.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value=(*col,1); b.inputs["Roughness"].default_value=r; b.inputs["Metallic"].default_value=met
    if bump:
        tc=node(nt,"ShaderNodeTexCoord"); ns=node(nt,"ShaderNodeTexNoise"); ns.inputs["Scale"].default_value=26; ns.inputs["Detail"].default_value=7; nt.links.new(tc.outputs["Object"],ns.inputs["Vector"]); mr=node(nt,"ShaderNodeMapRange"); nt.links.new(ns.outputs[0],mr.inputs[0]); mr.inputs[3].default_value=r-.14; mr.inputs[4].default_value=r+.16; nt.links.new(mr.outputs[0],b.inputs["Roughness"])
    return m
def rot(n,pr,m,seg=64,smooth=True):
    """corp de revoluție pe axa x din profil (x, raza)"""
    V=[(x,r*math.cos(2*math.pi*k/seg),r*math.sin(2*math.pi*k/seg)) for x,r in pr for k in range(seg)]; F=[(i*seg+k,(i+1)*seg+k,(i+1)*seg+(k+1)%seg,i*seg+(k+1)%seg) for i in range(len(pr)-1) for k in range(seg)]
    o=plasa(n,V,F,m,smooth); return o
def placa(n,sec,m):
    """aripă din secțiuni (y, x_bord_atac, x_bord_fugă, z, grosime), profil subțire"""
    pr=[(0,0),(.06,.5),(.3,1),(.65,.7),(1,.04),(1,-.04),(.65,-.5),(.3,-.7),(.06,-.35)]; k=len(pr); V=[(a+(b-a)*u,y,z+g*w/2) for y,a,b,z,g in sec for u,w in pr]; F=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(len(sec)-1) for j in range(k)]; F+=[tuple(range(k))[::-1],tuple(range((len(sec)-1)*k,len(sec)*k))]
    o=plasa(n,V,F,m); q=o.modifiers.new("b","BEVEL"); q.width=.0008; q.segments=2; q.limit_method="ANGLE"; return o
def scena():
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
    G=mat("gri",(.20,.225,.245),.46,.25,1); G2=mat("gri2",(.13,.145,.16),.5,.3,1); NG=mat("negru",(.025,.027,.03),.4,.3); AL=mat("alama",(.36,.30,.18),.35,.9)
    R=D.objects.new("bomba",None); sc.collection.objects.link(R); r=.095; og=[(.90,.0)]+[(.90-.30*u,r*math.sqrt(max(0,1-(1-u)**2))*.985+.0) for u in [i/18 for i in range(1,19)]]
    P=[rot("nas",og[:7]+[(og[6][0],og[6][1]-.002)],G2),rot("corp",[(og[6][0]-.002,og[6][1]-.002)]+og[6:]+[(.38,r),(.379,r-.0025),(.375,r-.0025),(.374,r),(-.10,r),(-.101,r-.0025),(-.105,r-.0025),(-.106,r),(-.52,r),(-.521,r-.003),(-.526,r-.003),(-.527,r),(-.74,.082),(-.90,.070),(-.901,.05),(-.87,.045),(-.86,0)],G)]
    for x in(.30,.10,-.02,-.30,-.48,-.62):   # șuruburi și urechi de prindere
        for a in(35,145,215,325): o=rot("s",[(.0,.0),(.0008,.0045),(.0,.0052)],NG,12); o.rotation_euler=(0,-math.pi/2,0); y,z=math.cos(math.radians(a)),math.sin(math.radians(a)); o.rotation_euler=Vector((0,y,z)).to_track_quat("X","Z").to_euler(); o.location=(x,y*r*.998 if x>-.53 else y*.09,z*r*.998 if x>-.53 else z*.09); P.append(o)
    # pachetul aripilor, pe spate
    bpy.ops.mesh.primitive_cube_add(size=1,location=(-.02,0,r+.012)); o=bpy.context.object; o.scale=(.74,.105,.034); bpy.ops.object.transform_apply(location=False,rotation=False); q=o.modifiers.new("b","BEVEL"); q.width=.014; q.segments=4; o.data.materials.append(G2); P.append(o)
    for x in(.20,-.24): bpy.ops.mesh.primitive_cylinder_add(radius=.020,depth=.010,location=(x,0,r+.031),vertices=40); o=bpy.context.object; o.data.materials.append(AL); P.append(o)
    A=[]
    for s in(1,-1):   # rombul: aripa din față pivotează spre spate, cea din spate spre față, se unesc la vârf
        for x0,dirx,z in((.20,-1,r+.030),(-.24,1,r+.036)):
            L=.72; w=placa("aripa",[(0,.045,-.045,0,.012),(L*.96,.034,-.030,0,.008),(L,.020,-.022,0,.005)],G); w.location=(x0,s*.018,z); A.append((w,s,dirx)); P.append(w)
    for k in range(4):   # coada: patru aripioare în X
        a=math.radians(45+90*k); f=placa("coada",[(.060,-.66,-.86,0,.010),(.215,-.76,-.875,0,.006)],G2); f.rotation_euler=(a,0,0); P.append(f)
    for o in P: o.parent=R
    # nori: sferă de volum prea scumpă; straturi subțiri cu zgomot, luminate de lună
    for i,(z,al,sc_) in enumerate(((-9,.95,.055),(-11.5,.9,.10),(-15,1.,.035))):
        m=D.materials.new(f"nor{i}"); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); out=node(nt,"ShaderNodeOutputMaterial"); g=node(nt,"ShaderNodeNewGeometry"); mp=node(nt,"ShaderNodeMapping"); mp.name="M"; mp.inputs["Location"].default_value=(i*7.3,i*3.1,0); nt.links.new(g.outputs["Position"],mp.inputs[0]); mp.inputs["Scale"].default_value=(1,1.5,1)
        ns=node(nt,"ShaderNodeTexNoise"); ns.inputs["Scale"].default_value=sc_; ns.inputs["Detail"].default_value=12; ns.inputs["Roughness"].default_value=.58; ns.inputs["Distortion"].default_value=.4; nt.links.new(mp.outputs[0],ns.inputs["Vector"]); cr=node(nt,"ShaderNodeMapRange"); cr.interpolation_type="SMOOTHERSTEP"; cr.inputs[1].default_value=.46; cr.inputs[2].default_value=.74; cr.inputs[4].default_value=al; nt.links.new(ns.outputs[0],cr.inputs[0])
        d=node(nt,"ShaderNodeBsdfDiffuse"); d.inputs[0].default_value=(.55,.60,.68,1); bp=node(nt,"ShaderNodeBump"); bp.inputs["Distance"].default_value=2.6; nt.links.new(ns.outputs[0],bp.inputs["Height"]); nt.links.new(bp.outputs[0],d.inputs["Normal"]); t=node(nt,"ShaderNodeBsdfTransparent"); mx=node(nt,"ShaderNodeMixShader"); nt.links.new(cr.outputs[0],mx.inputs[0]); nt.links.new(t.outputs[0],mx.inputs[1]); nt.links.new(d.outputs[0],mx.inputs[2])
        cd=node(nt,"ShaderNodeCameraData"); fr=node(nt,"ShaderNodeMapRange"); fr.interpolation_type="SMOOTHSTEP"; fr.inputs[1].default_value=30; fr.inputs[2].default_value=260; nt.links.new(cd.outputs["View Distance"],fr.inputs[0]); e=node(nt,"ShaderNodeEmission"); e.inputs[0].default_value=(.020,.036,.068,1); m2=node(nt,"ShaderNodeMixShader"); nt.links.new(fr.outputs[0],m2.inputs[0]); nt.links.new(mx.outputs[0],m2.inputs[1]); nt.links.new(e.outputs[0],m2.inputs[2]); nt.links.new(m2.outputs[0],out.inputs[0])
        plasa(f"nor{i}",[(-500,-500,z),(500,-500,z),(500,500,z),(-500,500,z)],[(0,1,2,3)],m)
    def L(n,t,e,c,loc,to,s): l=D.lights.new(n,t); l.energy=e; l.color=c; o=D.objects.new(n,l); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat("-Z","Y").to_euler(); (setattr(l,"angle",s) if t=="SUN" else setattr(l,"size",s)); sc.collection.objects.link(o); return o
    L("luna","SUN",3.0,(.66,.79,1),(-3,4.5,5),(0,0,0),.012); L("umplere","AREA",9,(.45,.62,1),(1.6,-3.2,.6),(0,0,0),2.4); L("muchie","AREA",26,(1,.62,.32),(-2.6,1.9,-1.1),(0,0,0),1.1)
    w=D.worlds.new("w"); sc.world=w; w.use_nodes=True; nt=w.node_tree; nt.nodes.clear(); bg=node(nt,"ShaderNodeBackground"); wo=node(nt,"ShaderNodeOutputWorld"); tc=node(nt,"ShaderNodeTexCoord"); sp=node(nt,"ShaderNodeSeparateXYZ"); r_=node(nt,"ShaderNodeValToRGB"); nt.links.new(tc.outputs["Generated"],sp.inputs[0]); nt.links.new(sp.outputs[2],r_.inputs[0]); e0,e1=r_.color_ramp.elements; e0.color=(.020,.036,.068,1); e0.position=0; e1.color=(.0025,.006,.016,1); e1.position=.5
    st=node(nt,"ShaderNodeTexVoronoi"); st.inputs["Scale"].default_value=150; nt.links.new(tc.outputs["Generated"],st.inputs["Vector"]); sm=node(nt,"ShaderNodeMapRange"); sm.inputs[1].default_value=.035; sm.inputs[2].default_value=.0; sm.inputs[4].default_value=.55; nt.links.new(st.outputs["Distance"],sm.inputs[0]); ad=node(nt,"ShaderNodeVectorMath",operation="ADD"); nt.links.new(r_.outputs[0],ad.inputs[0]); nt.links.new(sm.outputs[0],ad.inputs[1]); nt.links.new(ad.outputs[0],bg.inputs[0]); nt.links.new(bg.outputs[0],wo.inputs[0])
    c=D.cameras.new("c"); co=D.objects.new("c",c); sc.collection.objects.link(co); sc.camera=co; c.lens=40; c.clip_end=2000; c.dof.use_dof=True; c.dof.focus_object=R; c.dof.aperture_fstop=5.6; return sc,co,R,A
def cadru(co,R,A,f):
    t=(f-1)/30; u=(f-1)/(N-1); d=ss5((t-TW)/.75); ov=.035*math.exp(-max(0,t-TW-.75)*6)*math.sin(max(0,t-TW-.75)*22)   # deschidere cu o mică oscilație la blocare
    for w,s,dx in A:
        # închis: lipită de corp (90 de grade); deschis: săgeată de ~24 de grade
        an=math.radians(90-72.2*(d+ov)); w.scale=(1,s,1); w.rotation_euler=(math.radians(1.5*s*d),0,s*an*(1 if dx<0 else -1))
    R.location=(0,0,.02*math.sin(t*2.1)-.05*ss((t-TW)/1.5)*0); R.rotation_euler=(math.radians(-26*(1-ss(t/ (TW+.3)))+2*math.sin(t*2.6)),math.radians(11-6*ss((t-TW)/1.2)),math.radians(1.2*math.sin(t*1.7)))
    p=mix((1.75,-2.05,.42),(1.25,-1.75,1.30),ss5(u*1.05)); co.location=p; to=Vector((-.02,.10,-.02)); co.rotation_euler=(to-co.location).to_track_quat("-Z","Y").to_euler()
    for i,v in enumerate((9.,13.,7.)): D.materials[f"nor{i}"].node_tree.nodes["M"].inputs["Location"].default_value=(i*7.3+v*t+20,i*3.1,0)
def main():
    fr=os.environ.get("FR","1"); a,b=(int(v) for v in(fr.split("-") if "-" in fr else (fr,fr))); W,H=(int(v) for v in os.environ.get("SB_RES","1920x1080").split("x")); out=os.environ.get("SB_OUT","/tmp/m3/"); os.makedirs(out,exist_ok=True); t0=time.time()
    sc,co,R,A=scena(); r=sc.render; r.engine="CYCLES"; y=sc.cycles; y.device="CPU"; y.samples=int(os.environ.get("SB_SAMPLES","96")); y.use_adaptive_sampling=True; y.adaptive_threshold=.02; y.use_denoising=True; y.denoiser="OPENIMAGEDENOISE"; y.max_bounces=5; y.transparent_max_bounces=10; y.sample_clamp_indirect=3; r.use_persistent_data=True; r.resolution_x,r.resolution_y=W,H; r.fps=30; r.use_motion_blur=True; r.motion_blur_shutter=.4; r.image_settings.file_format="JPEG"; r.image_settings.quality=95; sc.view_settings.view_transform="AgX"; sc.view_settings.look="AgX - Medium High Contrast"; sc.view_settings.exposure=.15
    r.use_motion_blur=False
    for f in range(a,b+1): cadru(co,R,A,f); r.filepath=f"{out}m_bomba_{f:04d}.jpg"; bpy.ops.render.render(write_still=True); print("cadru",f,round(time.time()-t0,1),flush=True)
if __name__=="__main__": main()
