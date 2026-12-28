"""python video/hd.py <part> <of>: pentru 4K, clarifică imaginile folosite de partea dată (Real-ESRGAN x4v3, 60% + 40% Lanczos) -> $ASSETS/hd_*"""
import sys,os,time,urllib.request,cv2,numpy as np,torch,torch.nn as nn
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); os.environ["SCALE"]="1"
import fx,tl
_,SH,TOT=tl.build(); p,n=int(sys.argv[1]),int(sys.argv[2]); a,b=TOT*p//n,TOT*(p+1)//n
class Net(nn.Module):
    def __init__(s,nf=64,nc=32,up=4):
        super().__init__(); s.body=nn.ModuleList([nn.Conv2d(3,nf,3,1,1),nn.PReLU(nf)])
        for _ in range(nc): s.body.append(nn.Conv2d(nf,nf,3,1,1)); s.body.append(nn.PReLU(nf))
        s.body.append(nn.Conv2d(nf,3*up*up,3,1,1)); s.up=nn.PixelShuffle(up)
    def forward(s,x):
        o=x
        for m in s.body: o=m(o)
        return s.up(o)+nn.functional.interpolate(x,scale_factor=4,mode="nearest")
urllib.request.urlretrieve("https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.5.0/realesr-general-x4v3.pth","/tmp/m.pth")
net=Net(); net.load_state_dict(torch.load("/tmp/m.pth",map_location="cpu")["params"]); net.eval(); torch.set_num_threads(os.cpu_count()); bf="avx512_bf16" in open("/proc/cpuinfo").read()
P={fx.paths(x["id"],x["o"])[0] for x in SH if x["kind"] in("i","v0") and x["t0"]<b and x["t1"]>a}
T,M=384,16
for f in sorted(P):
    t0=time.time(); im=cv2.imread(f); h,w=im.shape[:2]; rgb=im[...,::-1]; out=np.zeros((h*4,w*4,3),np.uint8); pad=np.pad(rgb,((M,M),(M,M),(0,0)),"reflect")
    for y in range(0,h,T):
        for x in range(0,w,T):
            hh,ww=min(T,h-y),min(T,w-x); q=torch.from_numpy(pad[y:y+hh+2*M,x:x+ww+2*M].copy()).permute(2,0,1)[None].float()/255
            with torch.inference_mode(), torch.autocast("cpu",dtype=torch.bfloat16,enabled=bf): o=net(q)
            out[y*4:(y+hh)*4,x*4:(x+ww)*4]=(o[0].float().clamp(0,1).permute(1,2,0).numpy()*255).round().astype(np.uint8)[M*4:(M+hh)*4,M*4:(M+ww)*4]
    A=cv2.resize(out,(4096,2304),interpolation=cv2.INTER_AREA)[...,::-1]; B=cv2.resize(im,(4096,2304),interpolation=cv2.INTER_LANCZOS4); q=fx.hd(f); os.makedirs(os.path.dirname(q),exist_ok=True)
    cv2.imwrite(q,cv2.addWeighted(np.ascontiguousarray(A),.6,B,.4,0),[1,96]); print(f,round(time.time()-t0),flush=True)
