from pathlib import Path
import sys,os
S=Path(__file__).resolve().parent
ROOT=Path('.')
sys.path.insert(0,str(ROOT/'PV/runtime'))
C=Path(os.environ.get('TS10_HELIO','cache/FinalPolish/Astra/Egress10'))
D=Path(os.environ.get('TS_MV','production'))
O=Path('cache/FinalPolish/Astra/Egress10')
WAV=ROOT/'PV/edit/Tojita_Sekai.wav'
VOC=ROOT/'PV/study/vocal.wav'
FULL=D/'完整版/Tojita_Sekai.mp4'
for k in ('Art','Sync','Tmp','Source','Proof','Project','Frames'):
    (C/k).mkdir(parents=True,exist_ok=True)
for k in ('Film','Review'):
    (O/k).mkdir(parents=True,exist_ok=True)
for k in ('TEMP','TMP','TMPDIR'):os.environ[k]=str(C/'Tmp')
import numpy as np,cv2
cv2.setNumThreads(2)
def save(file,im):
    Path(file).parent.mkdir(exist_ok=True,parents=True)
    if not cv2.imwrite(str(file),cv2.cvtColor(im,cv2.COLOR_RGB2BGR) if im.ndim==3 else im):raise IOError(file)
