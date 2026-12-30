import sys; sys.path.insert(0,"../reconstituit-core/montaj")
from miniatura import *
R=sys.argv[1]; O="thumbnails/cuba18_"
def fr(n,t):
    import subprocess; subprocess.run(["ffmpeg","-v","error","-y","-ss",str(t),"-i",f"{R}/clips/{n}.mp4","-frames:v","1",f"/tmp/th_{n}.png"]); return f"/tmp/th_{n}.png"

go(O+"1_racheta.jpg",low(base(fr("m_racheta",4.6),.12,.42,.80,.62,1.35),380,.4),[("DE CE",36,420,210,I,"l"),("CUBA?",36,680,255,RD,"l")])
go(O+"2_castro.jpg",low(base(f"{R}/arhiva/castro59.jpg",.17,.0,.66,.66,1.),330,.45),[("DE CE",36,420,210,I,"l"),("CUBA?",36,680,255,RD,"l")])
go(O+"3_banii.jpg",low(base(f"{R}/img/c01_02a.jpg",.4,.4,.92,.52,1.35),300,.55),[("BANII",40,390,240,I,"l"),("NOȘTRI",40,650,265,RD,"l")])
go(O+"4_havana.jpg",low(base(f"{R}/img/c03_02.jpg",.5,.6,.92,.60,1.35),300,.6),[("INSULA",40,430,220,I,"l"),("INTERZISĂ",40,690,265,RD,"l")])
