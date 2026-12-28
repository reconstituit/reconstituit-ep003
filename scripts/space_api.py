import os, sys, json
from gradio_client import Client
from huggingface_hub import HfApi
tok=os.environ["HF_TOKEN"]; api=HfApi(token=tok)
print("cont ok:", bool(api.whoami()))
for q in ("wan2.2 i2v","wan 2.2 14b fast","ltx-2","image to video"):
    try:
        for s in api.list_spaces(search=q,sort="likes",limit=12,full=True):
            print(q,"|",s.id,"|",s.likes,"|",getattr(s.runtime,'stage',None) if s.runtime else None,"|",s.last_modified)
    except Exception as e: print(q,e)
for sp in sys.argv[1:]:
    try:
        c=Client(sp,token=tok); print("=====",sp); d=c.view_api(return_format="dict")
        for k,v in d["named_endpoints"].items(): print(k,[(p["parameter_name"],p.get("parameter_default"),p["python_type"]["type"][:60]) for p in v["parameters"]],"->",[r["label"] for r in v["returns"]])
    except Exception as e: print("=====",sp,"ERR",type(e).__name__,str(e)[:200])
