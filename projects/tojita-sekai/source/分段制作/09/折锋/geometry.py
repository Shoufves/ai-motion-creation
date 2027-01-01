"""Editable camera, unshaded meshes and motion sampled from the actual Shear vertex shaders."""
from shear import *

class Capture:
    def buffer(self,data):
        return data
    def vertex_array(self,program,descriptors,indices):
        vertices=np.frombuffer(descriptors[0][0],np.float32).reshape(-1,6)
        faces=np.frombuffer(indices,np.uint32).reshape(-1,3)
        return vertices,faces

def grid(u,v):
    return np.dstack(np.mgrid[-1.:1.:complex(u),0.:1.:complex(v)]).astype('f4')

def sampled(data,wings):
    ctx=gl.create_standalone_context(require=330)
    count=0
    def add(name,code,uv,poses,params,start,hide):
        nonlocal count
        a,b=uv.shape[:2]
        idx=(np.arange(a-1)[:,None]*b+np.arange(b-1)[None,:]).reshape(-1,1)
        data[f'fold_tri{count}']=(idx+np.array([0,b,b+1,0,b+1,1])).astype('i4').reshape(-1,3)
        # Transform feedback captures world position before multiplication by projection.
        code=code.replace('void main(){','out vec3 archPos;\nvoid main(){')
        vec='q' if name.startswith('Fibre') else 'rel'
        code=code.replace('gl_Position=',f'archPos={vec}+loc;gl_Position=')
        prog=ctx.program(vertex_shader=code,varyings=['archPos'])
        va=ctx.vertex_array(prog,[(ctx.buffer(uv.tobytes()),'2f','st')])
        buf=ctx.buffer(reserve=a*b*3*4)
        out=[]
        for t in poses:
            eye,B=camera(t)
            kv=dict(loc=tuple(eye),last=tuple(destination),bx=tuple(B[0]),by=tuple(B[1]),bz=tuple(B[2]),f=float(t))
            for key,v in {**kv,**params}.items():
                if key in prog:prog[key].value=v
            va.transform(buf,mode=gl.POINTS,vertices=a*b)
            pts=np.frombuffer(buf.read(),dtype='f4').reshape(-1,3)
            assert np.isfinite(pts).all() and np.ptp(pts,axis=0).max()>.01,(name,t)
            out.append(pts)
        data[f'fold_xyz{count}']=np.stack(out)
        data[f'fold_times{count}']=np.asarray(poses,dtype='i4')
        data[f'fold_uv{count}']=uv.reshape(-1,2).copy()
        data[f'fold_hide{count}']=hide
        data[f'fold_start{count}']=start
        data[f'fold_name{count}']=name
        count+=1
        va.release();prog.release();buf.release()
    fold='#version 330\nuniform float f;\n'+shader('hinge.glsl')
    corners=fold+shader('dogear.glsl')
    uv=grid(241,78)
    edge=shader('bridge.glsl')
    def atframes(a,b,step,*extra):
        return sorted(set(range(a,b,step))|set(extra)|{b})
    try:
        # The two folded banks carry the same release offsets used at each end of the printed vein.
        for i,Q in enumerate(wings):
            k=10+i
            flat=Q[:,:,3:5].astype('f4')
            poses=atframes(10740,10765,1)
            release='#version 330\nuniform float f;uniform vec3 loc;in vec2 st;in vec3 position;\n'+edge
            release+='void main(){vec3 rel=release(position,'+str(k)+'.)-loc;gl_Position=vec4(rel,1.);}'
            release=release.replace('void main(){','out vec3 archPos;void main(){').replace('gl_Position=', 'archPos=rel+loc;gl_Position=')
            prog=ctx.program(vertex_shader=release,varyings=['archPos'])
            V,T=mount(Capture(),None,k,Q)[1]
            va=ctx.vertex_array(prog,[(ctx.buffer(V[:,:3].copy().tobytes()),'3f','position')])
            buf=ctx.buffer(reserve=len(V)*3*4)
            frames=[]
            for f in poses:
                prog['f'].value=float(f)
                va.transform(buf,mode=gl.POINTS,vertices=len(V))
                frames.append(np.frombuffer(buf.read(),dtype='f4').reshape(-1,3))
            assert np.ptp(np.array(frames)[:,len(V)//2,0])>10
            data[f'fold_tri{count}']=T
            data[f'fold_xyz{count}']=np.stack(frames)
            data[f'fold_times{count}']=np.array(poses)
            data[f'fold_uv{count}']=flat.reshape(-1,2)
            data[f'fold_start{count}']=10637
            data[f'fold_hide{count}']=10787
            data[f'fold_name{count}']='Leaf bank '+str(i)
            count+=1
            va.release();prog.release();buf.release()
        anchors={'anchor0':vec(wings[1][131,160,:3]),'anchor1':vec(wings[0][131,160,:3])}
        for side in (-1.,1.):
            suf=' L' if side<0 else ' R'
            add('Flower'+suf,shader('vein.vert').replace('#include JOINT',edge),uv,
                atframes(10739,10753,1),dict(side=side,**anchors),10707,10765)
            add('Cloud stock'+suf,fold+shader('curl.vert'),uv,atframes(10626,10964,7,10791,10806,10830,10932),
                dict(side=side),10532,10974)
            add('Tongue'+suf,fold+shader('tongue.vert'),uv,atframes(10700,10964,6,10769,10782,10795,10812),
                dict(side=side),10707,10974)
            add('Crease'+suf,corners+shader('dogear.vert'),uv,atframes(10800,10965,4,10806,10933,10941),
                dict(side=side),10532,10974)
        for i in range(24):
            add(f'Fibre {i:02d}',corners+shader('fibre.vert'),grid(3,61),
                atframes(10733,10971,5,10941,10952,10960),dict(key=float(i)),10733,10974)
    finally:ctx.release()
    data['fold_count']=count

def export():
    device=Capture()
    islands=list(archipelago())
    geom=assemble(device,None)[:9]
    geom.extend(mount(device,None,4,a) for a in landfall())
    geom.extend(mount(device,None,5,a) for a in islands[:10])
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
    sampled(data,islands[10:12])
    np.savez_compressed(work/'ShearLayout.npz',**data)
    print(len(geom),len(rows),sum(len(data[f'v{i}']) for i in range(len(geom))))

if __name__=='__main__':export()
