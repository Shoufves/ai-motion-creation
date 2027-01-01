"""Last centimetre of air. The frozen rivulet starts on the actual shelf."""
from stage import *
import tohand, decks
from decks import V,p

def ice():
    group('16 | Runoff from the upper lip')
    m=paint('Plunge | packed blue ice',['526395','657bb2','9bbdeb','c0e4fc','e4f1ff','fffffd'],rim=.31)
    r=paint('Edge | powdered snow',['92acd7','acbee7','d2e3fa','f4f9ff','f9ffff','ffffff'],rim=.36)
    glass=bpy.data.objects['Drop | volume held by its lip'].active_material
    def frozen(name,sections,mat,seed):
        pts=[];faces=[]
        for j,(x,y,z,w,d) in enumerate(sections):
            for i in range(17):
                a=i/17.*tau
                k=1.+.067*sin(5.*a+.17*j+seed)+.087*cos(4*a-.21*j)
                q=p(x+w*k*cos(a),y+min(.91,w*.23)*sin(5*a+seed),z+d*k*sin(a))
                pts.append(q)
                if j:
                    a0=(j-1)*17+i;a1=(j-1)*17+(i+1)%17
                    faces.append((a0,a0+17,a1+17,a1))
        make(name,pts,faces,mat,True)
    frozen('Ice along the muzzle',[(695,287,52,.8,.7),(693,290,58,11,7),(694,295,60,16,7),
      (695,304,63,14,7),(698,308,65,10,8),(700,324,65,7.9,7),(699,330,65,8,7),
      (702,339,67,6,6),(702,345,68,6.5,5),(703,348,69,5,4),
      (704,358,70,4.3,4.5),(704,368,70,4,4),(705,385,71,2.3,3),(705,391,71,.67,1.)],m,2.)
    frozen('Overhang',[(685,286,54,1.,1.),(687,288,56,15,9),(686,294,62,22,10),
       (685,299,61,21,8),(685,302,64,16,8),(686,306,64,7,5),(686,308,64,.2,.3)],r,3.)
    for i,(x,w,y) in enumerate([(673,3.1,316),(688,5.4,350),(694,2.5,336),(708,3.7,344)]):
        frozen('Splinter',[(x,295,57,1,1),(x+1,300,59,w,4.),(x,308,65,w*.82,3),
              (x-1,y-7,68,1.6,2),(x,y,68,.11,.2)],m,i+.5)
    for j,path in enumerate([[(689,299,72),(694,308,73),(695,320,73),(699,331,71),(699,345,73)],
            [(702,313,71),(702,328,71),(705,339,73),(705,350,74),(706,358,73)],
            [(702,358,74),(703,373,74),(705,386,74)],[(687,303,70),(688,328,70),(688,342,71)]]):
        rod('Skylight | ice edge',[p(*v) for v in path],(.91-.15*j)*V,glass)
    ob=bpy.data.objects['Drop | volume held by its lip']
    for key,f in zip(ob.data.shape_keys.key_blocks,[9399,9408,9418,9423,9424,9425,9427,9429,9430,9431]):
        lift=.59*max(f-9423,0)**2
        for v in key.data:v.co.y+=lift*V

def build(tag):
    bpy.ops.wm.open_mainfile(filepath=str(OUT/'Melt.blend'),load_ui=False)
    sc=bpy.context.scene
    sc.name=tag
    sc.render.filepath=str(WORK/tag/'####.png')
    sc.camera.data.ortho_scale=1920.*V/1.31
    sc.camera.location.x=V*(705.+(960.-352.)/1.31)
    sc.camera.location.y=-V*(386.+(540.-535.)/1.31)
    tohand.droplet()
    ice()
    sc.frame_set(9399)
    save(OUT/(tag+'.blend'))
if __name__=='__main__':build(sys.argv[1])
