"""python scripts/gen_clips.py <part> <of> [id…]: clipuri Wan 2.2 I2V (ZeroGPU) din imaginile renders:img"""
import os,sys,time,shutil,subprocess; sys.path.insert(0,"shots")
from gradio_client import Client,handle_file
from clips import C,NEG,TAIL
from PIL import Image
p,n=int(sys.argv[1]),int(sys.argv[2]); ids=(sys.argv[3:] or list(C))[p::n]
subprocess.run("git fetch -q --depth 1 origin renders && git worktree add -f /tmp/rr FETCH_HEAD",shell=True,check=True)
def api(c):
    for k,v in c.view_api(return_format="dict")["named_endpoints"].items(): print(k,[(q["parameter_name"],q.get("parameter_default")) for q in v["parameters"]],flush=True)
S=[("r3gm/wan2-2-fp8da-aoti-preview",dict(last_image=None,quality=8,frame_multiplier=32)),("zerogpu-aoti/wan2-2-fp8da-aoti-faster",{})]
cl={}
for id_ in ids:
    im=Image.open(f"/tmp/rr/img/{id_}.jpg").convert("RGB"); w,h=im.size; nw=int(h*832/480); im=im.crop(((w-nw)//2,0,(w-nw)//2+nw,h)) if nw<=w else im.crop((0,(h-int(w*480/832))//2,w,(h-int(w*480/832))//2+int(w*480/832)))
    im.resize((1664,960),Image.LANCZOS).save(f"/tmp/{id_}.png"); ok=False
    for sp,ex in S:
        for a in range(2):
            t=time.time()
            try:
                if sp not in cl: cl[sp]=Client(sp,token=os.environ["HF_TOKEN"]); api(cl[sp])
                r=cl[sp].predict(input_image=handle_file(f"/tmp/{id_}.png"),prompt=C[id_]+TAIL,steps=6,negative_prompt=NEG,duration_seconds=5,guidance_scale=1,guidance_scale_2=1,seed=4200+len(id_),randomize_seed=False,api_name="/generate_video",**ex)
                print(id_,sp,round(time.time()-t,1),str(r)[:200],flush=True)
                v=r[0]; v=v.get("video") if isinstance(v,dict) else v; shutil.copy(v,f"out/{id_}.mp4"); ok=True; break
            except Exception as e: print(id_,sp,"ERR",type(e).__name__,str(e)[:400],flush=True); time.sleep(15)
        if ok: break
