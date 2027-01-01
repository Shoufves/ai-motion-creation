"""The wind negative. No collection from the messenger is rendered by this camera."""
from stage import *
import ochre as o
import guardian as g
from guardian import Brush,X,Y,Z
import meadow,zephyr
rng=Random(1526)
def overhang():
    group('27 | Overhanging boughs in the lens margin')
    colors=[paint('Willow-green '+str(k),v,fog=.044) for k,v in enumerate([
       ['675889','588181','699978','b6d36f','f0e994','fff3c4'],
       ['717191','789488','c6cd8e','b4c960','e7d166','fffbef'],
       ['717aa9','719d8d','8ab194','b3da92','c1dc75','fdf9b8']])]
    bark=paint('Apple bark',['736489','987788','b79891','deae82','f1d5ac','fffcea'],fog=.054)
    for i,(x,y,z,r) in enumerate([(1.22,.67,1.58,.17),(-2.28,-1.43,1.79,.24),
                            (-3.21,-3.9,1.38,.43),(4.39,-10.,1.83,.68)]):
        p=Vector((x,y,z))
        tail=Vector((-r if x>0 else r,0.,.055))
        for j in range(11):
            end=p+tail*rng.uniform(.39,2.)+Vector((rng.uniform(-.4,.4)*r,.2*r,r*rng.uniform(-.6,.8)))
            stem=rod('Bough',[p-tail*2.,p,end],.035*r,bark)
            area=Brush()
            for k in range(53):
                start=end+r*Vector((rng.gauss(0.,.19),rng.gauss(0.,.22),rng.gauss(0.,.24)))
                angle=rng.uniform(-pi,pi)
                direct=Vector((cos(angle),0.,sin(angle)))
                a=rng.uniform(.14,.34)*r
                area.leaf(start,start+direct*a,direct.cross(Y),a*.34,Y,a*.23,a*.03,3,5)
            q=area.finish('Moving apple leaves',colors[j%3])
            q.parent=stem
            # Rotate round the real branch root. Do not drift the tree.
            anchor=p-tail*2.
            for s in stem.data.splines:
                for u in s.bezier_points:u.co-=anchor
            q.location=-anchor
            stem.location=anchor
            for t in range(7):
                a=t/6.
                stem.rotation_euler.y=.17*sin(5.6*a+i*.9+j*.31)+.054*cos(9*a-1.9*j)
                stem.keyframe_insert('rotation_euler',frame=9469+round(33*a))

def bake(tag):
    sc=scene('Air | garden in flower',1920,1080,3)
    sc.frame_start=9469;sc.frame_end=9502
    g.palette_botany()
    meadow.stonework();meadow.white_field();meadow.sky()
    zephyr.gust();overhang()
    # The path is the interruption between two breezes, one in the near field
    # and a slower one in the tree line behind the wall.
    for obj in bpy.data.collections['23 | Birch and trailing ivy'].objects:
        if obj.name.startswith(('Crown wash','Birch','Twig')):obj.location.x+=.03
    for obj in bpy.data.collections['25 | Flowering banks at the side of the path'].objects:
        obj.scale.z=.942
    for ob in bpy.data.collections['20 | The old aerial line'].objects:
        if ob.name.startswith('Whiteway'):ob.hide_render=False
    sc.render.filepath=str(WORK/tag/'####.png')
    sc.render.use_persistent_data=True
    o.optics(sc);sc.frame_set(9469)
    save(OUT/(tag+'.blend'))
if __name__=='__main__':bake(sys.argv[1])
