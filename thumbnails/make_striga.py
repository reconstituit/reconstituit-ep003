"""Miniaturi Cuba în stilul „E RUPT!” (proprietarul, 31 dec 2026, 21:13). Personaje inventate."""
import sys,os; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.environ.get("CORE","../../reconstituit-core")+"/montaj")
from miniatura import *
b=lambda n:low(base(f"src/striga_{n}.jpg",0,0,1,.74,1.18),400,.6)
go("cuba_striga_1_vin.jpg",b("pescar"),[("VIN",392,606,146,I,"l"),("AMERICANII!",1250,606,146,RD,"r")])
go("cuba_striga_2_platit.jpg",b("uzina"),[("N-AU PLĂTIT!",1250,608,190,RD,"r")])
go("cuba_striga_3_gol.jpg",b("seif"),[("E GOL!",1250,608,270,RD,"r")])
go("cuba_striga_4_fugim.jpg",b("pluta"),[("FUGIM!",1250,608,260,RD,"r")])
