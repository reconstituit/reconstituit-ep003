"""python scripts/descarca.py "File:titlu|nume" … : descarcă de pe Commons la lățimea 2560 în out/"""
import sys,os,time,urllib.request,urllib.parse
from io import BytesIO
from PIL import Image
os.makedirs("out",exist_ok=True)
for a in open(sys.argv[1]).read().strip().split("\n"):
    t,n=a.rsplit("|",1)
    for k in range(7):
        try:
            b=urllib.request.urlopen(urllib.request.Request("https://commons.wikimedia.org/wiki/Special:FilePath/"+urllib.parse.quote(t.replace(" ","_"))+("" if t.endswith(".gif") else "?width=2560"),headers={"User-Agent":"ReconstituitDocs/1.0 (github.com/reconstituit)"}),timeout=120).read(); im=Image.open(BytesIO(b)); f=getattr(im,"n_frames",1)
            for i in ([0,f//2,f-1] if f>1 else [0]): im.seek(i); im.convert("RGB").save(f"out/{n}{'_'+str(i) if f>1 else ''}.jpg",quality=95)
            print(n,im.size,f,flush=True); break
        except Exception as e: print(n,"ERR",str(e)[:120],flush=True); time.sleep(25*(k+1))
    time.sleep(6)
import json
q="|".join("File:"+a.rsplit("|",1)[0] for a in open(sys.argv[1]).read().strip().split("\n"))
try:
    d=json.loads(urllib.request.urlopen(urllib.request.Request("https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode(dict(action="query",format="json",titles=q,prop="imageinfo",iiprop="size|extmetadata")),headers={"User-Agent":"ReconstituitDocs/1.0 (github.com/reconstituit)"}),timeout=60).read())
    json.dump([dict(t=p["title"],**{k:p["imageinfo"][0]["extmetadata"].get(k,{}).get("value","") for k in("LicenseShortName","Artist","DateTimeOriginal")}) for p in d["query"]["pages"].values() if "imageinfo" in p],open("out/licente.json","w"),ensure_ascii=False,indent=0)
except Exception as e: print("licențe ERR",e)
