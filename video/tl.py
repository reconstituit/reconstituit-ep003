"""Cronologia Cuba. Timpii planurilor sunt relativi la începutul replicii (secunde).
fel: v=clip din imagine, i=imagine 2.5D, a=arhivă sau imagine oficială (cu sursa pe ecran), g=grafică."""
import json,os
D=os.path.dirname(os.path.abspath(__file__)); V=json.load(open(D+"/voice.json")); FPS=30
GAP=.45; LEAD=1.6; TITLE=4.8; END=9.0
PAUSE=dict(a1=.7,a3=.7,a5=.6,a7=.8,a8=1.0,a9=1.1,b2=.7,b5=.7,b7=.8,b8=.6,b9=.6,b10=.7,b11=1.8,c1=.6,c3=.8,c5=.7,c6=.9,c7=.8,c8=.7,c9=1.7,d2=.7,d4=.9,d5=.7,d6=.8,d9=.8,d10=1.8,e2=.7,e3=.9,e4=1.2,e6=.7,e7=1.4,e8=.8,e9=.8,e10=.8,e11=.7,e12=1.8,f2=.8,f3=.6,f5=.8,f6=.6,f7=.7,f8=1.7,g1=.7,g2=.7,g3=.7,g4=.7,g5=.8,g6=1.6,b5b=.8,c4b=.6,e4b=.5,f4b=.5,f8b=.7,f8c=1.7,h1=.6,h2=.8,h3=.9,h4=.5,h5=.7,h6=1.0,h7=.7,h8=.6,h9=.9,h10=1.2,h11=2.4)
WH="Casa Albă / Pentagon, 28 dec. 2026"
S={
"a1":[(0,"v","a_order",{"m":"in"}),(3.2,"g","ceas",{})],
"a2":[(0,"m","m_port",{})],
"a3":[(0,"g","cifre",{})],
"a4":[(0,"a","trump",{"m":"in","cr":"Daniel Torok, Casa Albă, 2025","port":1,"nume":"Donald Trump","rol":"președintele Statelor Unite"}),(1.9,"a","of_drona",{"m":"in","cr":WH})],
"a5":[(0,"v","c_file",{}),(3.0,"v","f_papers",{})],
"a6":[(0,"v","a_phone",{}),(3.0,"v","d_chair",{})],
"a7":[(0,"v","e_radar",{})],
"a8":[(0,"a","u2_c",{"m":"in","cr":"Departamentul Apărării al SUA, 1962"})],
"a9":[(0,"g","inapoi",{})],
"T":[(0,"v","c_strait",{"title":1})],
"b1":[(0,"g","venezuela",{}),(3.4,"v","b_caracas",{})],
"b2":[(0,"a","pentagon",{"m":"in","cr":"Departamentul Apărării al SUA, 2021"}),(2.7,"a","casa_alba",{"m":"in","cr":"Nishkid64, domeniu public, 2007"})],
"b3":[(0,"g","petrol",{}),(4.4,"v","b_valve",{})],
"b4":[(0,"v","b_desk",{"date":"29 IANUARIE"}),(3.0,"v","b_port",{})],
"b5":[(0,"v","b_mex",{})],
"b6":[(0,"v","b_grid",{"date":"16 MARTIE"}),(4.0,"v","b_candle",{})],
"b7":[(0,"g","satelit",{})],
"b8":[(0,"v","b_tanker",{})],
"b9":[(0,"v","b_radio",{}),(3.6,"v","b_queue",{})],
"b10":[(0,"v","b_pots",{})],
"b11":[(0,"m","m_final",{}),(4.2,"m","b_dark",{"g":"satelit2"})],
"c1":[(0,"v","f_lens",{})],
"c2":[(0,"v","c_news",{}),(3.6,"g","d300",{}),(7.2,"v","c_crate",{})],
"c3":[(0,"a","gtmo",{"m":"right","cr":"Marina SUA, Guantánamo, 1974"})],
"c4":[(0,"v","c_wave",{}),(1.3,"m","m_150",{})],
"c5":[(0,"a","u2_a",{"m":"in","cr":"Departamentul Apărării al SUA, oct. 1962"})],
"c6":[(0,"a","u2_b",{"m":"left","cr":"Departamentul Apărării al SUA, oct. 1962","date":"OCTOMBRIE 1962"}),(4.5,"a","excomm_a",{"m":"in","cr":"Cecil Stoughton, Casa Albă, 1962"})],
"c7":[(0,"g","cuvinte",{}),(2.6,"a","excomm_b",{"m":"in","cr":"Cecil Stoughton, Casa Albă, 1962"})],
"c8":[(0,"v","h_malecon",{}),(3.4,"i","c_desk",{"m":"in","dust":1})],
"c9":[(0,"g","doua",{}),(3.6,"v","c_road",{})],
"d1":[(0,"v","d_news",{"date":"11 DECEMBRIE"}),(3.0,"v","d_print",{})],
"d2":[(0,"v","d_jet",{}),(3.4,"g","turcia",{})],
"d3":[(0,"a","diazcanel",{"m":"in","cr":"El divo de placetas, CC BY-SA 4.0, 2025","port":1,"nume":"Miguel Díaz-Canel","rol":"președintele Cubei"}),(3.3,"a","rcastro",{"m":"in","cr":"Casa Albă, 11 aprilie 2015","port":1,"nume":"Raúl Castro","rol":"95 de ani"})],
"d4":[(0,"g","basme",{})],
"d5":[(0,"v","e_dawn2",{}),(3.2,"v","d_carrier",{})],
"d6":[(0,"v","d_guard",{"date":"19 DECEMBRIE"}),(3.4,"v","d_storm",{})],
"d7":[(0,"v","d_xmas",{"date":"24 DECEMBRIE"}),(3.0,"v","d_read",{})],
"d8":[(0,"g","putine",{}),(3.6,"a","of_banc",{"m":"right","cr":WH})],
"d9":[(0,"i","d_hearing",{"m":"in","dust":1}),(3.4,"v","d_podium",{})],
"d10":[(0,"g","trei",{})],
"e1":[(0,"g","cisterne",{}),(4.6,"a","kc_aterizare",{"m":"left","cr":"US Air Force, baza MacDill, 2023"})],
"e2":[(0,"a","kc_noapte",{"m":"in","cr":"US Air Force, 2015"}),(3.0,"a","f35_real",{"m":"in","cr":"US Air Force, imagine de arhivă"})],
"e3":[(0,"a","f35_b",{"m":"in","cr":"US Air Force, imagine de arhivă","date":"DUMINICĂ, 27 DECEMBRIE"}),(4.0,"a","rubio",{"m":"in","cr":"Departamentul de Stat, 2025","port":1,"nume":"Marco Rubio","rol":"secretarul de stat"}),(7.1,"v","e_ring",{})],
"e4":[(0,"g","ordin",{})],
"e5":[(0,"v","e_fighters",{}),(1.85,"m","m_zbor",{})],
"e6":[(0,"m","m_bomba",{}),(4.75,"a","gbu_f22",{"m":"in","cr":"US Air Force, test cu un avion F-22, imagine de arhivă"})],
"e7":[(0,"m","m_impact",{})],
"e8":[(0,"i","e_window",{"m":"in"})],
"e9":[(0,"v","e_door",{}),(4.2,"v","e_shard",{})],
"e10":[(0,"g","m20",{}),(2.8,"v","e_crack",{})],
"e11":[(0,"a","f35_a",{"m":"right","cr":"US Air Force, imagine de arhivă"})],
"e12":[(0,"v","e_dawn",{})],
"f1":[(0,"a","of_alba",{"m":"in","cr":WH}),(3.2,"a","of_sat",{"m":"in","cr":WH}),(4.5,"a","of_torpila",{"m":"left","cr":WH})],
"f2":[(0,"a","of_sat2",{"m":"in","cr":WH})],
"f3":[(0,"a","of_drona2",{"src":"of_drona","m":"left","cr":WH,"zoom":1})],
"f4":[(0,"g","lipsa",{}),(4.2,"v","f_boats",{})],
"f5":[(0,"i","f_table",{"m":"in"}),(3.4,"g","raza",{})],
"f6":[(0,"g","aproape",{}),(3.6,"a","keywest",{"m":"left","cr":"Marina SUA, baza Key West"})],
"f7":[(0,"i","f_fog",{"m":"left","fog":1})],
"f8":[(0,"v","f_gate",{}),(3.3,"v","f_chain",{})],
"g1":[(0,"i","g_files",{"m":"in"})],
"g2":[(0,"g","ex1",{}),(3.0,"v","g_ware",{})],
"g3":[(0,"g","ex2",{}),(3.4,"v","g_empty",{}),(6.2,"v","g_night",{})],
"g4":[(0,"g","ex3",{}),(3.0,"a","amb_n",{"m":"in","cr":"Bjen78, CC BY 4.0, Havana, 2016"}),(6.0,"v","g_mural",{})],
"g5":[(0,"g","ex4",{}),(3.4,"v","g_crowd",{}),(7.2,"v","g_scale",{})],
"g6":[(0,"g","cercuri",{}),(4.2,"v","g_flags",{})],
"b5b":[(0,"v","x_airport",{}),(3.0,"g","aeroporturi",{}),(4.85,"v","x_tourists",{})],
"c4b":[(0,"v","y_girona",{}),(3.75,"m","m_golful",{})],
"e4b":[(0,"i","y_takeoff",{"m":"in","fog":1}),(3.0,"i","y_stealth",{"m":"right"})],
"f4b":[(0,"v","x_hobby",{}),(3.7,"v","y_parcel",{})],
"f8b":[(0,"v","y_briefing",{}),(3.6,"v","x_senate",{}),(6.9,"g","iminent",{})],
"f8c":[(0,"i","x_secret",{"m":"in"}),(3.9,"v","y_clock",{})],
"h1":[(0,"v","h_miami",{}),(3.3,"v","y_miami2",{})],
"h2":[(0,"v","y_radio",{}),(3.0,"v","h_protest",{}),(6.0,"a","amb_z",{"m":"in","cr":"Escla, CC BY-SA 3.0, Havana, 2010"})],
"h3":[(0,"v","y_folder",{}),(2.9,"v","y_dawnjets",{})],
"h4":[(0,"g","calendar",{})],
"h5":[(0,"a","capitol",{"m":"in","cr":"Architect of the Capitol, domeniu public, iarna 2009–2010"}),(3.6,"g","camere",{}),(7.4,"v","y_vote",{})],
"h6":[(0,"g","congres",{})],
"h7":[(0,"g","coincid",{}),(3.9,"v","y_hand",{})],
"h8":[(0,"v","y_hall",{})],
"h9":[(0,"g","ruine",{}),(3.9,"i","h_un",{"m":"in"})],
"h10":[(0,"v","y_pen",{})],
"h11":[(0,"v","y_light",{}),(3.3,"v","y_wait",{})],
"Z":[(0,"g","end2",{})],
}
def build():
    ids=[k for k in V if k in S]; t=LEAD; L={}; shots=[]; order=[]
    for k in ids:
        order.append(k)
        if k=="a9": order.append("T")
    order.append("Z")
    for n,k in enumerate(order):
        d=TITLE if k=="T" else END if k=="Z" else V[k]["d"]; L[k]=[t,d]; end=t+d+(0 if k in"TZ" else PAUSE.get(k,GAP)); st=0. if n==0 else t-.10
        for a,(r,kind,id_,o) in enumerate(S[k]): shots.append(dict(line=k,t0=round((st if a==0 and r==0 else t+r)*FPS),kind=kind,id=id_,o=o,L=t))
        t=end
    tot=round(t*FPS)
    for a,b in zip(shots,shots[1:]+[dict(t0=tot)]): a["t1"]=b["t0"]
    return L,shots,tot
def check():
    L,s,tot=build(); seen=set(); bad=0; real=mv=0
    for x in s:
        d=(x["t1"]-x["t0"])/FPS; lim=9.1 if x["line"]=="Z" else 5.05
        if d>lim or d<.7: print("DURATA",x["line"],x["id"],round(d,2)); bad+=1
        if x["id"] in seen: print("REPETAT",x["id"]); bad+=1
        seen.add(x["id"]); real+=d*(x["kind"]!="g"); mv+=d*(x["kind"] in "vm")
    print("planuri",len(s),"durata",f"{tot/FPS/60:.2f} min","realist %",round(100*real*FPS/tot,1),"clipuri %",round(100*mv*FPS/tot,1),"clipuri",sum(x["kind"]=="v" for x in s),"probleme",bad); return bad
if __name__=="__main__": check()
