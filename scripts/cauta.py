"""python scripts/cauta.py : caută pe Wikimedia Commons, scrie out/lista.json și miniaturi"""
import json,urllib.request,urllib.parse,os,time,re
Q=["2026 strike Cuba Havana","December 2026 Cuba strike","Operation Cuba drone facility Pentagon 2026","2026 Cuba blackout Havana","2026 Cuban crisis","Havana harbor shipyard aerial","Havana port Regla","U-2 Cuba missile site 1962","Cuban missile crisis reconnaissance MRBM San Cristobal","Kennedy ExComm 1962","USS destroyer Soviet freighter 1962 quarantine","F-35A bomb bay GBU-39","GBU-39 small diameter bomb wings","KC-135 MacDill refueling F-35A","KC-46 F-35 refueling","Miguel Diaz-Canel portrait","Raul Castro 2025","Donald Trump 2026 White House","Marco Rubio 2026 State Department","Nicolas Maduro captured January 2026","Caracas January 2026","Antonio Guterres Security Council 2026","Embassy of the United States Havana","Havana night dark street","Antonio Guiteras power plant","Russian oil tanker Matanzas","Matanzas supertanker port","Shahed drone captured","Malecon Havana sunset","Miami Versailles restaurant Cuban celebration","Guantanamo Bay naval base aerial","Key West naval air station aerial","General Dan Caine 2026","Pete Hegseth 2026 press"]
os.makedirs("out/mini",exist_ok=True); L=[]
def get(u):
    for a in range(5):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"ReconstituitDocs/1.0 (github.com/reconstituit)"}),timeout=60).read()
        except Exception as e: err=e; time.sleep(4*(a+1))
    print("ERR",u[:120],err); return b"{}"
for i,q in enumerate(Q):
    d=json.loads(get("https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode(dict(action="query",format="json",generator="search",gsrsearch=q+" filetype:bitmap",gsrnamespace=6,gsrlimit=8,prop="imageinfo",iiprop="url|size|extmetadata",iiurlwidth=480))) or b"{}")
    for j,p in enumerate(sorted(d.get("query",{}).get("pages",{}).values(),key=lambda p:p["index"])):
        I=p["imageinfo"][0]; m=I["extmetadata"]; g=lambda k: re.sub("<[^>]+>","",m.get(k,{}).get("value",""))[:300].strip(); k=f"{i:02d}_{j}"
        L.append(dict(k=k,q=q,t=p["title"],w=I["width"],h=I["height"],url=I["url"],lic=g("LicenseShortName"),aut=g("Artist"),data=g("DateTimeOriginal"),desc=g("ImageDescription"),page=I["descriptionurl"])); b=get(I["thumburl"]); open(f"out/mini/{k}.jpg","wb").write(b); time.sleep(.4)
    print(q,len(L),flush=True)
json.dump(L,open("out/lista.json","w"),ensure_ascii=False,indent=0)
