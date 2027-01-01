"""Convergent eyelines. Reopen the two approved sets and adjust optics,
the actual water volume and the return of the stair at frame left."""
from stage import *
from decks import V,p
import decks

def droplet():
    ob=bpy.data.objects['Drop | volume held by its lip']
    keys=ob.data.shape_keys.key_blocks
    for key,f in zip(keys,[9399,9408,9418,9423,9424,9425,9427,9429,9430,9431]):
        t=(f-9399)/32.
        k=max(0.,f-9423)
        release=min(1.,k/2.75)
        growth=min(1.,t*1.27)
        w=(7.4+11.2*growth)*(1.-.092*sin(pi*release))
        h=9.+13.5*growth+6.7*sin(pi*release)
        vtx=[]
        for j in range(27):
            v=j/26
            # Thin neck before break-up, circular body once detached.
            b=1.-(.575-.41*release)*cos(pi*v)
            rad=w*(sin(pi*v)**(.64-.12*release))*b
            y=386.+2*h*v+1.48*k*k+release*5.
            for i in range(40):
                a=tau*i/40
                vtx.append(p(705.+rad*cos(a)-v*1.6*t,y,74+rad*sin(a)))
        key.data.foreach_set('co',np.asarray(vtx,dtype='f').ravel())
    ob.data.vertices.foreach_set('co',np.asarray([v.co[:] for v in keys[0].data],dtype='f').ravel())
    glass=ob.active_material
    n=Nodes.__new__(Nodes);n.tree=glass.node_tree;n.y={}
    e=next(k for k in n.tree.nodes if k.type=='EMISSION')
    mix=next(k for k in n.tree.nodes if k.type=='MIX_SHADER')
    mix.inputs[0].default_value=.304
    geo=n.new('NewGeometry',-4)
    val=n.new('VectorMath',-3);val.operation='DOT_PRODUCT'
    n.link(geo.outputs['Normal'],val.inputs[0])
    val.inputs[1].default_value=(-.475,.477,.738)
    # The bright rim and a narrow sky reflection oppose a dark lower lens.
    spec=n.ramp(val.outputs['Value'],[(0.,'151332'),(.21,'223975'),(.43,'2261bf'),
                 (.46,'66e6ef'),(.57,'afd6ee'),(.8,'315eb1'),(.945,'2c56a8'),(.957,'f6ffff'),(1.,'ffffff')],-2)
    facing=n.new('LayerWeight',-3)
    q=n.maths('MULTIPLY_ADD',facing.outputs['Facing'],5.2,-2.2,level=-1)
    g=n.mix(spec,linear('f6ffff'),q,0)
    n.link(g,e.inputs[0]);e.inputs[1].default_value=1.62

def build(mode,tag):
    bpy.ops.wm.open_mainfile(filepath=str(OUT/(mode+'.blend')),load_ui=False)
    sc=bpy.context.scene
    sc.render.filepath=str(WORK/tag/'####.png')
    sc.name=tag
    if mode=='Melt':
        sc.camera.location.x+=77.*V/1.244
        droplet()
    else:
        # Extend the 26px of exposed stair using the return surface.
        scale=1.316
        sc.camera.data.ortho_scale=1920.*V/scale
        sc.camera.location.x=(960.-31.)*V/scale
        sc.camera.location.y=-(540.+110.)*V/scale
        group('25 | Landing at frame left')
        m=bpy.data.objects['Wall | light well'].active_material
        m=m.copy()
        for node in m.node_tree.nodes:
            if node.type=='TEX_IMAGE' and node.extension=='EXTEND':node.extension='MIRROR'
        decks.W=1672;decks.H=941
        decks.wall('Bannister | edge',-48,0,.1,941,-198,m,7)
    sc.frame_set(sc.frame_start)
    save(OUT/(tag+'.blend'))
if __name__=='__main__':build(*sys.argv[1:3])
