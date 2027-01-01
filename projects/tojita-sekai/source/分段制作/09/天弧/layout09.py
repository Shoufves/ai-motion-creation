"""Exact CPU vertex/index buffers and camera path as submitted to gravure.vert."""
import chasm
import inlay09
from ballistic import *

class Capture:
    def buffer(self,data):
        return data
    def vertex_array(self,program,descriptors,indices):
        vertices=np.frombuffer(descriptors[0][0],np.float32).reshape(-1,6)
        faces=np.frombuffer(indices,np.uint32).reshape(-1,3)
        return vertices,faces

def export():
    device=Capture()
    geom=chasm.collection(device,None)
    geom.extend(chasm.capture(device,None,k,p) for k,p in inlay09.plates())
    data={'ids':np.array([x[0] for x in geom]),'goal':goal}
    for i,(kind,(v,tri),lo,hi) in enumerate(geom):
        data[f'v{i}']=v
        data[f't{i}']=tri
    rows=[]
    for f in range(10530,10795):
        eye,r=aim(f)
        axis=np.eye(4)
        axis[:3,:3]=r.T*np.array([1.,-1.,-1.])
        axis[:3,3]=eye
        assert np.allclose(np.linalg.det(axis),1.)
        pos=r@(goal-eye)
        check=.5+pos[:2]/pos[2]*np.array([.91*9/16,.91])
        rows.append([f,36.*.91*9/16,*axis.ravel(),*check])
    data['path']=np.array(rows)
    np.savez_compressed(work/'CarillonLayout.npz',**data)
    print(len(geom),len(rows),sum(len(data[f'v{i}']) for i in range(len(geom))))

if __name__=='__main__':export()
