"""python scripts/cauta.py : caută pe Wikimedia Commons, scrie out/lista.json și miniaturi"""
import json,urllib.request,urllib.parse,os,time,re
Q=['Bay of Pigs Playa Giron 1961', 'Playa Girón museum aircraft', 'Brigade 2506 1961 Cuba', 'B-26 Invader 1961 Cuba', 'United States Capitol west front winter', 'United States Capitol dome night', 'House of Representatives chamber opening day Congress', 'Casablanca Havana harbour shipyard']
os.makedirs("out/mini",exist_ok=True); L=[]
def get(u):
    for a in range(7):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"ReconstituitDocs/1.0 (github.com/reconstituit)"}),timeout=60).read()
        except Exception as e: err=e; time.sleep(20*(a+1))
    print("ERR",u[:120],err); return b"{}"
for i,q in enumerate(Q):
    d=json.loads(get("https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode(dict(action="query",format="json",generator="search",gsrsearch=q+" filetype:bitmap",gsrnamespace=6,gsrlimit=8,prop="imageinfo",iiprop="url|size|extmetadata",iiurlwidth=330))) or b"{}")
    for j,p in enumerate(sorted(d.get("query",{}).get("pages",{}).values(),key=lambda p:p["index"])):
        I=p["imageinfo"][0]; m=I["extmetadata"]; g=lambda k: re.sub("<[^>]+>","",m.get(k,{}).get("value",""))[:300].strip(); k=f"{i:02d}_{j}"
        L.append(dict(k=k,q=q,t=p["title"],w=I["width"],h=I["height"],url=I["url"],lic=g("LicenseShortName"),aut=g("Artist"),data=g("DateTimeOriginal"),desc=g("ImageDescription"),page=I["descriptionurl"])); b=get(I["thumburl"]); open(f"out/mini/{k}.jpg","wb").write(b); time.sleep(2.5)
    print(q,len(L),flush=True); time.sleep(45)
json.dump(L,open("out/lista.json","w"),ensure_ascii=False,indent=0)
