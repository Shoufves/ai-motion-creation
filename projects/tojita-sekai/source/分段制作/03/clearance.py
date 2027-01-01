from tidal import *
check()
sea=Sea(320,180)
sea.ctx.enable(gl.DEPTH_TEST)
for f in range(3638,4320):
    eye,rot,lens,O,R=camera(f)
    put(sea.geo,eye=eye,rot=rot,lens=lens,origin=O,pose=R,f=float(f),miles=float(course(f)),shipPass=False,flip=False)
    sea.scene.use()
    sea.scene.clear()
    sea.va[0][0].render(gl.TRIANGLES)
    view=np.frombuffer(sea.scene.read(components=1,attachment=-1,dtype='f4'),np.float32).reshape(180,320)
    depth=.063/np.maximum(1-view,.0001)
    if depth.min()<1.13 or (depth<2.75).mean()>.265:
        print(f,round(depth.min(),2),round((depth<2.75).mean(),2),np.round(eye+[0,0,course(f)],1))
