"""Export the exact chase meshes, UVs and optical axes for the Blender working file."""
from plica import Mesh, over, pose, wing
from backlight import np, work

def save():
    mesh=Mesh()
    over(mesh)
    data={}
    for i,block in enumerate(mesh.blocks):
        unique,indices=np.unique(block[:,:5],axis=0,return_inverse=True)
        data['v%d'%i]=unique
        data['tri%d'%i]=indices.reshape(-1,3).astype(np.int32)
    data['tag']=np.array([b[0,5:] for b in mesh.blocks])
    # +X right, +Y down, +Z forward -> +X right, +Z up, +Y forward.
    m=np.array([[1,0,0],[0,0,1],[0,-1,0]],float)
    data['basis']=m
    planes=[]
    for f in range(9538,9688):
        origin,axes,lens=pose(f)
        x,y,rx,ry,theta,dist=wing(f)
        cam=np.eye(4)
        cam[:3,:3]=m@axes.T@np.diag([1.,-1.,-1.])
        cam[:3,3]=m@origin
        location=m@(origin+axes.T@np.array([(x-960.)/1080/lens,(y-540.)/1080/lens,1.])*dist)
        planes.append([f,lens*36.*9/16,*cam.ravel(),*location])
    data['shots']=np.array(planes)
    np.savez_compressed(work/'Tern08.npz',**data)
    print('Geometry',len(mesh.blocks),'camera frames',len(planes),'triangles',sum(len(b)//3 for b in mesh.blocks))

if __name__=='__main__':save()
