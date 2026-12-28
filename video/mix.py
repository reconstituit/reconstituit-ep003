"""python video/mix.py <core> <voce_dir> <sfx_dir> <out.wav>: voce, dialoguri, muzică puțină, efecte foarte discrete, -14 LUFS"""
import sys,os,subprocess,numpy as np,pyloudnorm as pyln
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve
from scipy.io import wavfile
HERE=os.path.dirname(os.path.abspath(__file__)); CORE,VD,SD,OUT=sys.argv[1:5]; sys.path[:0]=[HERE,CORE+"/sound"]
import tl,heist_tracks as HT,voice_chain as VC
SR=44100; L,SH,TOT=tl.build(); N=int(TOT/tl.FPS*SR); START={x["id"]:x["t0"]/tl.FPS for x in SH}; END={x["id"]:x["t1"]/tl.FPS for x in SH}
def load(p): return np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",p,"-ac","1","-ar",str(SR),"-f","f32le","-"]),np.float32).astype(np.float64)
def loud(x):
    e=np.sqrt(np.convolve(x*x,np.ones(2205)/2205,"same")); q=e[e>e.max()*.12]; return 20*np.log10(np.sqrt(np.mean(q**2))+1e-9)
def put(b,x,t,g=1.):
    i=int(t*SR); 
    if i<0: x=x[-i:]; i=0
    n=min(len(x),len(b)-i); 
    if n>0: b[i:i+n]+=x[:n]*g
def fades(x,a,b):
    x=x.copy(); a=int(a*SR); b=int(b*SR)
    if a: x[:a]*=.5-.5*np.cos(np.linspace(0,np.pi,a))
    if b: x[-b:]*=.5+.5*np.cos(np.linspace(0,np.pi,b))
    return x
rng=np.random.default_rng(3); ir=rng.normal(size=int(.35*SR))*np.exp(-np.linspace(0,7,int(.35*SR))); ir=sosfilt(butter(2,[250,4500],"bandpass",fs=SR,output="sos"),ir); ir/=np.sqrt((ir**2).sum())
voice=np.zeros(N); act=np.zeros(N)
for k,v in tl.V.items():
    p=f"{VD}/{k}.mp3"
    if not os.path.exists(p): print("lipsă voce",k); continue
    x=VC.chain(load(p),SR).astype(np.float64)
    if k in("X1","X2","X3","d4","f4","i2"):   # vocile personajelor: stație, televizor sau încăperea lor
        if k in("X3","i2"): x=sosfilt(butter(4,[380,3000],"bandpass",fs=SR,output="sos"),x); x=np.tanh(x*(3.2 if k=='X3' else 1.6))/(2.2 if k=='X3' else 1.4); x+=rng.normal(size=len(x))*(.0035 if k=='X3' else .0008)
        else: x=x+fftconvolve(x,ir)[:len(x)]*(.16 if k in('d4','f4') else .05)
        x*=10**((-20.5-loud(x))/20)
    t=L[k][0]; put(voice,x,t); i=int(t*SR); act[i:i+len(x)]=1
vl=pyln.Meter(SR).integrated_loudness(voice); voice*=10**((-16-vl)/20)
# ---- muzica: doar în momentele tensionate
mus=np.zeros(N); M=[("clockwork",L["a3"][0]-.2,L["T"][0]+4.3,2.2,3.0,0),("spy_wire",L["b8"][0]+.4,L["c1"][0]+1.5,3.,3.,-2),("clockwork",L["c4a"][0]-.2,L["d1"][0]+1.2,2.5,2.5,-1),("memory_piano",L["e4"][0]-.2,L["e6"][0]+3.,2.5,3.,-1),
 ("spy_wire",L["f5"][0]-.3,L["f6"][0]+4.,2.5,2.5,0),("clockwork",L["g7"][0]-.2,L["g10"][0]+6.,2.2,2.5,0),("vault_run",L["h4"][0]+2.,L["h8"][0]+3.,2.5,3.,-2),("memory_piano",L["h13"][0]-.3,L["i1"][0]+3.5,2.5,3.,-1),("spy_wire",L["j1"][0],L["j3a"][0]+4.6,3.,3.,0),("memory_piano",L["k9"][0],TOT/30-.1,3.,4.5,0)]
for n,a,b,fi,fo,g in M:
    x=getattr(HT,n)(b-a+8)[:int((b-a)*SR)]; x=x*10**((-20-pyln.Meter(SR).integrated_loudness(x))/20); put(mus,fades(x,fi,fo),a,10**(g/20)); print("muzică",n,round(a,1),round(b,1))
s=np.ones(int(.5*SR))/int(.5*SR); du=fftconvolve(act,s,"same").clip(0,1); mus*=10**((-15.5+5.5*(1-du))/20)
# ---- lovituri joase
def hit(f0=62,f1=31,d=2.6): t=np.arange(int(d*SR))/SR; f=f1+(f0-f1)*np.exp(-t*7); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*2.1)*np.minimum(1,t/.008)
sfx=np.zeros(N)
for t,g in((START["r_deschis"],.24),(L["T"][0]+.45,.34),(START["n80"]+1.4,.20),(START["harta3"]+1.2,.18),(START["doua"]+2.0,.22),(START["varste"]+2.5,.16),(START["n1"]+.3,.16),(L["j3a"][0]+1.0,.16)): put(sfx,hit(),t,g)
# ---- trenul: se aude clar în pauze și coboară sub voce
tren=np.zeros(N)
for n,s_,o,dur,lv in (("train_brake","r_gara",0,4.6,-19),("diesel_idle","r_gara",2.6,6.5,-25),("summer_field","a2_walk",0,8,-31),("train_ride","r_titlu",-.3,6.,-22),("train_ride","harta1",0,4.2,-28),("diesel_idle","b3a",0,6,-31),
 ("night_crickets","b5_hand",0,9,-31),("night_crickets","ep002_inchisa_noapte_1080",0,22,-30),("diesel_idle","ep002_inchisa_noapte_1080",0,9,-33),("train_brake","r_predeal",-.6,3.2,-24),("night_crickets","r_predeal",1.5,4,-32),("train_pass","r_cimpie",-.3,4.6,-17),("train_ride","harta2",0,3,-25),("coupling","r_schimb",.3,2.6,-20),("diesel_idle","r_schimb",0,3,-26),
 ("train_brake","r_stanesti",0,4.2,-20),("summer_field","d6_field",0,9,-31),("diesel_idle","r_giurgiu2",0,4,-26),("train_ride","opriri",0,9,-29),("summer_field","d1_cans",0,9,-31),("train_ride","d8_jump",-.2,4.6,-21),("train_ride","d8_throw",0,3,-27),("train_ride","sud",0,7,-27),("train_ride","harta3",0,4.6,-26),("train_pass","r_trece",-.2,5.2,-18),
 ("summer_field","r_chitila",0,8,-33),("diesel_idle","r_chitila",0,8,-31),("summer_field","ep002_deschisa_zi_1080",0,20,-31),("train_ride","peste100",0,4.4,-24),("summer_field","r_final",0,6.5,-31)):
    t0=(L[s_][0] if s_ in L else START[s_])+o; x=load(f"{SD}/{n}.mp3"); need=int(dur*SR)
    while len(x)<need: h=min(len(x)//3,SR); x=np.concatenate([x[:-h],x[-h:]*np.linspace(1,0,h)+x[:h]*np.linspace(0,1,h),x[h:]])
    x=fades(x[:need],.5 if "ride" in n or "field" in n or "cricket" in n or "idle" in n else .12,min(1.3,dur/3)); put(tren,x,t0,10**((lv-loud(x))/20))
tren*=10**(-7.5*du/20)
# ---- efecte: nume, plan, decalaj, nivel dB (vocea e la -16)
F=[("steps_ballast","a2_walk",0,-27),("wire_snap","r_sigiliu_rupt",.05,-31),("wagon_door","r_deschis",0,-28),("paper","a6_map",.4,-37),("tick","racheta",.5,-38),("cart","b2_load",0,-31),("paper","b2_papers",.3,-36),("wagon_door","b4_door",0,-24),("tick","b5_hand",1.6,-33),("steps_ballast","b6_patrol",0,-30),
("steps_ballast","d1_cans",0,-29),("whoosh","t_none",0,-40),("cabinet","d3_mec",.2,-41),("car_gravel","d7_road",0,-39),("van_pass","d7_heli",0,-36),("steps_ballast","d8_jump",0,-29),("crate_ballast","d8_throw",1.1,-27),("furnace","e1_press",0,-36),("camera_flash","e2_mic",.4,-34),("camera_flash","e2_mic",1.3,-37),("camera_flash","e2_mic",2.0,-35),
("paper","e3_paper",.4,-32),("paper","e4_paper",.4,-32),("paper","e5_paper",.3,-32),("phone_line","e7_fax",0,-37),("cell_door","f1_row",.1,-37),("steps_leaves","g1_search",0,-33),("police_radio","g1_search",1.6,-39),("steps_leaves","g2_well",0,-37),("steps_leaves","g4_bush",0,-33),("sack","g4_sack",0,-34),("police_radio","x3_radio",-.3,-35),("steps_leaves","g6_detector",0,-36),("steps_leaves","g6_hands",0,-34),
("steps_leaves","h1_raid",0,-31),("raid_shouts","h1_raid",0,-39),("steps_ballast","h5_feet",0,-29),("wire_snap","h6_wire",.5,-28),("hammer_crate","h8_hammer",.3,-24),("cart","h9_cart",0,-26),("sack","i4_sack",.2,-33),("steps_leaves","i5_drag",0,-34),("steps_ballast","k1_mec",0,-33),("steps_leaves","k3_corr",0,-38),("paper","k4_archive",.4,-36),("rain_soft","k8_water",0,-40),("whoosh","end2",0,-38)]
for f0 in (22,66,100,126): F.append(("crate_ballast","r_cade",f0/30+.28,-21))
F=[q for q in F if q[1] in START]
for n,s_,o,lv in F:
    x=load(f"{SD}/{n}.mp3"); mx=END[s_]-START[s_]-o+.45; x=x[:int(max(.4,mx)*SR)]; x=fades(x,.05 if n not in("wire_snap","breach","pistol_drop","tick","camera_flash","crate_ballast","hammer_crate","coupling") else .003,min(.6,len(x)/SR/3)); g=10**((lv-loud(x))/20); pk=np.abs(x).max()*g
    if pk>.22: g*=.22/pk
    put(sfx,x,START[s_]+o,g)
# aer de noapte, abia perceptibil, ca să nu existe liniște digitală
air=sosfilt(butter(2,[90,900],"bandpass",fs=SR,output="sos"),rng.normal(size=N)); air*=10**(-61/20)/np.sqrt(np.mean(air**2))
st=np.stack([voice+mus+sfx+tren+air]*2,1); w=int(.011*SR); m2=np.roll(mus+.6*sfx+.7*tren,w); m2=sosfilt(butter(1,300,"highpass",fs=SR,output="sos"),m2)*.35; st[:,0]+=m2; st[:,1]-=m2
st=fades(st[:,0],.05,.8)[:,None]*[1,0]+fades(st[:,1],.05,.8)[:,None]*[0,1]
me=pyln.Meter(SR); st*=10**((-14-me.integrated_loudness(st))/20); c=10**(-2.4/20)
for _ in range(2):
    pk=np.abs(st).max(1); g=np.minimum(1,c/np.maximum(pk,1e-9)); from scipy.ndimage import minimum_filter1d,uniform_filter1d
    g=uniform_filter1d(minimum_filter1d(g,441),441); st*=g[:,None]; st*=10**((-14-me.integrated_loudness(st))/20)
st=np.clip(st,-c,c); print("LUFS",round(me.integrated_loudness(st),2),"vârf",round(20*np.log10(np.abs(st).max()),2),"durată",round(len(st)/SR,2))
wavfile.write(OUT,SR,(st*32767).astype(np.int16))
for n,b in(("voce",voice),("muzică",mus),("efecte",sfx),("tren",tren)): print(n,"LUFS",round(me.integrated_loudness(b),1))
