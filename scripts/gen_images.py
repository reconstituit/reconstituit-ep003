"""python scripts/gen_images.py <part> <of> [id ...] ; imagini Z-Image-Turbo în out/"""
import os,sys,time,shutil,json; sys.path.insert(0,"shots")
from gradio_client import Client
from images import I,R2,PROMPT
from PIL import Image
p,n=int(sys.argv[1]),int(sys.argv[2]); only=sys.argv[3:]
if only==['R2']: only=list(R2)
seeds=json.load(open("shots/seeds.json")) if os.path.exists("shots/seeds.json") else {}
I=I+[(k,'i','','') for k in R2 if k not in {x[0] for x in I}]
J=[x for k,x in enumerate(I) if (x[0] in only if only else k%n==p)]
if only: J=J[p::n]
c=Client("Tongyi-MAI/Z-Image-Turbo",token=os.environ["HF_TOKEN"])
for id_,_,pr,_ in J:
    for a in range(3):
        t=time.time()
        try:
            g,*_r=c.predict(prompt=PROMPT[id_][0]+PROMPT[id_][1],resolution="2048x1152 ( 16:9 )",seed=seeds.get(id_,2300+sum(map(ord,id_))),steps=8,shift=3.0,random_seed=False,gallery_images=[],api_name="/generate")
            im=g[0].get("image") if isinstance(g[0],dict) else g[0]; src=im["path"] if isinstance(im,dict) else im
            Image.open(src).convert("RGB").save(f"out/{id_}.jpg",quality=93); print(id_,round(time.time()-t,1),flush=True); break
        except Exception as e: print(id_,"ERR",str(e)[:200],flush=True); time.sleep(20)
