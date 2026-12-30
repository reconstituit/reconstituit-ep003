"""python scripts/cauta.py : caută pe Wikimedia Commons, scrie out/lista.json și miniaturi"""
import json,urllib.request,urllib.parse,os,time,re
Q=['John F. Kennedy 1962 television address', 'Kennedy signs quarantine proclamation Cuba', 'John F. Kennedy 1961 Oval Office', 'Nicolae Ceaușescu Fidel Castro', 'Nicolae Ceaușescu 1973', 'Corneliu Mănescu', 'Hugo Chávez Fidel Castro', 'Hugo Chávez 2004', 'United Nations Security Council meeting', 'Gheorghe Gheorghiu-Dej 1962', 'Fidel Castro 1972', 'Ricardo Cabrisas']
import sys
os.makedirs("out/mini",exist_ok=True); L=[]
def get(u):
    for a in range(7):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"ReconstituitDocs/1.0 (github.com/reconstituit)"}),timeout=60).read()
        except Exception as e: err=e; time.sleep(20*(a+1))
    print("ERR",u[:120],err); return b"{}"
for i,q in enumerate(Q):
    d=json.loads(get("https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode(dict(action="query",format="json",generator="search",gsrsearch="filetype:bitmap "+q,gsrnamespace=6,gsrlimit=10,prop="imageinfo",iiprop="url|size|extmetadata",iiurlwidth=330))) or b"{}")
    if "query" not in d: print("GOL",q,str(d)[:200],flush=True)
    for j,p in enumerate(sorted(d.get("query",{}).get("pages",{}).values(),key=lambda p:p["index"])):
        I=p["imageinfo"][0]; m=I["extmetadata"]; g=lambda k: re.sub("<[^>]+>","",m.get(k,{}).get("value",""))[:300].strip(); k=f"{i:02d}_{j}"
        L.append(dict(k=k,q=q,t=p["title"],w=I["width"],h=I["height"],url=I["url"],lic=g("LicenseShortName"),aut=g("Artist"),data=g("DateTimeOriginal"),desc=g("ImageDescription"),page=I["descriptionurl"])); b=get(I["thumburl"]); open(f"out/mini/{k}.jpg","wb").write(b); time.sleep(2.5)
    print(q,len(L),flush=True); time.sleep(25)
json.dump(L,open("out/lista.json","w"),ensure_ascii=False,indent=0)
