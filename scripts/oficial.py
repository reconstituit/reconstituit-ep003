"""python scripts/oficial.py url… : pozele oficiale (Pentagon, Casa Albă) reluate în articole; salvează imaginile mari + textul din jur"""
import sys,re,os,json,html,urllib.request,urllib.parse
from io import BytesIO
from PIL import Image
os.makedirs("out",exist_ok=True); L=[]; seen=set(); H={"User-Agent":"Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/140 Safari/537.36"}
def get(u): return urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=60).read()
for n,u in enumerate(sys.argv[1:]):
    try: s=get(u).decode("utf8","replace")
    except Exception as e: print("ERR",u,e,flush=True); continue
    c=0
    for m in re.finditer(r'<img[^>]+>',s):
        t=m.group(0); g=re.search(r'(?:data-src|data-orig-file|src)="([^"]+\.(?:jpg|jpeg|png|webp)[^"]*)"',t,re.I); q=re.search(r'srcset="([^"]+)"',t)
        U=[g.group(1)] if g else []
        if q: U=[max((x.strip().split() for x in q.group(1).split(",") if x.strip()),key=lambda x: float(re.sub(r"\D","",x[1]) or 0) if len(x)>1 else 0)[0]]+U
        for v in U:
            v=urllib.parse.urljoin(u,html.unescape(v)); b=re.sub(r"-\d+x\d+(?=\.\w+$)","",v.split("?")[0]); ok=False
            for w in (b,v):
                if w in seen: ok=True; break
                try:
                    im=Image.open(BytesIO(get(w))); 
                    if im.width<700: break
                    seen.add(w); k=f"{n}_{c:02d}"; c+=1; im.convert("RGB").save(f"out/{k}.jpg",quality=95); alt=re.search(r'alt="([^"]*)"',t); near=re.sub(r"<[^>]+>"," ",s[m.end():m.end()+700]); L.append(dict(k=k,w=im.width,h=im.height,url=w,din=u,alt=html.unescape(alt.group(1)) if alt else "",text=re.sub(r"\s+"," ",html.unescape(near))[:260])); print(k,im.size,w,flush=True); ok=True; break
                except Exception as e: pass
            if ok: break
json.dump(L,open("out/lista.json","w"),ensure_ascii=False,indent=0)
