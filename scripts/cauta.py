"""python scripts/cauta.py : caută pe Wikimedia Commons, scrie out/lista.json și miniaturi"""
import json,urllib.request,urllib.parse,os,time,re
Q=['Cuba December 2026', 'Havana 2026', 'Cuba blackout 2026', 'Havana harbour aerial', 'Regla Havana port', 'U-2 Cuba 1962 missile', 'San Cristobal MRBM 1962', 'EXCOMM Kennedy 1962', '1962 Cuba quarantine ship P-2', 'F-35A weapons bay', 'GBU-39', 'KC-135 F-35A refueling', 'F-35A night', 'Díaz-Canel 2025', 'Raúl Castro', 'Donald Trump 2026', 'Marco Rubio 2026', 'Maduro captured 2026', 'Caracas January 2026', 'Security Council 2026', 'Embassy of the United States Havana', 'Havana night street', 'Guiteras thermoelectric Matanzas', 'oil tanker Matanzas Cuba', 'Shahed-136', 'Malecón Habana', 'Little Havana Miami celebration', 'Guantanamo Bay aerial', 'NAS Key West aerial', 'Dan Caine', 'Pete Hegseth 2026', 'Fidel Castro 1962', 'Bay of Pigs 1961', 'Pentagon aerial', 'Situation Room 2026']
os.makedirs("out/mini",exist_ok=True); L=[]
def get(u):
    for a in range(7):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"ReconstituitDocs/1.0 (github.com/reconstituit)"}),timeout=60).read()
        except Exception as e: err=e; time.sleep(20*(a+1))
    print("ERR",u[:120],err); return b"{}"
for i,q in enumerate(Q):
    d=json.loads(get("https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode(dict(action="query",format="json",generator="search",gsrsearch=q+" filetype:bitmap",gsrnamespace=6,gsrlimit=12,prop="imageinfo",iiprop="url|size|extmetadata",iiurlwidth=330))) or b"{}")
    for j,p in enumerate(sorted(d.get("query",{}).get("pages",{}).values(),key=lambda p:p["index"])):
        I=p["imageinfo"][0]; m=I["extmetadata"]; g=lambda k: re.sub("<[^>]+>","",m.get(k,{}).get("value",""))[:300].strip(); k=f"{i:02d}_{j}"
        L.append(dict(k=k,q=q,t=p["title"],w=I["width"],h=I["height"],url=I["url"],lic=g("LicenseShortName"),aut=g("Artist"),data=g("DateTimeOriginal"),desc=g("ImageDescription"),page=I["descriptionurl"])); b=get(I["thumburl"]); open(f"out/mini/{k}.jpg","wb").write(b); time.sleep(1.2)
    print(q,len(L),flush=True); time.sleep(4)
json.dump(L,open("out/lista.json","w"),ensure_ascii=False,indent=0)
