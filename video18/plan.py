"""Planul de cadre „Totul despre Cuba | Documentar” (scenariul v8, 191 de replici). Sintaxa: core/montaj/dsl.py, tl.py."""
import dsl
T="""
c01_01 | m_uzina_ruina*0.3
c01_02 | c01_02a!rain; n_lazi_nor@în!rain
c01_03 | g:harta_noapte; e_fighters@vin
c01_04 | m_bomba*1.0
c01_05 | m_impact
c01_06 | m_port*3.0; b_dark@în
c01_07 | c_wave; g:an61@atât
c01_08 | m_final; c_strait@de#2
c01_09 | m_racheta*1.6; g:trei_fire@o#2
c02_01 | b_port
c02_02 | c02_02; n_tarm@zărește; g:ani400@spania
c02_03 | c02_03
c02_04 | c02_04; g:sclavie@la
c02_05 | m_maine_noapte*0.4; m_maine_aproape@stă*0.4; m_maine_prova@se*0.2
c02_06 | c02_06
c02_07 | m_maine_explozie*0.6; n_bonete+3.6
c02_08 | n_scafandru
c02_09 | c02_09; g:doua_luni@două
c02_10 | n_epava; n_debarcare98@și; n_port1900@ține
c02_11 | c02_11; n_conditie@cu
c02_12 | g:drept; c02_12@și; g:guantanamo@pentru
c02_13 | g:chirie
c02_14 | c02_14; n_cec@după; d_chair@din
c02_15 | c02_15
c02_16 | c_road; y_folder@și*0.2; f_papers@care#2
c03_01 | m_150; n_larg@kilometri
c03_02 | c03_02; n_cazino@hoteluri; n_cadillac@mașini
c03_03 | c03_03; g:nichel@fără
c03_04 | n_mina_us
c04_01 | c04_01; n_palarii@sosesc
c04_02 | c04_02
c04_03 | c04_03; n_urna@alegerile
c04_04 | n_afise; a:castro59@un~in
c04_05 | c04_05; n_mexic@apoi
c04_06 | c04_06; n_cabina@se
c04_07 | n_prova; g:granma@adică
c04_08 | c04_08; n_barbi+4.8
c04_09 | c04_09; n_naufragiu+3.2
c04_10 | c04_10; n_medic@printre
c04_11 | c04_11
c04_12 | c04_12
c04_13 | c04_13; c04_13b@batista
c04_14 | a:castro_havana~in
c04_15 | a:castro59b; c04_15@apoi; g:miliarde2@aproape
c04_16 | c04_16
c04_17 | c04_17; n_ziar@numele; c04_18@și
c04_18 | n_santier_seara
c05_01 | m_golful*0.2; n_tabara@1400; c05_01@coboară
c05_02 | c05_02; n_b26@al
c05_03 | a:jfk; n_receptor@îl
c05_04 | c05_04
c05_05 | c05_05; n_prizonieri@aproape
c05_06 | c05_06
c05_07 | c05_07
c06_01 | c06_05
c06_02 | b_desk; a_order@ce~in
c06_03 | c06_03
c06_04 | c06_04
c06_05 | g_ware
c07_01 | m_u2*0.2; m_u2_sub+4.4*0.4
c07_02 | m_poiana*1.15
c07_03 | c07_03
c07_04 | a:u2_c~in
c07_05 | m_racheta2*0.2; g:raza62@pot
c07_06 | g:blocada; a:jfk22@și
c07_07 | n_marea; m_sub@e*0.3
c07_08 | >; m_sub_semnal@afară*0.4; c07_09@înăuntru
c07_09 | >; n_distrugator@capitanul
c07_10 | c07_10
c07_11 | c07_11; n_cheie@vasilii
c07_12 | n_veteran; m_sub_urca@dar
c07_13 | n_rachete_vapor; g:schimb@iar
c07_14 | c07_14
c07_15 | n_turcia; g:turcia62@rachetele
c07_16 | a:excomm_b; g:blocul@printre
c08_01 | c08_01; a:dej@de
c08_02 | c08_02
c08_03 | n_tv62
c08_04 | c08_04
c08_05 | c08_05; n_consiliu@conducerea
c08_06 | n_bucuresti62
c08_07 | c08_07; n_usa@cere
c08_08 | a:rusk~in; n_salon@dean
c08_09 | >; g:mesaj1@românia; g:mesaj2@și
c08_10 | n_diplomat
c08_11 | n_istorici
c08_12 | c08_12; n_receptie@vorbește; n_afaceri@și
c09_01 | c09_01; n_covor@coboară
c09_02 | c09_02; n_nichel@de
c09_03 | n_escorta; c09_03@primește
c09_04 | n_semnare75; n_ambalare@noi; c09_04@cuba#2
c09_05 | m_uzina_creste*0.2; g:moa@se
c09_06 | c09_05; n_echipa@e
c09_07 | y_pen; g:mil84@84
c09_08 | c09_08; n_registru@totul
c10_01 | n_vapor_ro; m_aro_chei@aro*0.2
c10_02 | >; c10_02@a; n_atelier@să
c10_03 | m_aro_drum*0.4; g:tur@din
c10_04 | c10_04
c10_05 | n_volga; c10_05@o
c10_06 | c10_06
c10_07 | c10_07
c10_08 | m_uzina_creste2
c11_01 | c11_01; a:rev89@ceaușescu
c11_02 | g_flags; c11_02@iar
c11_03 | n_schelet; g:proc75@vreo
c11_04 | c11_04; g:treime@în
c11_05 | g_empty; n_raft@nu#2; c11_05@nu#3
c11_06 | c11_06; n_pluta@uși
c11_07 | c11_07; g:plute@spre
c11_08 | c11_08
c11_09 | n_guvern95; n_tambur@mai; n_vestiar@la
c11_10 | n_minereu; g:an97@din
c11_11 | y_vote
c11_12 | n_vagon; g:gram0@n
c12_01 | n_dosar95; c12_01@ricardo
c12_02 | c_file~in
c12_03 | n_calendar; c12_03@datoria
c12_04 | n_bancnote; n_masina_calcul@în#3; c12_04@o
c12_05 | g_scale
c12_06 | n_delegatii; g:sterge@ștergem; n_scaun@cine
c12_07 | n_minister18; c12_07@să
c12_08 | n_refuz
c12_09 | n_audit; g:datoria@1; n_seif@neplătite
c13_01 | c13_01; a:chavez@venezuela
c13_02 | c13_02; n_petrol@zeci
c13_03 | n_plan13; g:an2013@trebuia
c13_04 | m_uzina_ruina2
c13_05 | c13_05; a:obama@barack; n_tv14@că
c13_06 | a:obama16; a:obama16b@primul
c13_07 | c13_07
c13_08 | n_flori; g_mural@iar; n_usa_trantita@ușa
c14_01 | e_dawn; e_dawn2@hai
c14_02 | c14_01; n_cartela@cartela; g:cartela@există
c14_03 | c14_03; n_coada80@dacă; n_sacosa@știi
c14_04 | c14_04; g:chifla@avea
c14_05 | c14_05; g:salariu@6; n_oua+6.6
c14_06 | n_portofel; g:luna@atât
c14_07 | n_malecon_auto; c14_07@iar; n_motor@motor
c14_08 | n_rom; c14_08@sunt
c14_09 | n_clinica; g:medici@în
c14_10 | n_salariu; n_birou_hav@statul; g:pareri@havana; y_hall@muncă~left
c14_11 | n_maternitate; g:sugari@după
c14_12 | c14_12; g_night@uneori
c14_13 | c14_13
c14_14 | c14_14
c15_01 | n_bogati; n_plaja94@apoi
c15_02 | x_tourists
c15_03 | g:milion; c15_03@oameni
c15_04 | c15_04
c15_05 | n_bunica_ro
c16_01 | g:venezuela; b_caracas@îl
c16_02 | b_tanker; b_valve@și
c16_03 | b_grid; c16_03@10; g:satelit@oameni; b_candle@mai
c16_04 | n_tv26; b_queue@nu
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
c16_16 | y_stealth; m_zbor@dau
c16_17 | f_gate; g:granma2@îl
c16_18 | e_window
c16_19 | g:ranit; n_ambasada@și
c17_01 | a:of_alba~in; a:of_sat@drone#2; a:of_torpila@drone#3~left
c17_02 | g:lipsa; f_boats@nu#2
c17_03 | x_hobby; g:raza@încărcate
c17_04 | a:keywest; g:aproape@vasele
c17_05 | y_briefing; x_senate@oficialii~left; g:iminent@că
c17_06 | h_un
c17_07 | c17_07; n_delegat@ambasadorul#2; d_podium@tratează~right
c17_08 | n_turn_ny; y_clock@mai
c17_09 | n_maini_jos; g:veto@ar
c17_10 | n_romania_onu; n_cabine@fără
c17_11 | g:doua_versiuni; f_chain@cuba
c17_12 | d_guard; n_hala_geam@nimeni
c18_01 | m_maine_foc; n_memorial@nici
c18_02 | n_santier_ars; n_macheta@care; f_fog@poate
c18_03 | n_scoala; y_light@64~in
c18_04 | d_carrier; n_sovietici@sovieticii; n_romani@noi; b_mex@venezuela; n_maini_harta@fiecare
c18_05 | c18_05
c18_06 | m_uzina_ruina3
c18_07 | n_mina_tacuta; n_banda@s; n_butoaie@fără
c18_08 | c18_08
c18_09 | n_registru_inchis; m_uzina_ruina4@uzina
c18_10 | n_cenusa; c18_10@ia
T | d_storm~in
Z | g:end2
"""
S,ORDINE=dsl.citeste(T); ORDINE=[k for k in ORDINE if k not in("T","Z")]
S["T"][0][3]["title"]=("TOTUL DESPRE CUBA","documentar")
TITLU_DUPA="c01_09"; CAPITOLE=[f"c{i:02d}_01" for i in range(2,19)]; GAP=.34; LEAD=.46
PAUSE=dict(c01_02=.6,c01_05=1.0,c01_08=.7,c01_09=.9,c02_07=1.4,c02_10=1.2,c02_15=.8,c02_16=1.3,c04_10=.8,c04_12=1.0,c04_14=.9,c04_18=1.3,c05_03=.8,c05_04=.8,c05_07=1.2,c06_04=.7,c06_05=1.3,c07_04=1.0,c07_10=1.0,c07_12=1.2,c07_16=1.2,c08_06=.9,c08_10=.9,c08_12=1.3,c09_08=1.2,c10_07=.8,c10_08=1.2,c11_05=1.0,c11_12=1.4,c12_02=.8,c12_08=.5,c12_09=1.4,c13_04=1.0,c13_08=1.3,c14_06=1.0,c14_13=.8,c14_14=1.2,c15_05=1.8,c16_05=.8,c16_08=.9,c16_17=1.0,c16_18=1.0,c16_19=1.3,c17_05=.9,c17_12=1.4,c18_03=.9,c18_05=1.4,c18_09=1.2,c18_10=1.8)
CR={}  # sursele imaginilor reale, completate din episodes/surse-imagini.md (scripts/arhiva18.py)
import json,os
_p=os.path.dirname(os.path.abspath(__file__))+"/arhiva.json"
CR=json.load(open(_p)) if os.path.exists(_p) else {}
for k in S:
    for r,kd,id_,o in S[k]:
        if kd=="a": o.update(CR.get(id_,{"cr":"?"}))
def lab(k,kind,id_): return {} if k in("T","Z") or kind in("g","a",">") else {"lab":"RECONSTITUIRE"}
def D(k,i,**o): S[k][i][3].update(o)
for k,i,g in(("c01_05",0,"m_impact"),("c03_01",0,"m_150"),("c05_01",0,"m_golful2"),("c16_16",1,"m_zbor"),("c16_18",0,"t32"),("c02_05",2,"nume_maine")): D(k,i,g=g)
for k,i,d in(("c02_02",0,"OCTOMBRIE 1492"),("c02_05",0,"15 FEBRUARIE 1898"),("c04_01",0,"DECEMBRIE 1946"),("c04_03",0,"1952"),("c04_06",0,"NOIEMBRIE 1956"),("c04_13",0,"REVELION 1959"),("c06_01",0,"FEBRUARIE 1962"),("c07_01",0,"OCTOMBRIE 1962"),("c08_02",0,"23 OCTOMBRIE 1962"),("c08_07",0,"OCTOMBRIE 1963"),("c09_01",0,"MAI 1972"),("c09_03",0,"1973"),("c09_04",0,"1975"),("c10_02",1,"ANII ’80"),("c11_01",0,"DECEMBRIE 1989"),("c11_06",0,"VARA 1994"),("c11_09",0,"FEBRUARIE 1995"),("c12_06",0,"2014"),("c13_05",0,"DECEMBRIE 2014"),("c13_06",0,"MARTIE 2016"),("c14_01",1,"2026"),("c16_01",1,"3 IANUARIE 2026"),("c16_03",0,"16 MARTIE 2026"),("c16_10",0,"11 DECEMBRIE 2026"),("c16_14",0,"24 DECEMBRIE 2026"),("c17_06",0,"29 DECEMBRIE 2026")): D(k,i,date=d)
BG=dict(harta_noapte="b_dark",an61="c_wave",trei_fire="c12_04",ani400="c02_02",sclavie="c02_04",doua_luni="c02_09",drept="c02_11",guantanamo="",chirie="c02_15",nichel="c03_03",granma="c04_17",miliarde2="c04_15",raza62="",blocada="",schimb="",turcia62="",blocul="",mesaj1="n_usa",mesaj2="n_salon",moa="",mil84="c12_03",tur="",proc75="c11_02",treime="c11_04",plute="",an97="c09_04",gram0="c09_04",datoria="c12_03",sterge="c12_04",an2013="c11_02",cartela="c14_05",chifla="c14_04",salariu="c14_05",luna="c14_05",medici="",pareri="c13_02",sugari="c14_08",milion="c15_03",venezuela="",satelit="@lumini",d300="c_file",rachetadrona="m_racheta",turcia="",basme="a_phone",cisterne="",ordin="a_order",granma2="f_gate",ranit="e_door",lipsa="f_lens",raza="",aproape="",iminent="x_senate",veto="c17_07",doua_versiuni="f_chain",end2="c18_10")
BG["rachetadrona"]="c07_03"
M=[("heist","c01_01",-.2,"T",4.4,.05,3.,1),("memory_piano","c02_05",0,"c02_07",.4,2.,.5,0),("heist","c04_06",-.2,"c04_10",2.,1.5,2.5,0),("memory_piano","c05_04",0,"c05_06",0,1.5,3.,-1),("vault_run","c07_01",-.2,"c07_04",1.,1.2,.6,0),("vault_run","c07_07",0,"c07_12",2.6,2.,3.,1),("heist","c08_07",-.2,"c08_10",2.,1.5,2.5,-1),("vault_run","c10_01",-.2,"c10_05",1.2,1.,1.5,0),("memory_piano","c11_01",0,"c11_03",2.,1.5,3.,-1),("memory_piano","c11_06",0,"c11_08",0,1.5,2.5,0),("heist","c12_01",-.2,"c12_04",1.,1.2,2.5,0),("memory_piano","c14_11",0,"c15_05",1.6,2.,3.5,0),("vault_run","c16_10",-.2,"c16_14",1.,1.5,2.5,0),("heist","c16_15",-.2,"c16_18",3.2,.3,2.,1),("memory_piano","c18_01",0,"END",0,2.5,4.5,0)]
MUZICA=M
LOVITURI=[(("c01_05",1.6),.36),(("T",.45),.34),(("c02_07",.3),.36),(("c05_03",.9),.28),(("c07_04",.1),.32),(("c07_10",3.),.28),(("c11_02",2.6),.24),(("c12_09",4.75),.28),(("c16_18",1.0),.32),(("c18_05",.1),.24)]
AMBIANTE=[("valuri","c02_01",0,4.,-34),("valuri","c04_08",0,5.,-29),("valuri","c05_04",0,3.,-33),("bubuit","c02_07",.3,3.5,-24),("bubuit","c07_08",3.2,3.,-28),("bubuit","c01_05",1.6,3.,-25),("jet","c01_03",2.9,4.,-31),("motor","c05_02",0,5.,-33),("motor","c10_03",0,4.,-34),("valuri","c11_07",0,4.,-33),("valuri","c18_05",0,3.,-31),("vant","c18_06",0,4.,-32),("vant","c13_04",0,3.,-33)]
AMB_ID={}
EFECTE=[("rain_soft","c01_02a",0,-30),("paper","c02_14",.1,-32),("cabinet","c02_15",.1,-30),("cell_door","c04_05",.2,-27),("money","c04_02",0,-32),("steel_door","c05_01",.2,-32),("wire_snap","c06_05",.1,-32),("cabinet","c06_04",.1,-32),("phone_line","c07_09",0,-32),("cabinet","c07_14",.2,-29),("phone_line","c08_04",0,-31),("van_pass","c08_05",0,-30),("coupling","c08_12",.6,-28),("money","c12_04",.1,-30),("breach","c11_08",.5,-29),("court_room","c10_06",0,-34),("steps_leaves","c14_03",0,-37),("night_crickets","c14_13",0,-32),("tick","c14_04",.2,-33),("crow","c14_01",.3,-34),("raid_shouts","b_pots",0,-32),("steel_door","c04_18",.2,-34),("snow_steps","c18_10",0,-32),("paper","c02_09",0,-32)]
