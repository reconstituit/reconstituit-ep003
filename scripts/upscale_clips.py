"""python scripts/upscale_clips.py <part> <of> [id…]: Real-ESRGAN x4v3 (BSD-3) pe CPU, 60% + 40% Lanczos -> 1920x1080"""
import sys,glob,os,subprocess,urllib.request,time,numpy as np,cv2,torch,torch.nn as nn
p,n=int(sys.argv[1]),int(sys.argv[2]); only=sys.argv[3:]
F=sorted(glob.glob("r/clips/*.mp4")); F=[f for f in F if not only or os.path.basename(f)[:-4] in only][p::n]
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
net=Net(); net.load_state_dict(torch.load("/tmp/m.pth",map_location="cpu")["params"]); net.eval().to(memory_format=torch.channels_last); torch.set_num_threads(os.cpu_count())
for f in F:
    id_=os.path.basename(f)[:-4]; c=cv2.VideoCapture(f); t0=time.time(); k=0
    w=subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1920x1080 -r 32 -i - -c:v libx264 -preset medium -crf 13 -pix_fmt yuv420p out/{id_}.mp4",shell=True,stdin=subprocess.PIPE)
    while True:
        ok,im=c.read()
        if not ok: break
        rgb=cv2.cvtColor(im,cv2.COLOR_BGR2RGB)
        if id_=="c9_carry":   # punct portocaliu rătăcit (artefact al imaginii)
            m=((rgb[...,0].astype(int)-rgb[...,2]>70)&(rgb[...,0]>140)).astype(np.uint8); m[:290]=0; m=cv2.dilate(m,np.ones((13,13),np.uint8)); rgb=cv2.inpaint(rgb,m,5,cv2.INPAINT_TELEA)
        with torch.inference_mode(), torch.autocast("cpu",dtype=torch.bfloat16,enabled="avx512_bf16" in open("/proc/cpuinfo").read()): o=net(torch.from_numpy(rgb.copy()).permute(2,0,1)[None].float()/255)
        o=(o[0].float().clamp(0,1).permute(1,2,0).numpy()*255).astype(np.uint8); H=1108
        a=cv2.resize(o,(1920,H),interpolation=cv2.INTER_AREA); b=cv2.resize(rgb,(1920,H),interpolation=cv2.INTER_LANCZOS4)
        w.stdin.write(cv2.addWeighted(a,.6,b,.4,0)[14:1094].tobytes()); k+=1
    w.stdin.close(); w.wait(); print(id_,k,round(time.time()-t0),flush=True)
