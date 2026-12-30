import os,sys,runpy; os.environ["SRC"]="r/arhiva"; sys.argv=["scripts/depth_maps.py"]+sys.argv[1:]; runpy.run_path("scripts/depth_maps.py")
