"""Frontispiece. The recovered side elevation is the master, not a scale on
the earlier camera. One static foreground negative, separately exposed air."""
from stage import *
import guardian as g
import atlas as a
import meadow
import zephyr
X,Y,Z=g.X,g.Y,g.Z
U=.00339
def P(x,y,d):return Vector((x,y-260,720-d))*U

def enamel():
    # The wind key is pinned for the sitter. An oxide shoulder follows the
    # rolled corners and dried lacquer recedes into copper on illuminated ridges.
    a.wind.animation_data_clear()
    a.wind.location=(.135,-.105,.027)
    for m in list(bpy.data.materials):
        if not m.use_nodes:continue
        T=m.node_tree
        emit=next((q for q in T.nodes if q.type=='EMISSION'),None)
        metal=next((q for q in T.nodes if q.type=='BSDF_PRINCIPLED'),None)
        if not emit or not metal:continue
        n=Nodes.__new__(Nodes);n.tree=T;n.y={}
        orig=emit.inputs['Color'].links[0].from_socket
        geo=n.new('NewGeometry',-6)
        p=geo.outputs['Position']
        scale=n.new('VectorMath',-5);scale.operation='MULTIPLY'
        n.link(p,scale.inputs[0]);scale.inputs[1].default_value=(1.4,.84,.46)
        patches=n.noise(scale.outputs[0],18.,5.2,-4)
        fine=n.noise(p,189.,2.3,-4)
        edge=n.maths('MULTIPLY_ADD',geo.outputs['Pointiness'],1.39,-.69,-4)
        age=n.maths('MULTIPLY_ADD',patches,.73,n.maths('MULTIPLY',fine,.27,level=-3),-2)
        worn=n.maths('ADD',age,edge,level=-1)
        # Worn edges warm, rolled-in seams read as cool enamel in half light.
        aged=n.ramp(worn,[(.04,'433253'),(.34,'734754'),(.39,'a97569'),
           (.435,'fff3dc'),(.557,'fff9e8'),(.618,'dda46a'),(.646,'8f745b'),
           (.664,'717569'),(.71,'514756'),(.885,'ab6965'),(.99,'ffce5a')],1)
        fleck=n.maths('MULTIPLY_ADD',age,9.4,-5.87,2)
        raw=n.mix(orig,aged,.58,3,'MULTIPLY')
        chip=n.mix(raw,linear('58405c') if m!=a.coal else linear('745965'),fleck,4)
        bronze=m in (a.honey,a.saffron,a.sienna,a.brass,a.copper,g.crown,g.glass)
        if bronze:
            tone=n.ramp(age,[(.04,'572f58'),(.32,'653459'),(.443,'a55b4a'),(.535,'cc7530'),
                    (.593,'e99633'),(.64,'ffd344'),(.724,'ffdf72'),(.94,'fffcca')],5)
            chip=n.mix(chip,tone,.224 if m not in (a.copper,g.glass) else .124,6)
        n.link(chip,emit.inputs['Color'])
        rough=n.maths('MULTIPLY_ADD',patches,.49,.366 if bronze else .229,7)
        n.link(rough,metal.inputs['Roughness'])
        if bronze:metal.inputs['Metallic'].default_value=.74
        col=metal.inputs['Base Color'].links[0].from_socket
        n.link(n.mix(col,aged,.68,10,'MULTIPLY'),metal.inputs['Base Color'])
        s=next(x for x in T.nodes if x.type=='MIX_SHADER')
        s.inputs[0].default_value=.27 if bronze else .31
        for k in list(T.nodes):
            if k.type=='LAYER_WEIGHT':k.inputs['Blend'].default_value=.21
            if k.type=='AMBIENT_OCCLUSION':k.inputs['Distance'].default_value=.052
    for ob in bpy.context.scene.objects:
        if ob.type=='LIGHT':ob.data.energy*=.48
    bpy.context.scene.world.color=(.58,.42,.64)

def cradle():
    g.group('10 | A cupped hand with a supporting hand underneath')
    # The far palm takes the underside of the near wrist, not a second row of knuckles.
    g.limb('Heel | left',(-1,406,364),(48,442,376),[(0,13,15,.66),(.42,22,13,.58),
                       (.8,22,11,.63),(1,21,8,.71)],a.steel,1.7)
    g.limb('Heel | right',(80,426,350),(61,460,351),[(0,14,17,.62),(.35,22,17,.64),
                      (.7,22,17,.6),(1.,22,15,.53)],a.steel,1.7)
    for s in (-1,1):
        for i in range(4):
            j=i-1.5
            if s>0:
                dy=461-10.3*j
                pts=[(77,dy-4,357),(78,dy+7,340),(68,dy+11,332),(57,dy+10,333)]
            else:
                dy=423+i*9.8
                pts=[(29,dy,374),(48,dy+4,375),(60,dy+5,371),(64,dy+6,361)]
            for k,(u,v) in enumerate(zip(pts,pts[1:])):
                g.limb('Flange | finger',u,v,[(0,4.4,4.7,.79),(.18,5.5,5.8,.56),(.77,5.5,5.3,.7),
                        (1.,4.4,4.8,.72)],a.steel if k!=1 else a.copper,.94,N=16)
                a.pin('Pin',a.offset(u,(0,-5,0)),a.offset(u,(0,5,0)),3.6,a.coal)
                if i==0 or s<0:a.bolt(a.offset(u,(0,5,0)),1.54,mat=a.brass)
        if s>0:path=[(53,448,354),(44,456,346),(47,469,337),(59,472,341)]
        else:path=[(11,423,352),(14,439,348),(29,448,351)]
        g.inlay('Opposed thumb | pad',path,a.steel,7.3)
        a.pin('Thumb | pivot',a.offset(path[1],(0,-5,0)),a.offset(path[1],(0,6,0)),6.,a.copper)
    g.bunch()
    M=Matrix.Translation(P(63,453,343))@Matrix.Scale(.886,4)@Matrix.Translation(-P(63,456,346))
    for ob in bpy.data.collections['08 | Bouquet | stems run through the two palms'].objects:
        ob.matrix_world=M

def posture():
    a.U=U;a.P=P;a.elevation()
    a.metal();a.shell()
    g.group('03 | Waist bracket')
    g.rib('Belt',0,[(381,268,49,34,.71),(402,261,62,46,.56),(427,258,66,42,.52),
                    (449,262,54,42,.74)],a.sienna,2.2)
    g.legs()
    a.hands(standing=True);a.service()
    cradle()
    for ob in list(bpy.data.collections['01 | Helmet and neck'].objects):
        if ob.name.startswith(('Neck','Collar','Head')):continue
        # Nod towards the stems about the actual neck ring.
        pivot=P(0,348,163)
        rot=Matrix.Rotation(radians(-7.5),4,'X')
        ob.matrix_world=Matrix.Translation(pivot)@rot@Matrix.Translation(-pivot)@Matrix.Translation(ob.location)
    # Leave one open pressure plate, not a grille over the whole breast.
    for ob in bpy.context.scene.objects:
        if ob.name.startswith(('Raised return','Radiator |','Fork | lip')):
            ob.hide_render=True
        if ob.name.startswith(('Ear | collar','Chest | radiator','Chest | return')):
            ob.hide_render=True
    enamel()

def optics(sc):
    group('00 | Two cameras')
    A=camera('A | level silhouette',(3.85,.356,1.116),(0.,.356,1.116),ortho=2.69)
    B=camera('B | her eye line',(0.,2.57,1.57),(0.,0.,1.57),lens=31.4,shift=-.007)
    sc.camera=B
    return A,B

def assemble(tag,full):
    sc=scene('Pale gold | February light',1920,1080,10 if full else 4)
    sc.render.use_persistent_data=True
    sc.cycles.use_denoising=True
    sc.cycles.denoiser='OPENIMAGEDENOISE'
    sc.frame_start=9469;sc.frame_end=9502
    sc.frame_set(9469)
    layer=group('Body | exposure held 34 frames')
    posture()
    for c in list(sc.collection.children):
        if c==layer:continue
        layer.children.link(c)
        sc.collection.children.unlink(c)
    camA,camB=optics(sc)
    sc.render.film_transparent=True
    sc.render.image_settings.color_mode='RGBA'
    sc.render.filepath=str(WORK/(tag+'Body.png'))
    if full:save(OUT/(tag+'.blend'))
    snap(sc,camA,REV/(tag+'A.png'),960,944)
    snap(sc,camB,WORK/(tag+'Body.png'),1920,1080)
if __name__=='__main__':assemble(sys.argv[1],'--save' in sys.argv)
