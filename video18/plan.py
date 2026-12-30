"""Planul de cadre „Totul despre Cuba | Documentar” (scenariul v8, 191 de replici). Sintaxa: core/montaj/dsl.py, tl.py."""
import dsl
T="""
c01_01 | m_uzina_ruina*0.3; c18_08+3.4~right
c01_02 | c01_02a!rain; c01_02a@în~in*2.6!rain
c01_03 | g:harta_noapte; e_fighters@vin
c01_04 | m_bomba*1.0
c01_05 | m_impact
c01_06 | m_port*3.0; b_dark@în
c01_07 | c_wave; g:an61@atât
c01_08 | m_final; c_strait@de#2
c01_09 | m_racheta*1.6; m_uzina_creste@o#2*5.0; g:trei_fire@și
c02_01 | b_port~left*0.4; m_maine_noapte+3.0*0.2
c02_02 | c02_02; c02_02+3.0~in*2.4; g:ani400@spania
c02_03 | c02_03; c02_03@cu~in*2.2
c02_04 | c02_04; g:sclavie@la
c02_05 | m_maine_noapte*2.6; m_maine_aproape@stă*0.4
c02_06 | c02_06; c02_06@echipajul~in*2.4
c02_07 | m_maine_explozie*0.6; c02_04+3.6~left*2.4
c02_08 | m_maine_aproape*4.0
c02_09 | c02_09; c02_09@spania~in*2.6; g:doua_luni@două
c02_10 | m_maine_aproape*3.0; c02_04@și~right*2.2; c_wave+5.4~in*2.6
c02_11 | c02_11; c02_11@cu~in*2.4
c02_12 | g:drept; c02_12@și; g:guantanamo@pentru
c02_13 | g:chirie
c02_14 | c02_14; c02_14@după~in*2.6; c02_15@din~right
c02_15 | c02_15~in*2.0
c02_16 | c02_15~left*3.6; y_folder@și~right*0.2; y_folder+6.0~in*2.0
c03_01 | m_150; c_strait@kilometri~in*2.4
c03_02 | c03_02; c03_02+3.0~in*2.8; c04_02+5.4~left
c03_03 | c03_03; c03_03@nichelul~in*2.4; g:nichel@fără
c03_04 | c03_03~left*3.4; c04_15@sunt~right
c04_01 | c04_01; c04_01@la~in*2.4
c04_02 | c04_02
c04_03 | c04_03; c04_03@alegerile~in*2.6
c04_04 | a:castro59@un~in; c04_03~left*4.0
c04_05 | c04_05; c04_05@apoi~in*2.4
c04_06 | c04_06; c04_06@se~in*2.6
c04_07 | c04_17~in; g:granma@adică
c04_08 | c04_08; c04_08@scot~in*2.4
c04_09 | c04_09; c04_09@unul~in*2.6
c04_10 | c04_10; c04_10@printre~in*2.6
c04_11 | c04_11
c04_12 | c04_12
c04_13 | c04_13; c04_13b@batista
c04_14 | a:castro_havana~in
c04_15 | a:castro59b; c04_15@apoi; g:miliarde2@aproape
c04_16 | c04_16; c04_16@repede~in*2.6
c04_17 | c04_17~left*2.2; m_golful*0.1@numele!noetq; c04_18@și
c04_18 | c04_18~in*2.4
c05_01 | c05_01; m_golful@de#1*0.6; c05_01@coboară~in*2.4
c05_02 | c05_02; c05_02@al~in*2.4
c05_03 | a:jfk; c05_02@îl~left*4.0
c05_04 | c05_04
c05_05 | c05_05; c05_05@aproape~in*2.4
c05_06 | c05_06; c05_06@că~in*2.6
c05_07 | c05_07; c05_07@și~in*2.4
c06_01 | c06_05~left; c06_05@taie~in*2.0
c06_02 | b_desk; a_order@ce~in
c06_03 | c06_03; c06_03@cât~in*2.6
c06_04 | c06_04; c06_04@abia~in*2.6
c06_05 | c06_05~right*3.4
c07_01 | m_u2*0.3; m_u2+3.0*4.0; m_u2_sub@trece*0.4
c07_02 | m_poiana*2.6
c07_03 | c07_03; c07_03@și~in*2.6
c07_04 | a:u2_c~in
c07_05 | m_racheta*0.2; g:raza62@pot
c07_06 | a:jfk22; g:blocada@încercuiește; a:excomm_a@și~right
c07_07 | c_wave~left*3.6; m_sub@e*0.3
c07_08 | m_sub*2.6; m_sub_semnal@afară*0.8; c07_09@înăuntru
c07_09 | c07_09~in*2.6; m_sub_semnal@capitanul*4.0
c07_10 | c07_10; c07_10@o~in*2.6
c07_11 | c07_11~left; c07_11@vasilii~in*2.6
c07_12 | c07_11~right*4.0; m_sub_urca@dar
c07_13 | m_racheta*4.0; g:schimb@iar
c07_14 | c07_14
c07_15 | c07_14~in*2.6; g:turcia62@rachetele
c07_16 | excomm_bw; g:blocul@printre
c08_01 | c08_01; c08_01@se~in*2.4; a:dej@de
c08_02 | c08_02; c08_02@la~in*2.6
c08_03 | b_radio~right*2.0; c08_04@aflase~left
c08_04 | c08_04~in*2.0
c08_05 | c08_05; c08_05@conducerea~in*2.4
c08_06 | c08_01~right*4.0; c08_05@fără~left*4.0
c08_07 | c08_07; c08_07@ministrul~in*2.4; c08_08@cere~left
c08_08 | a:rusk~in; c08_08@dean~left
c08_09 | c08_08~in*2.2; g:mesaj1@românia; g:mesaj2@și
c08_10 | c08_08~right*4.2
c08_11 | c07_14~left*4.0
c08_12 | c08_12; c08_12@vorbește~in*2.4; c08_12@și~left*4.2
c09_01 | c09_01~in; c09_01@pe~right*2.4
c09_02 | c09_02; c09_04@de~left
c09_03 | h_malecon~left*0.6; c09_03@primește~in
c09_04 | y_folder~in*0.4; c09_08@noi; c09_04@cuba#2~in*2.4
c09_05 | m_uzina_creste*0.2; m_uzina_creste@crește*3.0; g:moa@se
c09_06 | c09_05; c09_05@e~in*2.6
c09_07 | y_pen~right*2.0; g:mil84@84
c09_08 | c09_08~in*2.4; c09_08+2.7~left*4.6
c10_01 | c09_08~left*4.0; m_aro_chei@aro*0.2
c10_02 | m_aro_chei*2.0; c10_02@a; c10_02@să~in*2.6
c10_03 | m_aro_drum*0.4; g:tur@din
c10_04 | c10_04~in; c02_03@în~left*4.2
c10_05 | m_aro_drum*3.4; c10_05@o~in
c10_06 | c10_06; c10_06@s~in*2.4
c10_07 | c10_07
c10_08 | c04_18~right*4.4; m_uzina_creste@mai*5.6
c11_01 | c11_01; a:rev89@ceaușescu
c11_02 | g_flags; c11_02@iar
c11_03 | c11_02~in*2.6; g:proc75@vreo
c11_04 | c11_04; g:treime@în
c11_05 | g_empty~right*0.2; c14_04@nu#2~left*4.4; c11_05@nu#3
c11_06 | c11_06; c11_06@uși~in*2.4
c11_07 | c11_07; g:plute@spre
c11_08 | c11_08
c11_09 | c11_08~in*2.2; c09_08@mai~right*5.0; c01_02a@la~left*4.4!rain
c11_10 | c09_04~right*4.2; g:an97@din
c11_11 | y_vote
c11_12 | c09_04~in*5.4; g:gram0@n
c12_01 | y_pen; c12_01@ricardo~in
c12_02 | b_file~in
c12_03 | c12_03; g:datoria@ajunge
c12_04 | c12_04; c12_04@și~left*4.8; c12_04@o~in*2.4
c12_05 | g_scale
c12_06 | y_folder~left*2.6; g:sterge@ștergem; b_file@cine~left
c12_07 | c12_07; c12_07@să~in*2.6
c12_08 | c12_07~right*4.4
c13_01 | c13_01; a:chavez@venezuela
c13_02 | c13_02; c13_01@zeci~in*2.6
c13_03 | m_uzina_creste*6.2; g:an2013@trebuia
c13_04 | m_uzina_ruina*2.6
c13_05 | c13_05; a:obama@barack; c13_05@anunță~in*2.6
c13_06 | a:obama16; a:obama16b@primul
c13_07 | c13_07
c13_08 | c13_07~left*4.4; g_mural@iar; c13_05@ușa~left*4.4
c14_01 | e_dawn; c14_01@hai
c14_02 | c14_01~in*2.4; c14_05@cartela~right; g:cartela@există
c14_03 | c14_03; c14_03@dacă~in*2.4; c14_03@știi~left*4.4
c14_04 | c14_04; g:chifla@avea
c14_05 | c14_05; g:salariu@6; c14_05+6.6~in*2.6
c14_06 | c14_05~left*4.6; g:luna@atât
c14_07 | c14_07; c14_07@iar~in*2.4; c14_07@motor~left*4.6
c14_08 | c14_08; c14_08@sunt~in*2.4
c14_09 | c13_02~in*2.4; g:medici@în
c14_10 | c13_02~left*4.6; c14_08+3.6~right*4.6; g:pareri@havana; y_hall@muncă~left
c14_11 | c14_08~left*4.6; g:sugari@după
c14_12 | c14_12; c14_12@uneori~in*2.4
c14_13 | c14_13; c14_13@joacă~in*2.4
c14_14 | c14_14
c15_01 | c04_13b~in*2.6; c11_06@apoi~left*4.6; c11_07@pe~in*2.4
c15_02 | c14_14~in*2.4
c15_03 | g:milion; c15_03@oameni
c15_04 | c15_04
c15_05 | c15_04~in*2.4
c16_01 | g:venezuela; b_caracas@îl
c16_02 | b_tanker; b_valve@și
c16_03 | b_grid; c16_03@10; g:satelit@oameni; b_candle@mai
c16_04 | b_radio~in*2.4; b_queue@nu
c16_05 | b_pots
c16_06 | f_lens
c16_07 | c_news; g:d300@cuba; c_crate@cumpărate
c16_08 | g:rachetadrona; a:u2_a@ai
c16_09 | h_malecon; c_desk@un~in!dust
c16_10 | d_news; d_print@publică
c16_11 | d_jet; g:turcia@exil
c16_12 | g:basme
c16_13 | e_radar; g:cisterne@într; a:kc_aterizare@aterizează~left
c16_14 | d_xmas; d_read@chiar; a:capitol@nimeni~in
c16_15 | g:ordin
c16_16 | e_fighters~in*2.0; m_zbor@dau
c16_17 | f_gate; g:granma2@îl
c16_18 | m_impact*0.6
c16_19 | g:ranit; g_flags@și~in*2.6
c17_01 | a:of_alba~in; a:of_sat@drone#2; a:of_torpila@drone#3~left
c17_02 | g:lipsa; f_boats@nu#2
c17_03 | x_hobby; g:raza@încărcate
c17_04 | a:keywest; g:aproape@vasele
c17_05 | y_briefing; x_senate@oficialii~left; g:iminent@că
c17_06 | h_un; c17_07@se~right
c17_07 | c17_07; c17_07@ambasadorul#2~in*2.6; d_podium@tratează~right
c17_08 | c17_07~right*2.4; y_clock@mai
c17_09 | c17_07~left*4.6; g:veto@ar
c17_10 | c08_12~right*4.4; y_hall@fără
c17_11 | g:doua_versiuni; f_chain@cuba
c17_12 | f_chain~in*2.4; f_gate@nimeni~left*2.6
c18_01 | m_maine_aproape*5.0; m_maine_explozie@a*1.0; m_port@nici*0.4
c18_02 | f_gate~right*3.6; c04_17@care~right*4.4; c_wave@poate~right*2.2
c18_03 | m_racheta*5.6; b_dark@64~in*2.6
c18_04 | b_port~in*2.4; c05_07@sovieticii~left*4.6; m_aro_chei@noi*3.6; c13_01@venezuela~left*4.6; g_flags@fiecare~left*4.4
c18_05 | c18_05
c18_06 | m_uzina_ruina*4.0
c18_07 | c03_03~right*4.8; c03_03@s~in*6.0; m_uzina_ruina@fără*1.6
c18_08 | c18_08
c18_09 | c12_04~left*4.6; m_uzina_ruina@uzina*5.4
c18_10 | c18_10; c18_10@și~in*2.6
T | c_strait~in*0.2
Z | g:end2
"""
T=T.replace("b_file","c_file").replace("b_podium","d_podium").replace("*0.1@numele!noetq","@numele*3.0").replace("excomm_bw","a:excomm_b").replace("a:castro59@un~in; c04_03~left*4.0","c04_03~left*4.0; a:castro59@un~in").replace("a:jfk22; g:blocada@încercuiește; a:excomm_a@și~right","g:blocada; a:jfk22@și")
S,ORDINE=dsl.citeste(T); ORDINE=[k for k in ORDINE if k not in("T","Z")]
S["T"][0][3]["title"]=("TOTUL DESPRE CUBA","documentar")
TITLU_DUPA="c01_09"; CAPITOLE=[f"c{i:02d}_01" for i in range(2,19)]; GAP=.34; LEAD=1.0
PAUSE=dict(c01_02=.6,c01_05=1.0,c01_08=.7,c01_09=.9,c02_07=1.4,c02_10=1.2,c02_15=.8,c02_16=1.3,c04_10=.8,c04_12=1.0,c04_14=.9,c04_18=1.3,c05_03=.8,c05_04=.8,c05_07=1.2,c06_04=.7,c06_05=1.3,c07_04=1.0,c07_10=1.0,c07_12=1.2,c07_16=1.2,c08_06=.9,c08_10=.9,c08_12=1.3,c09_08=1.2,c10_07=.8,c10_08=1.2,c11_05=1.0,c11_12=1.4,c12_02=.8,c12_08=1.3,c13_04=1.0,c13_08=1.3,c14_06=1.0,c14_13=.8,c14_14=1.2,c15_05=1.8,c16_05=.8,c16_08=.9,c16_17=1.0,c16_18=1.0,c16_19=1.3,c17_05=.9,c17_12=1.4,c18_03=.9,c18_05=1.4,c18_09=1.2,c18_10=1.8)
CR={}  # sursele imaginilor reale, completate din episodes/surse-imagini.md (scripts/arhiva18.py)
import json,os
_p=os.path.dirname(os.path.abspath(__file__))+"/arhiva.json"
CR=json.load(open(_p)) if os.path.exists(_p) else {}
for k in S:
    for r,kd,id_,o in S[k]:
        if kd=="a": o.update(CR.get(id_,{"cr":"?"}))
def lab(k,kind,id_): return {} if k in("T","Z") or kind in("g","a") else {"lab":"RECONSTITUIRE"}
def D(k,i,**o): S[k][i][3].update(o)
for k,i,g in(("c01_05",0,"m_impact"),("c03_01",0,"m_150"),("c05_01",1,"m_golful2"),("c16_16",1,"m_zbor"),("c16_18",0,"m_32")): D(k,i,g=g)
for k,i,d in(("c02_02",0,"OCTOMBRIE 1492"),("c02_05",0,"15 FEBRUARIE 1898"),("c04_01",0,"DECEMBRIE 1946"),("c04_03",0,"1952"),("c04_06",0,"NOIEMBRIE 1956"),("c04_13",0,"REVELION 1959"),("c05_01",0,"APRILIE 1961"),("c06_01",0,"FEBRUARIE 1962"),("c07_01",0,"OCTOMBRIE 1962"),("c08_02",0,"23 OCTOMBRIE 1962"),("c08_07",0,"OCTOMBRIE 1963"),("c09_01",0,"MAI 1972"),("c09_03",0,"1973"),("c09_04",0,"1975"),("c10_02",1,"ANII ’80"),("c11_01",0,"DECEMBRIE 1989"),("c11_06",0,"VARA 1994"),("c11_09",0,"FEBRUARIE 1995"),("c12_06",0,"2014"),("c13_05",0,"DECEMBRIE 2014"),("c13_06",0,"MARTIE 2016"),("c14_01",1,"2026"),("c16_01",1,"3 IANUARIE 2026"),("c16_03",0,"16 MARTIE 2026"),("c16_10",0,"11 DECEMBRIE 2026"),("c16_14",0,"24 DECEMBRIE 2026"),("c17_06",0,"29 DECEMBRIE 2026")): D(k,i,date=d)
BG=dict(harta_noapte="b_dark",an61="c_wave",trei_fire="c12_04",ani400="c02_02",sclavie="c02_04",doua_luni="c02_09",drept="c02_11",guantanamo="",chirie="c02_15",nichel="c03_03",granma="c04_17",miliarde2="c04_15",raza62="",blocada="",schimb="",turcia62="",blocul="",mesaj1="c08_08",mesaj2="c08_08",moa="",mil84="c12_03",tur="",proc75="c11_02",treime="c11_04",plute="",an97="c09_04",gram0="c09_04",datoria="c12_03",sterge="c12_04",an2013="c11_02",cartela="c14_05",chifla="c14_04",salariu="c14_05",luna="c14_05",medici="",pareri="c13_02",sugari="c14_08",milion="c15_03",venezuela="",satelit="@lumini",d300="c_file",rachetadrona="m_racheta",turcia="",basme="a_phone",cisterne="",ordin="a_order",granma2="f_gate",ranit="e_door",lipsa="f_lens",raza="",aproape="",iminent="x_senate",veto="c17_07",doua_versiuni="f_chain",end2="c18_10")
BG["rachetadrona"]="c07_03"
M=[("heist","c01_01",-.2,"T",4.4,.05,3.,1),("memory_piano","c02_05",0,"c02_07",.4,2.,.5,0),("heist","c04_06",-.2,"c04_10",2.,1.5,2.5,0),("memory_piano","c05_04",0,"c05_06",0,1.5,3.,-1),("vault_run","c07_01",-.2,"c07_04",1.,1.2,.6,0),("vault_run","c07_07",0,"c07_12",2.6,2.,3.,1),("heist","c08_07",-.2,"c08_10",2.,1.5,2.5,-1),("vault_run","c10_01",-.2,"c10_05",1.2,1.,1.5,0),("memory_piano","c11_01",0,"c11_03",2.,1.5,3.,-1),("memory_piano","c11_06",0,"c11_08",0,1.5,2.5,0),("heist","c12_01",-.2,"c12_04",1.,1.2,2.5,0),("memory_piano","c14_11",0,"c15_05",1.6,2.,3.5,0),("vault_run","c16_10",-.2,"c16_14",1.,1.5,2.5,0),("heist","c16_15",-.2,"c16_18",3.2,.3,2.,1),("memory_piano","c18_01",0,"END",0,2.5,4.5,0)]
MUZICA=M
LOVITURI=[(("c01_05",1.6),.36),(("T",.45),.34),(("c02_07",.3),.36),(("c05_03",.9),.28),(("c07_04",.1),.32),(("c07_10",3.),.28),(("c11_02",2.6),.24),(("c12_03",4.),.26),(("c16_18",1.0),.32),(("c18_05",.1),.24)]
AMBIANTE=[("valuri","c02_01",0,4.,-34),("valuri","c04_08",0,5.,-29),("valuri","c05_04",0,3.,-33),("bubuit","c02_07",.3,3.5,-24),("bubuit","c07_08",3.2,3.,-28),("bubuit","c01_05",1.6,3.,-25),("jet","c01_03",2.9,4.,-31),("motor","c05_02",0,5.,-33),("motor","c10_03",0,4.,-34),("valuri","c11_07",0,4.,-33),("valuri","c18_05",0,3.,-31),("vant","c18_06",0,4.,-32),("vant","c13_04",0,3.,-33)]
AMB_ID={}
EFECTE=[("rain_soft","c01_02a",0,-30),("paper","c02_14",.1,-32),("cabinet","c02_15",.1,-30),("cell_door","c04_05",.2,-27),("money","c04_02",0,-32),("steel_door","c05_01",.2,-32),("wire_snap","c06_05",.1,-32),("cabinet","c06_04",.1,-32),("phone_line","c07_09",0,-32),("cabinet","c07_14",.2,-29),("phone_line","c08_04",0,-31),("van_pass","c08_05",0,-30),("coupling","c08_12",.6,-28),("money","c12_04",.1,-30),("breach","c11_08",.5,-29),("court_room","c10_06",0,-34),("steps_leaves","c14_03",0,-37),("night_crickets","c14_13",0,-32),("tick","c14_04",.2,-33),("crow","c14_01",.3,-34),("raid_shouts","b_pots",0,-32),("steel_door","c04_18",.2,-34),("snow_steps","c18_10",0,-32),("paper","c02_09",0,-32)]
