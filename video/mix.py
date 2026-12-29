"""python video/mix.py <core> <voce_dir> <sfx_dir> <out.wav>: voce, muzică de acțiune (ADR 007), efecte foarte discrete, -14 LUFS"""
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
    if k not in L or not os.path.exists(p): print("lipsă voce",k); continue
    x=VC.chain(load(p),SR).astype(np.float64); t=L[k][0]; put(voice,x,t); i=int(t*SR); act[i:i+len(x)]=1
vl=pyln.Meter(SR).integrated_loudness(voice); voice*=10**((-16-vl)/20)
# ---- muzica: de acțiune, pe cea mai mare parte a filmului (ADR 007)
mus=np.zeros(N); A=lambda k:L[k][0]; Z=lambda k:sum(L[k])
M=[("vault_run",A("a1")-.2,A("T")+4.6,1.2,3.,1),("clockwork",A("b1")-.2,A("b4")-.3,2.,1.5,0),("spy_wire",A("b6")-.2,A("b10"),2.,2.5,0),("spy_wire",A("c1")-.2,A("c4b"),2.,2.,0),("vault_run",A("c5")-.2,A("c9"),2.,2.5,0),
 ("clockwork",A("d1")-.2,A("d5")+1.,2.,2.,0),("spy_wire",A("d7")-.2,A("d10")-.1,2.,1.,0),("clockwork",A("e1")-.3,A("e4")-.1,1.5,1.,1),("vault_run",A("e4b")-.1,A("e7")+.1,.8,.4,2.5),("vault_run",A("e8")+1.2,A("e12")-.2,2.,3.,0),
 ("spy_wire",A("f3")-.2,A("f8")+1.,2.,2.5,0),("clockwork",A("f8b")-.2,A("g1")-.2,2.,1.5,1),("vault_run",A("g3")-.2,A("g6")-.2,2.,2.5,-1),("clockwork",A("h4")-.2,A("h6")-.1,2.,.8,1),("vault_run",A("h6")+2.6,A("h9")-.3,1.5,3.,0),("memory_piano",A("h9")-.2,TOT/30-.1,2.5,4.5,0)]
for n,a,b,fi,fo,g in M:
    x=getattr(HT,n)(b-a+8)[:int((b-a)*SR)]; x=x*10**((-20-pyln.Meter(SR).integrated_loudness(x))/20); put(mus,fades(x,fi,fo),a,10**(g/20)); print("muzică",n,round(a,1),round(b,1))
s=np.ones(int(.5*SR))/int(.5*SR); du=fftconvolve(act,s,"same").clip(0,1); mus*=10**((-12.5+4.5*(1-du))/20)
# ---- lovituri joase
def hit(f0=62,f1=31,d=2.6): t=np.arange(int(d*SR))/SR; f=f1+(f0-f1)*np.exp(-t*7); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*2.1)*np.minimum(1,t/.008)
def hit(f0=62,f1=31,d=2.6): t=np.arange(int(d*SR))/SR; f=f1+(f0-f1)*np.exp(-t*7); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*2.1)*np.minimum(1,t/.008)
sfx=np.zeros(N)
def bp(x,a,b): return sosfilt(butter(2,[a,b],"bandpass",fs=SR,output="sos"),x)
def valuri(d): t=np.arange(int(d*SR))/SR; e=.35+.65*(.5+.5*np.sin(2*np.pi*t/6.3-1.2))**2; return bp(rng.normal(size=len(t)),120,2600)*e
def jet(d): t=np.arange(int(d*SR))/SR; e=np.exp(-((t-d*.45)/(d*.28))**2); return bp(rng.normal(size=len(t)),60,900)*e
def bubuit(d=4.): t=np.arange(int(d*SR))/SR; x=sosfilt(butter(2,150,fs=SR,output="sos"),rng.normal(size=len(t))); return x*np.exp(-t*1.5)*np.minimum(1,t/.02)
def oras(d): return bp(rng.normal(size=int(d*SR)),180,1400)
def at(k,o=0.): return (START[k] if k in START else L[k][0])+o
for t,g in((at("cifre",.3),.26),(at("T",.45),.34),(at("trei",.1),.30),(at("ordin",.1),.30),(at("basme",.6),.16),(at("b_dark",.4),.20),(at("lipsa",.6),.16),(at("cercuri",.6),.16),(at("iminent",.45),.24),(at("congres",1.5),.28),(at("ruine",1.2),.18)): put(sfx,hit(),t,g)
# impactul: bubuituri îndepărtate, ca auzite din oraș, fără să imite o filmare
for o,g in((.15,.30),(.9,.18),(1.35,.22),(2.2,.16)): x=bubuit(); put(sfx,x/np.abs(x).max(),at("m_impact",2.0+o),g)
for q,o in enumerate((.3,.95,1.5,2.3,2.8,3.4)): x=bubuit(2.6); put(sfx,x/np.abs(x).max(),at("e_window",o),(.11,.08,.10,.07,.09,.06)[q])
# ambianțe sintetizate: nume, plan, decalaj, durată, nivel
for fn,s_,o,d,lv in ((valuri,"c_strait",-.2,5.4,-27),(valuri,"b_tanker",0,5,-33),(valuri,"b_mex",0,3.4,-31),(valuri,"c_wave",0,2.,-31),(valuri,"h_malecon",0,4,-31),(valuri,"y_girona",0,3.6,-29),(valuri,"y_wait",0,4,-35),(jet,"y_takeoff",-.3,3.6,-23),(jet,"m_zbor",-.2,3.8,-30),(jet,"m_bomba",-.2,5,-31),(valuri,"d_guard",0,4,-32),(valuri,"d_storm",0,4.,-28),(valuri,"f_fog",0,4,-33),(jet,"d_carrier",0,4.6,-34),(jet,"kc_aterizare",-.4,4.,-27),(jet,"e_fighters",-.6,5.,-25),(jet,"f35_real",-.3,4,-30),(jet,"gbu_f22",-.3,3.5,-31),(jet,"f35_a",-.4,4.5,-29),(oras,"b_queue",0,4,-37),(oras,"e_dawn",0,4.6,-39),(oras,"e_dawn2",0,3.4,-37),(oras,"d_xmas",0,3.2,-38),(oras,"g_crowd",0,4,-35)):
    if s_ in START or s_ in L: x=fades(fn(d),.6,.9); put(sfx,x,at(s_,o),10**((lv-loud(x))/20))
F=[("paper","a_order",.2,-32),("tick","y_clock",.3,-34),("tick","calendar",1.2,-32),("paper","y_folder",.6,-32),("paper","y_hand",.7,-33),("night_crickets","y_light",0,-34),("paper","c_file",.3,-33),("cabinet","f_papers",.2,-34),("phone_line","a_phone",0,-37),("tick","ceas",.4,-34),("tick","ordin",.1,-32),("night_crickets","b_dark",0,-34),("night_crickets","b_caracas",0,-35),("night_crickets","b_candle",0,-36),("paper","d_news",.2,-33),("paper","d_print",.2,-35),("paper","d_read",.4,-35),("steel_door","e_door",0,-30),("wagon_door","b_valve",.2,-36),("camera_flash","of_alba",.2,-34),("camera_flash","of_torpila",.1,-35),("camera_flash","of_sat",.1,-35),("cabinet","g_files",.2,-36),("phone_line","e_ring",0,-34),("wind_forest","g_flags",0,-34),("steps_ballast","f_gate",0,-37),("whoosh","inapoi",.2,-34),("whoosh","end2",0,-38)]
F=[q for q in F if q[1] in START]
for n,s_,o,lv in F:
    x=load(f"{SD}/{n}.mp3"); mx=END[s_]-START[s_]-o+.45; x=x[:int(max(.4,mx)*SR)]; x=fades(x,.05 if n not in("wire_snap","breach","pistol_drop","tick","camera_flash","crate_ballast","hammer_crate","coupling") else .003,min(.6,len(x)/SR/3)); g=10**((lv-loud(x))/20); pk=np.abs(x).max()*g
    if pk>.22: g*=.22/pk
    put(sfx,x,START[s_]+o,g)
# aer de noapte, abia perceptibil, ca să nu existe liniște digitală
air=sosfilt(butter(2,[90,900],"bandpass",fs=SR,output="sos"),rng.normal(size=N)); air*=10**(-61/20)/np.sqrt(np.mean(air**2))
st=np.stack([voice+mus+sfx+air]*2,1); w=int(.011*SR); m2=np.roll(mus+.6*sfx,w); m2=sosfilt(butter(1,300,"highpass",fs=SR,output="sos"),m2)*.35; st[:,0]+=m2; st[:,1]-=m2
st=fades(st[:,0],.05,.8)[:,None]*[1,0]+fades(st[:,1],.05,.8)[:,None]*[0,1]
me=pyln.Meter(SR); st*=10**((-14-me.integrated_loudness(st))/20); c=10**(-2.4/20)
for _ in range(2):
    pk=np.abs(st).max(1); g=np.minimum(1,c/np.maximum(pk,1e-9)); from scipy.ndimage import minimum_filter1d,uniform_filter1d
    g=uniform_filter1d(minimum_filter1d(g,441),441); st*=g[:,None]; st*=10**((-14-me.integrated_loudness(st))/20)
st=np.clip(st,-c,c); print("LUFS",round(me.integrated_loudness(st),2),"vârf",round(20*np.log10(np.abs(st).max()),2),"durată",round(len(st)/SR,2))
wavfile.write(OUT,SR,(st*32767).astype(np.int16))
for n,b in(("voce",voice),("muzică",mus),("efecte",sfx)): print(n,"LUFS",round(me.integrated_loudness(b),1))
