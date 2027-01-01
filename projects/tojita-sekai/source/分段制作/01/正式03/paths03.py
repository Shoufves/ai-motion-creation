from pathlib import Path
import os, sys, tempfile

SRC = Path(__file__).resolve().parent
ROOT = Path(".")
D = Path("production/01/Final03/Film")
if SRC.name=="source" and (SRC.parent/"art").is_dir():
    D=SRC.parent
ART,WORK,LOOK = (D/k for k in ("art","work","review"))
assert D.drive.upper()=="D:" and "Final02" not in D.parts and "Final01" not in D.parts
for k in ("TEMP","TMP","TMPDIR"):
    os.environ[k]=str(WORK)
tempfile.tempdir=str(WORK)
sys.path.insert(0,str(ROOT/"PV/runtime"))
WAV=D/"TS01.wav"
PRIOR=Path("production/01/Final02")
