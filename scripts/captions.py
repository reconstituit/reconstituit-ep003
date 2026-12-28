"""Subtitrare RO din cronologie: textul scris corect, timpii din transcriere."""
import sys,re; sys.path.insert(0,"video"); import tl
L,_,_=tl.build(); D={"X1":"Unde sunt lacătele?","X2":"Și unde le duci?","X3":"În Spania. Mai mult nu te interesează.","X4":"Nu interveniți. Repet: nu interveniți.","X5":"Asta nu. N-am cui s-o dau.","X7":"Poliția! Deschideți!"}
R=[("Ianuarie, două mii nouă","Ianuarie 2009"),("Ianuarie, două mii unsprezece","Ianuarie 2011"),("două mii treisprezece","2013"),("două mii doisprezece","2012"),("Douăzeci și șapte decembrie. Șase dimineața","27 decembrie. 6 dimineața"),("Douăzeci și opt ianuarie. Zece și jumătate dimineața","28 ianuarie. 10:30 dimineața"),("douăzeci și trei ianuarie","23 ianuarie"),("trei decembrie","3 decembrie"),
("șaptezeci și șase de mii","76.000"),("douăzeci și două de mii","22.000"),("șase sute cincizeci de mii","650.000"),("cinci sute de mii","500.000"),("Două mii cinci sute de euro","2.500 de euro"),("O mie, pistolul","1.000, pistolul"),("zece mii","10.000"),
("șaizeci și două","62"),("cincizeci și una","51"),("Patruzeci și unu","41"),("Treizeci și cinci","35"),("douăzeci și șapte","27"),("șaptezeci de metri","70 de metri"),("două sute de metri","200 de metri"),("sunt numai treizeci","sunt numai 30"),("treizeci de metri","30 de metri"),("un metru și treizeci înălțime","1,30 metri înălțime"),
("douăzeci, treizeci de minute","20, 30 de minute"),("douăzeci de pistoale","20 de pistoale"),("peste douăzeci de","peste 20 de"),("paisprezece ofițeri","14 ofițeri"),("treisprezece arme","13 arme"),("Cincisprezece ani. Paisprezece. Paisprezece","15 ani. 14. 14"),("alte cincisprezece","alte 15"),("doisprezece ani","12 ani"),("unsprezece","11")]
def num(x):
    for a,b in R: x=x.replace(a,b)
    return x
def wt(x):  # greutatea la timp = lungimea rostită (cifrele înapoi în cuvinte)
    for a,b in R[::-1]: x=x.replace(b,a)
    return len(x)
f=lambda t:"%02d:%02d:%02d,%03d"%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
out=[];rows=[]
for k in sorted((k for k in L if k in tl.V),key=lambda k:L[k][0]):
    t,d=L[k]; x=num(D.get(k) or tl.V[k]["t"]); P=[]; cur=""
    for s in re.split(r"(?<=[.!?,:;]) ",x):
        if len(cur)+len(s)>74 or (cur and cur[-1] in ".!?" and len(cur)>28 and (len(s)>12 or s[-1] not in ".!?")): P.append(cur); cur=s
        else: cur=(cur+" "+s).strip()
    P.append(cur); P=[p for p in P if p]; n=sum(map(wt,P)); a=t
    for p in P: b=a+d*wt(p)/n; rows.append((a,b,("– " if k in D else "")+p)); a=b
for i,(a,b,p) in enumerate(rows):
    if len(p)>42: w=p.split(); j=min(range(1,len(w)),key=lambda j:abs(len(" ".join(w[:j]))-len(p)/2)); p=" ".join(w[:j])+"\n"+" ".join(w[j:])
    out.append(f"{i+1}\n{f(a)} --> {f(b)}\n{p}\n")
open("episodes/publish/001-captions-ro.srt","w").write("\n".join(out)); print(len(out),max(len(l) for o in out for l in o.split("\n")))
