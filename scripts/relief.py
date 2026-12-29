"""python scripts/relief.py -> out/relief.npy(int16, m), relief.json(bbox), havana.npy, lumini.png
Relief: Terrain Tiles (AWS Open Data; ETOPO1 NOAA, SRTM NASA: domeniu public). Lumini: NASA Black Marble 2016 (domeniu public), prin GIBS."""
import io,json,math,os,time,urllib.parse,urllib.request
import numpy as np
from PIL import Image
os.makedirs("out",exist_ok=True)
def get(u):
    for a in range(6):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"ReconstituitDocs/1.0"}),timeout=90).read()
        except Exception as e: print("iar",e,u[:120],flush=True); time.sleep(4*(a+1))
    return None
def tx(lon,z): return (lon+180)/360*2**z
def ty(lat,z): r=math.radians(lat); return (1-math.asinh(math.tan(r))/math.pi)/2*2**z
def ilat(y,z): return math.degrees(math.atan(math.sinh(math.pi*(1-2*y/2**z))))
def mosaic(n,l0,l1,b0,b1,z,H):
    x0,x1=int(tx(l0,z)),int(tx(l1,z)); y0,y1=int(ty(b1,z)),int(ty(b0,z)); M=np.zeros(((y1-y0+1)*256,(x1-x0+1)*256),np.float32)
    for y in range(y0,y1+1):
        for x in range(x0,x1+1):
            d=get(f"https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png"); a=np.asarray(Image.open(io.BytesIO(d)).convert("RGB")).astype(np.float32)
            M[(y-y0)*256:(y-y0+1)*256,(x-x0)*256:(x-x0+1)*256]=a[...,0]*256+a[...,1]+a[...,2]/256-32768
    # Mercator -> grade egale
    W=int(H*(l1-l0)/(b1-b0)); lo=np.linspace(l0,l1,W); la=np.linspace(b1,b0,H); X=((lo+180)/360*2**z-x0)*256; Y=np.array([(ty(b,z)-y0)*256 for b in la])
    X=np.clip(X,0,M.shape[1]-1.01); Y=np.clip(Y,0,M.shape[0]-1.01); i=Y.astype(int); j=X.astype(int); f=(Y-i)[:,None]; g=(X-j)[None]
    R=(M[i][:,j]*(1-f)*(1-g)+M[i+1][:,j]*f*(1-g)+M[i][:,j+1]*(1-f)*g+M[i+1][:,j+1]*f*g)
    np.save(f"out/{n}.npy",np.round(R).clip(-9000,9000).astype(np.int16)); json.dump(dict(l0=l0,l1=l1,b0=b0,b1=b1),open(f"out/{n}.json","w")); print(n,R.shape,R.min(),R.max())
mosaic("relief",-86,-77.5,20.4,27.4,8,1700)
mosaic("havana",-83.1,-81.6,22.7,23.5,11,1500)
for lay in ("VIIRS_Black_Marble","VIIRS_CityLights_2012"):
    d=get("https://gibs.earthdata.nasa.gov/wms/epsg4326/best/wms.cgi?"+urllib.parse.urlencode(dict(SERVICE="WMS",VERSION="1.1.1",REQUEST="GetMap",LAYERS=lay,STYLES="",SRS="EPSG:4326",BBOX="-86,20.4,-77.5,27.4",WIDTH=2064,HEIGHT=1700,FORMAT="image/png",TIME="2016-01-01")))
    if d and d[:4]==b"\x89PNG": open(f"out/lumini_{lay}.png","wb").write(d); print(lay,len(d))
    else: print(lay,"fără imagine",(d or b"")[:200])
