"""Rig the standing, aged machine. Only rotations about the lumbar, shoulder
and elbows, with one common wrist-space target for both hands and the flowers."""
from stage import *
from ochre import P,X,Y,Z

def turn(p,a,v):
    return Matrix.Translation(p)@Matrix.Rotation(radians(a),4,v)@Matrix.Translation(-p)

def bone(base,end,newbase,newend):
    rot=(end-base).rotation_difference(newend-newbase)
    return Matrix.Translation(newbase)@rot.to_matrix().to_4x4()@Matrix.Translation(-base)

def solve(a,b,c,d):
    # Nearest solution to the rest bend on the two-sphere intersection.
    axis=(d-a).normalized()
    rise=((b-a).length_squared-(b-c).length_squared+(d-a).length_squared)/(2*(d-a).length)
    r=sqrt((b-a).length_squared-rise*rise)
    pole=b-a-axis.dot(b-a)*axis
    e=a+axis*rise+pole.normalized()*r
    assert max(abs((e-a).length-(b-a).length),abs((e-d).length-(b-c).length))<.00001
    return bone(a,b,a,e),bone(b,c,e,d)

def key(ob,M,f):
    ob.rotation_mode='QUATERNION'
    ob.location=M.translation
    ob.rotation_quaternion=M.to_quaternion()
    ob.keyframe_insert('location',frame=f)
    ob.keyframe_insert('rotation_quaternion',frame=f)

def plane(sc):
    # Closer physical eye. Same front, no keystone and no animated lens.
    sc.camera.location=(0.,2.237,1.51)
    sc.camera.data.lens=31.4
    sc.camera.data.shift_y=-.007
    sc.camera.data.shift_x=-.048

def action(sc):
    # Store aged paint in local space. Reflections and the cast light still
    # use world-space coordinates while patina travels with its part.
    for m in bpy.data.materials:
        if not m.use_nodes:continue
        t=m.node_tree
        for node in list(t.nodes):
            if node.type!='NEW_GEOMETRY':continue
            links=list(node.outputs['Position'].links)
            if not links:continue
            loc=t.nodes.new('ShaderNodeTexCoord')
            loc.location=node.location-Vector((205,159))
            for link in links:t.links.new(loc.outputs['Object'],link.to_socket)
    group('30 | Load | controls in bind space')
    spine=add('LUMBAR | recoil')
    carry=add('GRASP | both palms and stems',parent=spine)
    head=add('ATLAS | tilt',parent=spine)
    solver={}
    for s in [-1,1]:
        for name in ['Humerus','Ulna']:
            solver[s,name]=add(name+' '+str(s),parent=spine)
    for ctrl in [spine,carry,head,*solver.values()]:ctrl.empty_display_size=.065
    for child in bpy.data.collections['Body | exposure held 34 frames'].children:
        name=child.name
        if name.startswith(('04 | Leg','05 | Leg','03 | Waist','00 |')):continue
        parent=spine
        if name.startswith('08 | Suspension'):parent=solver[int(name.split()[-1]),'Humerus']
        if name.startswith('09 | Elbow'):parent=solver[int(name.split()[-1]),'Ulna']
        if name.startswith(('10 | A cupped','08 | Bouquet')):parent=carry
        hinge=False
        for o in child.objects:
            if o.type not in ('MESH','CURVE'):continue
            if name.startswith('08 | Suspension'):
                if o.name.startswith('Radius | internal'):hinge=True
                if not hinge:
                    o.parent=spine
                    continue
            o.parent=head if name.startswith('01 | Helmet') and not o.name.startswith(('Neck','Collar')) else parent
    bpy.data.collections['Body | exposure held 34 frames'].name='Body | Interlocked hands'
    bp=P(0,266,389)
    base=P(59,447,350)
    for f in range(9469,9503):
        x=f-9469
        push=np.interp(x,[0,3,6,9,13,19,23,26,29,31,33],[0,-.007,.008,.096,.407,.846,.985,1.,.977,.985,.982])
        # Asymmetric settling, less than two pixels at the shoulder.
        torsion=np.interp(x,[0,2,4,7,9,13,18,21,23,24,26,28,30,33],
                          [0,.072,-.016,.027,-.057,.04,-.02,.041,-.028,.087,-.071,.03,-.012,.0])
        roll=np.interp(x,[0,4,7,14,16,22,25,28,30,33],[0,.068,-.019,-.056,-.024,.025,-.044,.017,.006,0.])
        key(spine,turn(bp,-.91*push+torsion,X)@turn(bp,roll,Y),f)
        key(head,turn(P(0,348,163),.74*push-.45*torsion,X),f)
        pair=Matrix.Translation(Vector((.007*push,.119*push,.039*push+.009*torsion)))@turn(base,2.23*push+torsion,X)
        key(carry,pair,f)
        for s in [-1,1]:
            a=P(s*119,316,232)
            b=P(s*124,282,326)
            c=P(80,431,350) if s>0 else P(-1,409,363)
            upper,lower=solve(a,b,c,pair@c)
            key(solver[s,'Humerus'],upper,f)
            key(solver[s,'Ulna'],lower,f)

def assemble(tag):
    bpy.ops.wm.open_mainfile(filepath=str(OUT/'Amber.blend'),load_ui=False)
    sc=bpy.context.scene
    sc.name='The offering | suspended weight'
    sc.render.use_persistent_data=True
    sc.render.image_settings.color_mode='RGBA'
    sc.cycles.use_animated_seed=False
    plane(sc)
    action(sc)
    sc.frame_set(9469)
    sc.render.filepath=str(WORK/tag/'####.png')
    save(OUT/(tag+'.blend'))
    if '--side' in sys.argv:
        ca=next(c for c in sc.objects if c.name.startswith('A | level'))
        sc.cycles.samples=4
        sc.frame_set(9495)
        snap(sc,ca,REV/(tag+'A.png'),960,944)

if __name__=='__main__':assemble(sys.argv[1])
