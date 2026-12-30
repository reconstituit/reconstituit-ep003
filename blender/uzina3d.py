"""Uzina de nichel Las Camariocas (proiectul CAME-1), lângă Moa. PLAN=m_uzina_creste (1975–1989, șantierul crește) | m_uzina_ruina (azi, amurg, junglă printre coșuri)
Amplasarea fiecărei clădiri: citită din satelit (Google Maps, 20.6140, -74.8335; doar cote): 113 px = 100 m, x spre est, y spre nord. Înălțimea coșurilor din umbră: ~100 m."""
import bpy,math,os,sys,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import maine as K, racheta3d as Q
from mathutils import Vector as V, noise, Matrix
D=bpy.data; NUME=os.environ.get("PLAN","m_uzina_creste"); VERT=NUME.endswith("_v"); PLAN=NUME[:-2] if VERT else NUME; VARI=PLAN[-1] if PLAN[-1:].isdigit() else ""; PLAN=PLAN[:-1] if VARI else PLAN; AZI=PLAN=="m_uzina_ruina"; R=random.Random(1975); nod=Q.nod; ss=Q.ss; mix=Q.mix
P=lambda x,y:((x-600)/1.13,(430-y)/1.13); U=math.radians(-43)   # axa rândurilor: NV–SE
cu,su=math.cos(U),math.sin(U)
def loc(c,u,v): return (c[0]+u*cu-v*su,c[1]+u*su+v*cu)
def hz(x,y): return 3.2*noise.noise(V((x*.006,y*.006,1)))+max(0,-y-330)*.16*(1+.6*noise.noise(V((x*.004,y*.004,7))))
OCUP=[]
OB=[]   # (obiect, început, durată): crește de la bază
def reg(o,t0,d=.5): OB.append((o,t0,d)); return o
def grup(n,f,x,y,t0=0,d=.5,rot=U,z=None):
    e=Q.gol(n); K.ROOT=e; f(); me=Q.uneste(e,n); o=D.objects.new(n,me); bpy.context.scene.collection.objects.link(o); o.location=(x,y,hz(x,y) if z is None else z); o.rotation_euler=(0,0,rot); K.ROOT=None; return reg(o,t0,d)
def materiale():
    Q.materiale(); Q.var("beton",(.36,.34,.31),(.24,.225,.20),.10 if AZI else .06,.9); Q.var("betonv",(.30,.28,.24),(.13,.13,.10),.16,.95); Q.var("rugina",(.20,.075,.03),(.09,.035,.018),.5,.9); Q.var("otelnou",(.33,.10,.05),(.26,.08,.045),.4,.6); Q.var("rosie",(.30,.085,.035),(.38,.13,.055),.05,.95); Q.var("tabla2",(.50,.24,.10) if AZI else (.42,.44,.45),(.36,.13,.05) if AZI else (.36,.38,.40),.12,.6)
    K.mat("galben",(.75,.42,.03),.5); K.mat("rosus",(.55,.03,.03),.6); K.mat("albs",(.72,.72,.70),.6); K.mat("albas",(.03,.10,.40),.6); K.mat("galbs",(.80,.58,.04),.6); K.mat("silozn",(.045,.05,.055),.6,.3); K.mat("bec",(1,.75,.4),emit=30)
def coș(h=100,r0=5.2,r1=3.):
    n=36; pr=[(r0*1.25,0),(r0*1.25,1.5),(r0,2)]+[(r0+(r1-r0)*(k/12),2+(h-2)*k/12) for k in range(1,13)]+[(r1*1.06,h),(r1*1.06,h+.8),(r1-.35,h+.8),(r1-.4,h-6)]
    K.lathe("cos",0,0,pr,"betonv" if AZI else "beton",n)
    for k in range(5): z=h-3-k*7; q=r0+(r1-r0)*((z-2)/(h-2))+.03; (K.lathe("inel",0,0,[(q,z-3.2),(q-.05,z)],"rosus" if not AZI else "rugina",n) if k%2==0 else None)
    for z in(h*.35,h*.68,h-1.5): q=r0+(r1-r0)*((z-2)/(h-2)); K.lathe("pod",0,0,[(q,z),(q+1.1,z),(q+1.1,z+.12),(q,z+.12)],"rugina" if AZI else "otelnou",n)
def cadru(nu,nv,su_=6.,sv=6.,z0=0,h=5.,m="otelnou",grinzi=True,lipsa=0.):
    for i in range(nu+1):
        for j in range(nv+1):
            if R.random()<lipsa: continue
            x,y=(i-nu/2)*su_,(j-nv/2)*sv; K.box("st",x-.28,x+.28,y-.28,y+.28,z0,z0+h,m)
            if grinzi and i<nu and R.random()>=lipsa: K.box("gr",x,x+su_,y-.18,y+.18,z0+h-.55,z0+h,m)
            if grinzi and j<nv and R.random()>=lipsa: K.box("gr",x-.18,x+.18,y,y+sv,z0+h-.55,z0+h,m)
def macara(steag):
    """macara turn de 45 m; brațul e obiect separat, ca să se rotească"""
    e=Q.gol("mac"); K.ROOT=e; m="galben"; H=46
    for z in range(0,H,3):
        for a,b in((-1,-1),(1,-1),(1,1),(-1,1)):
            K.box("p",a*.9-.09,a*.9+.09,b*.9-.09,b*.9+.09,z,z+3,m); c,d=(-b,a); K.tube("d",(a*.9,b*.9,z),(c*.9,d*.9,z+3),.06,m,n=5,cap=False); K.tube("o",(a*.9,b*.9,z),(c*.9,d*.9,z),.06,m,n=5,cap=False)
    K.box("lest",-2.6,2.6,-2.6,2.6,0,1.1,"beton"); st=Q.uneste(e,"mac")
    e=Q.gol("brat"); K.ROOT=e; L=38
    for x in range(-12,L,3):
        for y in(-.6,.6): K.box("l",x,x+3,y-.07,y+.07,-.07,.07,m); K.tube("d",(x,y,0),(x+1.5,0,1.3),.05,m,n=5,cap=False); K.tube("d",(x+1.5,0,1.3),(x+3,y,0),.05,m,n=5,cap=False)
        K.box("s",x,x+3,-.07,.07,1.24,1.36,m)
    K.box("cg",-12,-8.5,-.9,.9,-2.2,.1,"beton"); K.box("cab",.6,2.2,.8,2.1,-2,-.1,"albs"); K.tube("vf",(0,0,0),(0,0,6),.14,m); K.tube("t",(0,0,6),(L*.72,0,1.3),.05,m,n=5); K.tube("t",(0,0,6),(-11,0,.4),.05,m,n=5); K.tube("cat",(0,0,6),(0,0,10.5),.05,"metal",n=6)
    w=3.6; h=2.2   # steagul țării care lucrează
    if steag=="ro": S=[("albas",0,w/3,0,h),("galbs",w/3,2*w/3,0,h),("rosus",2*w/3,w,0,h)]
    elif steag=="cs": S=[("albs",0,w,h/2,h),("rosus",0,w,0,h/2)]
    else: S=[("rosus",0,w,0,h)]
    for c,x0,x1,z0,z1 in S: K.box("stg",.1+x0,.1+x1,-.02,.02,8.2+z0,8.2+z1,c)
    if steag=="cs": K.add("tri",[(.1,-.04,8.2),(.1,-.04,8.2+h),(.1+w*.45,-.04,8.2+h/2),(.1,.04,8.2),(.1,.04,8.2+h),(.1+w*.45,.04,8.2+h/2)],[(0,2,1),(3,4,5)],"albas")
    br=Q.uneste(e,"brat"); K.ROOT=None; return st,br
def sarcina():
    e=Q.gol("sar"); K.ROOT=e; K.tube("cab",(0,0,0),(0,0,-19),.05,"cablu",n=5); K.box("gr",-3,3,-.2,.2,-20.4,-20,"otelnou"); [K.tube("ch",(0,0,-18.5),(s*2.4,0,-20),.03,"cablu",n=5) for s in(-1,1)]; m=Q.uneste(e,"sar"); K.ROOT=None; return m
DR=[(480,870,650,640,9),(650,640,435,430,7),(435,430,470,370,7),(650,640,800,560,8),(800,560,560,250,8),(560,250,455,170,8),(455,170,560,30,8),(-200,850,1500,890,12),(480,870,480,871,12)]
def pamant():
    m=K.mat("sol",(.2,.1,.05),.95); nt=m.node_tree; b=next(x for x in nt.nodes if x.type=="BSDF_PRINCIPLED"); vc=nod(nt,"ShaderNodeVertexColor",layer_name="k"); sp=nod(nt,"ShaderNodeSeparateColor"); nt.links.new(vc.outputs[0],sp.inputs[0]); g=nod(nt,"ShaderNodeNewGeometry"); W=nod(nt,"ShaderNodeValue"); W.name="G"
    def zg(s,d=8): n=nod(nt,"ShaderNodeTexNoise"); n.inputs["Scale"].default_value=s; n.inputs["Detail"].default_value=d; nt.links.new(g.outputs["Position"],n.inputs["Vector"]); return n.outputs[0]
    def rp(x,c1,c2,a=.36,z=.66): r=nod(nt,"ShaderNodeValToRGB"); r.color_ramp.elements[0].position=a; r.color_ramp.elements[1].position=z; r.color_ramp.elements[0].color=(*c1,1); r.color_ramp.elements[1].color=(*c2,1); nt.links.new(x,r.inputs[0]); return r.outputs[0]
    def mx(k,a,c): q=nod(nt,"ShaderNodeMix",data_type="RGBA"); nt.links.new(k,q.inputs["Factor"]); nt.links.new(a,q.inputs[6]); nt.links.new(c,q.inputs[7]); return q.outputs[2]
    ve=rp(zg(.05),(.022,.050,.014),(.065,.085,.026)); ro=mx(rp(zg(.012,5),(0,0,0),(.75,.75,.75),.42,.60),rp(zg(.045),(.20,.055,.022),(.36,.12,.05)),rp(zg(.09),(.40,.20,.11),(.30,.13,.065))); dr=rp(zg(.2),(.36,.17,.09),(.46,.27,.16))
    # frontul decopertat se întinde din centru odată cu timpul
    k=nod(nt,"ShaderNodeMath",operation="ADD"); nt.links.new(sp.outputs[0],k.inputs[0]); a=nod(nt,"ShaderNodeMath",operation="MULTIPLY_ADD"); nt.links.new(zg(.03),a.inputs[0]); a.inputs[1].default_value=.5; a.inputs[2].default_value=-.25; nt.links.new(a.outputs[0],k.inputs[1]); d=nod(nt,"ShaderNodeMath",operation="SUBTRACT"); nt.links.new(k.outputs[0],d.inputs[0]); s2=nod(nt,"ShaderNodeMath",operation="SUBTRACT"); s2.inputs[0].default_value=1.; nt.links.new(W.outputs[0],s2.inputs[1]); nt.links.new(s2.outputs[0],d.inputs[1]); r=nod(nt,"ShaderNodeMapRange",interpolation_type="SMOOTHSTEP"); r.inputs[1].default_value=-.05; r.inputs[2].default_value=.07; nt.links.new(d.outputs[0],r.inputs[0])
    c=mx(r.outputs[0],ve,ro); c=mx(sp.outputs[1],c,dr); nt.links.new(c,b.inputs["Base Color"]); bp=nod(nt,"ShaderNodeBump"); bp.inputs["Distance"].default_value=.5; nt.links.new(zg(.35),bp.inputs["Height"]); nt.links.new(bp.outputs[0],b.inputs["Normal"])
    n=420; q=1500; f1=lambda i:(lambda u:math.copysign(abs(u)**1.8,u)*q)(i/n*2-1); vv=[];cc=[]
    Q.URME[:]=[(*P(a,b_),*P(c_,d_),w) for a,b_,c_,d_,w in DR]
    for j in range(n+1):
        for i in range(n+1):
            x,y=f1(i),f1(j)-60; vv.append((x,y,hz(x,y) if y<620 else hz(x,y)*max(0,1-(y-620)/160)-max(0,y-620)*.03)); rr=math.hypot(x/330,(y-20)/330); cc+=[max(0,1.15-.62*rr),Q.drum(x,y),0,1]
    me=D.meshes.new("sol"); me.from_pydata(vv,[],[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)]); me.materials.append(m); a=me.color_attributes.new("k","FLOAT_COLOR","POINT"); a.data.foreach_set("color",cc); [setattr(p,"use_smooth",True) for p in me.polygons]; bpy.context.scene.collection.objects.link(D.objects.new("sol",me))
    ap=K.mat("marea",(.008,.075,.10),.22); b2=next(x for x in ap.node_tree.nodes if x.type=="BSDF_PRINCIPLED"); no=nod(ap.node_tree,"ShaderNodeTexNoise"); no.inputs["Scale"].default_value=.15; no.inputs["Detail"].default_value=6; ge=nod(ap.node_tree,"ShaderNodeNewGeometry"); ap.node_tree.links.new(ge.outputs["Position"],no.inputs["Vector"]); bu=nod(ap.node_tree,"ShaderNodeBump"); bu.inputs["Distance"].default_value=1.2; ap.node_tree.links.new(no.outputs[0],bu.inputs["Height"]); ap.node_tree.links.new(bu.outputs[0],b2.inputs["Normal"]); K.add("mare",[(-9000,560,-1.5),(9000,560,-1.5),(9000,16000,-1.5),(-9000,16000,-1.5)],[(0,1,2,3)],"marea"); return W
def scena():
    W=pamant(); ot="rugina" if AZI else "otelnou"; be="betonv" if AZI else "beton"; lp=.16 if AZI else 0.
    # decantoarele rotunde (~40 m)
    for k,(x,y) in enumerate([(643,43),(684,75),(728,30),(770,62),(810,97),(854,133),(893,173),(515,45),(470,95),(410,50),(375,10)]):
        def f():
            K.lathe("dec",0,0,[(0,.5),(19,.9),(19.2,.9),(19.2,4.2 if not AZI else 1.6),(20,4.2 if not AZI else 1.6),(20,-2)],be,48); K.tube("ax",(0,0,.5),(0,0,5.5),1.,be)
            if not AZI: K.box("punte",-19.6,19.6,-.7,.7,4.6,5.1,"otelnou")
        grup("decantor",f,*P(x,y),1.0+.16*k,.45)
    # coșurile
    ch=[grup("cos",coș,*P(x,y),t0,2.6,0) for x,y,t0 in((388,424,2.2),(658,481,2.7))]
    # halele cuptoarelor: schelete de oțel pe niveluri
    for n,(x,y,a,b,niv,t0) in enumerate([(362,338,9,3,5,2.1),(400,330,12,5,2,1.7),(668,318,5,2,4,2.6),(708,355,7,3,5,2.9),(620,490,10,6,3,2.3),(690,535,9,7,2,2.0),(470,430,8,8,1,1.4),(340,420,14,4,2,1.6),(465,600,8,14,2,1.9),(755,580,10,9,1,1.5),(640,190,18,3,3,2.4),(250,460,5,3,4,3.0),(285,480,6,3,3,3.2),(420,135,6,9,2,1.8),(525,160,3,11,2,2.2),(565,630,9,3,1,1.7)]):
        OCUP.append((P(x,y),a,b)); grup("placa",lambda:K.box("pl",-a*3-1.5,a*3+1.5,-b*3-1.5,b*3+1.5,-2.5,.5,be),*P(x,y),t0-.45,.3)
        viu=niv if not AZI or n in(0,2,3,10,11,12) else (1 if n%3 else 0)
        for z in range(viu): 
            c=P(x,y); grup("nivel",lambda:cadru(a,b,z0=0,h=5.4,m=ot,lipsa=lp),*c,t0+.28*z,.3,U,hz(*c)+.4+5.4*z)
            if not AZI and z<viu-1: grup("planseu",lambda:K.box("p",-a*3,a*3,-b*3,b*3*R.uniform(.2,1),5.25,5.42,"beton"),*c,t0+.28*z+.3,.15,U,hz(*c)+.4+5.4*z)
    # silozurile (12, ~14 m)
    for i in range(3):
        for j in range(4): c=loc(P(520,370),(j-1.5)*14.6,(i-1)*14.6+(7 if j%2 else 0)); grup("siloz",lambda:K.lathe("s",0,0,[(6.9,0),(6.9,24),(6.6,24.6),(0,27.5)] if not AZI or (i+j)%3 else [(6.9,0),(6.9,19),(6.6,19),(6.6,2),(0,2)],"silozn",28),*c,2.4+.1*(i*4+j),.4)
    # halele cu acoperiș
    for x,y,L,B,t0 in((845,632,92,42,1.2),(806,650,58,16,1.0),(848,686,32,16,1.1),(775,662,36,20,1.3),(925,562,62,62,1.5),(880,522,42,16,1.4),(730,620,20,9,1.2)):
        def f():
            h=8.5; K.box("z",-L/2,L/2,-B/2,B/2,-2,h,"betonv" if AZI else "albs"); m=max(1,round(B/16)); w=B/m
            for k in range(m): y0=-B/2+k*w; v=[(-L/2-.6,y0-.3,h),(-L/2-.6,y0+w/2,h+2.6),(-L/2-.6,y0+w+.3,h),(L/2+.6,y0-.3,h),(L/2+.6,y0+w/2,h+2.6),(L/2+.6,y0+w+.3,h)]; K.add("ac",v,[(0,1,4,3),(1,2,5,4),(0,2,1),(3,4,5)],"tabla2")
            for i in range(int(L/6)): [K.box("g",-L/2+2+i*6,-L/2+4.4+i*6,s*B/2-.05,s*B/2+.05,3,6,"geam") for s in(-1,1)]
        grup("hala",f,*P(x,y),t0,.35)
    # banda transportoare și conductele
    def banda():
        for i in range(34): K.box("pic",-100+i*6-.15,-100+i*6+.15,-.9,-.6,0,7,ot); K.box("pic",-100+i*6-.15,-100+i*6+.15,.6,.9,0,7,ot)
        K.box("b",-102,102,-1.3,1.3,7,7.3,ot); [K.tube("cd",(-102,y,7.9),(102,y,7.9),.42,"metal" if not AZI else "rugina",n=14) for y in(-.7,.5)]
    grup("banda",banda,*P(610,330),3.3,.6)
    MC=[]
    if not AZI:
        cam=Q.camion(); st={k:macara(k) for k in("ro","su","cs")}; sa=sarcina()
        for (x,y,k,a0,w) in((330,372,"ro",.4,.32),(735,330,"su",2.2,-.28),(560,470,"cs",3.6,.36),(700,470,"ro",5.,-.33),(610,150,"su",1.,.3),(430,560,"cs",4.2,-.3)):
            c=P(x,y); z=hz(*c); o=reg(Q.pune(st[k][0],*c,z,U),.9,.4); b=Q.pune(st[k][1],*c,z+46.6,a0); s=Q.pune(sa,*c,0,0); MC.append((o,b,s,a0,w,z+46.6,c))
        for i in range(26): MC.append((Q.pune(cam,0,0),"camion",i))
    if not AZI:
        def teava(): [K.tube("t",(-6,(i-j*.5)*1.25,.6+j*1.05),(6,(i-j*.5)*1.25,.6+j*1.05),.58,"otelnou" if R.random()<.4 else "metal",n=12) for j in range(3) for i in range(5-j)]
        def lazi(): [K.box("l",x*3.2,x*3.2+2.7,y*3.2,y*3.2+2.7,0,R.uniform(1.4,2.8),R.choice(["lemn","ocru","masina"])) for x in range(4) for y in range(3) if R.random()<.8]
        def gramada():
            v=[(0,0,3.4)];f=[]
            for k in range(1,6):
                for i in range(20): a=2*math.pi*i/20; q=k*1.5*(1+.18*noise.noise(V((math.cos(a)*1.5,math.sin(a)*1.5,k*.3)))); v.append((q*math.cos(a),q*math.sin(a),3.4*(1-(k/5)**1.1)+.25*noise.noise(V((q*math.cos(a),q*math.sin(a),0)))))
            f=[(0,1+i,1+(i+1)%20) for i in range(20)]+[(1+k*20+i,1+(k+1)*20+i,1+(k+1)*20+(i+1)%20,1+k*20+(i+1)%20) for k in range(4) for i in range(20)]; K.add("g",v,f,"galbs" if 0 else "sol2",True)
        Q.var("sol2",(.30,.13,.07),(.42,.24,.14),.4,.95); ms=[]
        for fn in(teava,lazi,gramada,gramada): e=Q.gol("dep"); K.ROOT=e; fn(); ms.append(Q.uneste(e,"dep")); K.ROOT=None
        k=0
        while k<330:
            x,y=R.gauss(20,150),R.gauss(20,150)
            if Q.drum(x,y)>.15 or math.hypot(x/300,y/300)>.85 or any(abs((x-c[0])*cu+(y-c[1])*su)<a*3+9 and abs(-(x-c[0])*su+(y-c[1])*cu)<b*3+9 for c,a,b in OCUP): continue
            reg(Q.pune(ms[k%4],x,y,hz(x,y),U+R.choice([0,1.571])+R.uniform(-.08,.08),R.uniform(.7,1.3)),R.uniform(.7,3.6),.25); k+=1
    # vegetația
    T=[Q.tufa(i,2.6,"frunza2" if i%2 else "frunza") for i in range(5)]; Pm=[Q.palmier(i) for i in range(3)]; cam0=V((250,-145)) if AZI else V((-190,-330)); n=0; VG=[]
    lim=7600 if AZI else 6200
    while n<lim:
        x,y=R.uniform(-620,700),R.uniform(-420,560); d=math.hypot(x/330,(y-20)/330)
        if Q.drum(x,y)>.12: continue
        if not AZI and d<.95+.25*noise.noise(V((x*.01,y*.01,2))): 
            if R.random()<.72: continue
            o=Q.pune(T[n%5],x,y,hz(x,y)-.6,R.uniform(0,6.28),R.uniform(1.2,2.6)); VG.append((o,.15+.9*d+R.uniform(0,.25))); n+=1; continue
        if AZI and d<.85 and R.random()<.22: continue
        if (V((x,y))-cam0).length<46: continue
        q=R.random()
        o=Q.pune(Pm[n%3],x,y,hz(x,y)-.2,R.uniform(0,6.28),R.uniform(.7,1.1)) if q<.03 else Q.pune(T[n%5],x,y,hz(x,y)-.8,R.uniform(0,6.28),R.uniform(1.5,3.4)); n+=1
    if AZI:   # liane pe primele niveluri și pe baza coșurilor
        for i in range(520):
            x,y=R.choice([(362,338),(668,318),(708,355),(640,190),(250,460),(285,480),(388,424),(658,481),(520,370)]); c=P(x,y); a=R.uniform(0,6.28); d=abs(R.gauss(0,1))*(16 if (x,y) not in((388,424),(658,481)) else 6.5); xx,yy=c[0]+d*math.cos(a),c[1]+d*math.sin(a); Q.pune(T[i%5],xx,yy,hz(xx,yy)+abs(R.gauss(0,5)),a,R.uniform(.5,1.4))
    return W,MC,VG
def lumina():
    sc=bpy.context.scene; w=D.worlds.new("w"); sc.world=w; w.use_nodes=True; t=w.node_tree; b=next(n for n in t.nodes if n.type=="BACKGROUND"); el=math.radians(3.2 if AZI else 27); az=math.radians(292 if AZI else 118)
    sk=nod(t,"ShaderNodeTexSky"); sk.sky_type="MULTIPLE_SCATTERING" if "MULTIPLE_SCATTERING" in sk.bl_rna.properties["sky_type"].enum_items else "NISHITA"; sk.sun_elevation=el; sk.sun_rotation=az; sk.sun_disc=AZI; sk.sun_size=.016; sk.sun_intensity=.25; b.inputs[1].default_value=.42 if AZI else .15
    tc=nod(t,"ShaderNodeTexCoord"); sp=nod(t,"ShaderNodeSeparateXYZ"); t.links.new(tc.outputs["Generated"],sp.inputs[0]); mz=nod(t,"ShaderNodeMath",operation="MAXIMUM"); mz.inputs[1].default_value=.045; t.links.new(sp.outputs[2],mz.inputs[0]); dv=nod(t,"ShaderNodeVectorMath",operation="DIVIDE"); t.links.new(tc.outputs["Generated"],dv.inputs[0]); t.links.new(mz.outputs[0],dv.inputs[1]); mp=nod(t,"ShaderNodeMapping"); mp.name="NM"; mp.inputs["Scale"].default_value=(1,1.4,0); t.links.new(dv.outputs[0],mp.inputs[0]); ns=nod(t,"ShaderNodeTexNoise"); ns.inputs["Scale"].default_value=.55; ns.inputs["Detail"].default_value=12; t.links.new(mp.outputs[0],ns.inputs["Vector"]); rg=nod(t,"ShaderNodeMapRange",interpolation_type="SMOOTHSTEP"); rg.inputs[1].default_value=.46; rg.inputs[2].default_value=.72; rg.inputs[4].default_value=.85; t.links.new(ns.outputs[0],rg.inputs[0]); mx=nod(t,"ShaderNodeMix",data_type="RGBA"); fd=nod(t,"ShaderNodeMapRange",interpolation_type="SMOOTHSTEP"); fd.inputs[1].default_value=.06; fd.inputs[2].default_value=.22; t.links.new(sp.outputs[2],fd.inputs[0]); mm=nod(t,"ShaderNodeMath",operation="MULTIPLY"); t.links.new(rg.outputs[0],mm.inputs[0]); t.links.new(fd.outputs[0],mm.inputs[1]); t.links.new(mm.outputs[0],mx.inputs["Factor"]); t.links.new(sk.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(1.9,.72,.42,1) if AZI else (6.4,6.,5.6,1); t.links.new(mx.outputs[2],b.inputs[0])
    l=D.lights.new("soare","SUN"); l.energy=2.6 if AZI else 4.; l.color=(1,.52,.28) if AZI else (1,.92,.80); l.angle=.01; o=D.objects.new("soare",l); d=V((math.sin(az)*math.cos(el),math.cos(az)*math.cos(el),math.sin(el))); o.rotation_euler=d.to_track_quat("Z","Y").to_euler(); sc.collection.objects.link(o)
    # ceața depărtării
    m=D.materials.new("ceata"); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); ou=nod(nt,"ShaderNodeOutputMaterial"); v=nod(nt,"ShaderNodeVolumeScatter"); v.inputs["Color"].default_value=(1,.86,.78,1) if AZI else (.86,.93,1,1); v.inputs["Density"].default_value=.00050 if AZI else .00007; v.inputs["Anisotropy"].default_value=.4; nt.links.new(v.outputs[0],ou.inputs["Volume"]); bpy.ops.mesh.primitive_cube_add(size=1,location=(0,300,140)); bpy.context.object.scale=(5000,4600,330); bpy.context.object.data.materials.append(m)
def main():
    fr=os.environ.get("FR","1"); a,b=(int(v) for v in(fr.split("-") if "-" in fr else(fr,fr))); W_,H_=(int(v) for v in os.environ.get("SB_RES","1920x1080").split("x")); out=os.environ.get("SB_OUT","/tmp/m3/"); os.makedirs(out,exist_ok=True)
    if VERT: W_,H_=min(W_,H_),max(W_,H_)
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; materiale(); G,MC,VG=scena(); lumina()
    c=D.cameras.new("c"); co=D.objects.new("c",c); sc.collection.objects.link(co); sc.camera=co; c.clip_end=20000
    r=sc.render; r.engine="CYCLES"; y=sc.cycles; y.device="CPU"; y.samples=int(os.environ.get("SB_SAMPLES","44")); y.use_adaptive_sampling=True; y.adaptive_threshold=.03; y.use_denoising=True; y.denoiser="OPENIMAGEDENOISE"; y.max_bounces=4; y.volume_bounces=0; y.sample_clamp_indirect=3; r.use_persistent_data=True; r.resolution_x,r.resolution_y=W_,H_; r.fps=30; r.image_settings.file_format="JPEG"; r.image_settings.quality=95; sc.view_settings.view_transform="AgX"; sc.view_settings.look="AgX - Medium High Contrast"; sc.view_settings.exposure=-.55 if AZI else 0.
    ruta=[P(480,870),P(650,640),P(800,560),P(560,250),P(455,170)]
    def pe(s):
        for p,q in zip(ruta,ruta[1:]):
            L=math.dist(p,q)
            if s<L: return (p[0]+(q[0]-p[0])*s/L,p[1]+(q[1]-p[1])*s/L,math.atan2(q[1]-p[1],q[0]-p[0]))
            s-=L
        return None
    for f in range(a,b+1):
        sc.frame_set(f); t=(f-1)/30+(3.4 if VARI and not AZI else 0); G.outputs[0].default_value=1. if not AZI else -.55
        if not AZI: G.outputs[0].default_value=min(1.,.02+.62*ss(t/1.9)+.30*ss((t-1)/3))
        for o,t0,d in OB:
            k=1 if AZI else ss((t-t0)/d); o.hide_render=k<=.002; o.scale=(o.scale[0],o.scale[1],max(.002,k)*(o.scale[0] if o.name.startswith('dep') else 1))
        for o,t0 in VG: k=1-ss((t-t0*1.3)/.3); o.hide_render=k<.02; o.scale=(o.scale[0],o.scale[1],max(.02,k)*2.)
        for q in MC:
            if q[1]=="camion":
                o,_,i=q; s=(i*37+t*46)%960; g=pe(s); o.hide_render=g is None or t<.5
                if g: o.location=(g[0]+3*math.sin(g[2]),g[1]-3*math.cos(g[2]),hz(g[0],g[1])+.1); o.rotation_euler=(0,0,g[2]+math.pi)
            else:
                o,br,s,a0,w,z,c0=q; k=ss((t-.9)/.4); br.hide_render=s.hide_render=k<.99; an=a0+w*2.2*t; br.rotation_euler=(0,0,an); rr=22+8*math.sin(t*1.3+a0); s.location=(c0[0]+rr*math.cos(an),c0[1]+rr*math.sin(an),z); s.rotation_euler=(0,0,an*1.7)
        if not AZI: u=ss(t/6); p=mix((-235,-330,150),(-120,-352,176),u); to=mix((10,20,8),(25,30,22),u); c.lens=26
        else: u=t/5.5; p=mix((262,-150,27),(236,-139,33),u); to=mix((-70,-2,47),(-70,-6,49),u); c.lens=25
        if VARI:
            q=(t-(3.4 if not AZI else 0))/5; CAM={("",1):0}
            p0,p1,q0,q1,ln={"r2":((70,-430,215),(25,-415,200),(-10,10,0),(-14,14,0),31),"r3":((-360,215,30),(-332,205,31),(10,-10,38),(4,-10,40),38),"r4":((150,330,46),(128,318,44),(-40,-10,34),(-46,-14,36),40),"c2":((-95,-235,19),(-60,-232,21),(20,40,22),(28,40,24),25)}[("r" if AZI else "c")+VARI]
            p=mix(p0,p1,ss(q)); to=mix(q0,q1,ss(q)); c.lens=ln; sc.view_settings.exposure={"2":.35,"4":-.1}.get(VARI,-.5) if AZI else sc.view_settings.exposure
        sc.world.node_tree.nodes["NM"].inputs["Location"].default_value=(t*(.22 if not AZI else .02),0,0)
        co.location=p; d=V(to)-V(p)
        if not AZI and not VARI: h=V((d.x,d.y,0)); c.shift_y=(d.z/h.length)*c.lens/c.sensor_width; d=h          # camera la orizontală + shift: coșurile rămân drepte
        co.rotation_euler=d.to_track_quat("-Z","Y").to_euler(); r.filepath=f"{out}/{NUME}_{f:04d}.jpg"; bpy.ops.render.render(write_still=True)
if __name__=="__main__": main()
