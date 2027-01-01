"""Exact CPU vertex/index buffers and camera path as submitted to gravure.vert."""
from puncture import *
import papyrus

class Capture:
    def buffer(self,data):
        return data
    def vertex_array(self,program,descriptors,indices):
        vertices=np.frombuffer(descriptors[0][0],np.float32).reshape(-1,6)
        faces=np.frombuffer(indices,np.uint32).reshape(-1,3)
        return vertices,faces

def folds(data):
    # Capture the same shader's pre-projection coordinates, without redrawing the movie.
    ctx=gl.create_standalone_context(require=330)
    try:
        prog=ctx.program(vertex_shader=src('roll.vert'),varyings=['world','paintXY'])
        table=papyrus.outline()
        rip=ctx.texture((table.shape[1],1),4,table.tobytes(),dtype='f4')
        rip.filter=(gl.LINEAR,gl.LINEAR)
        rip.repeat_x=True
        rip.use(0)
        for key,val in {'Rip':0,'last':tuple(destination),'loc':(0.,0.,0.),'bx':(1.,0.,0.),
                        'by':(0.,1.,0.),'bz':(0.,0.,1.)}.items():
            if key in prog:prog[key].value=val
        aa,bb=241,78
        uv=np.dstack(np.mgrid[-1.:1.:complex(aa),0.:1.:complex(bb)]).astype('f4')
        va=ctx.vertex_array(prog,[(ctx.buffer(uv.tobytes()),'2f','st')])
        buf=ctx.buffer(reserve=aa*bb*5*4)
        g=(np.arange(aa-1)[:,None]*bb+np.arange(bb-1)[None,:]).reshape(-1,1)
        data['fold_tri']=(g+np.array([0,bb,bb+1,0,bb+1,1])).astype('i4').reshape(-1,3)
        data['fold_count']=len(papyrus.leaves)
        for i,(a,w,h,start,full,free,twist) in enumerate(papyrus.leaves):
            end=min(free+13,10972)
            ts=sorted(set(range(start,end,6))|{start,full,end,min(free,end)})
            points=[]
            for t in ts:
                open0=smooth(start,full,t)
                depart=max(0.,(t-full)/(free-full))
                tilt=.21+.16*cos(1.3*i)+1.98*open0+.52*depart
                if i==0:tilt=.175+2.49*open0+.28*depart
                lift=.62*depart**2+.72*depart**4
                prog['hinge'].value=(a,w,h,twist)
                prog['load0'].value=(tilt,lift,float(i))
                va.transform(buf,mode=gl.POINTS,vertices=aa*bb)
                coords=np.frombuffer(buf.read(),dtype='f4').reshape(-1,5)
                assert np.isfinite(coords).all() and np.ptp(coords[:,0])>1
                points.append(coords[:,:3])
            data[f'fold_xyz{i}']=np.stack(points)
            data[f'fold_times{i}']=np.array(ts)
            data[f'fold_uv{i}']=coords[:,3:]
            data[f'fold_hide{i}']=free+14
        print('Fold poses',sum(len(data[f'fold_times{i}']) for i in range(len(papyrus.leaves))))
    finally:
        ctx.release()

def export():
    device=Capture()
    geom=assemble(device,None)
    data={'ids':np.array([x[0] for x in geom]),'goal':destination}
    for i,(kind,(v,tri),lo,hi) in enumerate(geom):
        data[f'v{i}']=v
        data[f't{i}']=tri
    rows=[]
    for f in range(10530,10973):
        eye,r=camera(f)
        axis=np.eye(4)
        axis[:3,:3]=r.T*np.array([1.,-1.,-1.])
        axis[:3,3]=eye
        assert np.allclose(np.linalg.det(axis),1.)
        pos=r@(destination-eye)
        check=.5+pos[:2]/pos[2]*np.array([.91*9/16,.91])
        rows.append([f,36.*.91*9/16,*axis.ravel(),*check])
    data['path']=np.array(rows)
    folds(data)
    np.savez_compressed(work/'RiftLayout.npz',**data)
    print(len(geom),len(rows),sum(len(data[f'v{i}']) for i in range(len(geom))))

if __name__=='__main__':export()
