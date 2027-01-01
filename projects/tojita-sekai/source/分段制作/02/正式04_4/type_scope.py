"""Compare uncompressed type plates without changing the renderer or its output."""
import tail as h
import importlib.util, csv
from pathlib import Path
spec=importlib.util.spec_from_file_location('original_score43',h.V43/'score.py')
original=importlib.util.module_from_spec(spec)
spec.loader.exec_module(original)
assert original.timetable==h.score.timetable
rows=[]
for f in range(3193,3450):
    a,b=original.paint(f),h.score.paint(f)
    if a==b:continue
    x=h.np.frombuffer(a,'u1').reshape(900,1600,4)
    y=h.np.frombuffer(b,'u1').reshape(900,1600,4)
    changed=h.np.any(x!=y,axis=2)
    v,u=h.np.where(changed)
    rows.append([f,u.min(),v.min(),u.max()+1,v.max()+1,len(u)])
    for l,t,r,b in [(495,178,557,240),(325,270,473,480),(504,371,658,435)]:
        changed[t:b,l:r]=False
    assert not changed.any(),f
print(rows[0],rows[-1],len(rows),flush=True)
assert rows[0][0]==3377 and rows[-1][0]==3449
with (h.REV/'TS02_Headwind_v04_4_type_scope.csv').open('w',newline='') as file:
    w=csv.writer(file)
    w.writerow(['F','left','top','right_exclusive','bottom_exclusive','changed_px_1600x900'])
    w.writerows(rows)
