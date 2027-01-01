"""Covenant: two small optical passes at the original camera and frame numbers."""
from stage import *
from decks import p, V

def reopen(src,tag):
    bpy.ops.wm.open_mainfile(filepath=str(OUT/(src+'.blend')),load_ui=False)
    sc=bpy.context.scene
    sc.name=tag
    sc.render.filepath=str(WORK/tag/'####.png')
    return sc

def frost(tag):
    sc=reopen('Rime',tag)
    group('17 | Snowfield out of frame | reflection only')
    # A large stretch of distant snow, the far embrasure and a broken patch of
    # bright sky are reflected in the surface, never visible to camera rays.
    def card(name,bounds,z,tone,power):
        m=bpy.data.materials.new('Source | '+name)
        n=Nodes(m)
        n.emit(linear(tone)).inputs['Strength'].default_value=power
        ob=make(name,[p(705+x,420+y,z) for x,y in bounds],[tuple(range(len(bounds)))],m)
        ob.visible_camera=False
        ob.visible_shadow=False
        return ob
    card('Far ridge',[(-1250,-200),(-210,-180),(390,-42),(910,-154),(1420,-100),
                      (1420,1350),(-1250,1360)],327,'1d2749',.74)
    card('Sun on a snowdrift',[(-1060,247),(-197,268),(11,195),(283,238),(970,170),
                         (982,840),(-1060,820)],309,'e7efff',1.74)
    card('Sun on the upper lip',[(-280,-228),(-239,-256),(-90,-183),(-167,-120),(-215,-113)],284,'fff8ef',91.)
    card('Sun through a crack',[(-116,-176),(-65,-154),(-81,-130),(-131,-125)],285,'deeeff',38.)
    card('High wall',[(-526,-345),(-315,-325),(-295,347),(-468,286)],262,'233265',.6)
    card('Broken snow',[(-483,-69),(-431,-14),(-336,20),(-364,59),(-515,52)],243,'eefcff',14.)
    card('Cornice',[(215,-372),(296,-438),(272,79),(194,132)],275,'c5e5ff',11.)
    glass=bpy.data.materials.new('Snowmelt | dielectric, n = 1.333')
    n=Nodes(glass)
    node=n.new('BsdfGlass')
    node.inputs['IOR'].default_value=1.333
    node.inputs['Color'].default_value=(.979,.994,1.,1.)
    node.inputs['Roughness'].default_value=.012
    n.link(node.outputs[0],n.new('OutputMaterial',1).inputs[0])
    for key in ['Drop | volume held by its lip','Drop | meniscus']:
        o=bpy.data.objects[key]
        o.active_material=glass
    o=bpy.data.objects['Drop | volume held by its lip']
    sub=o.modifiers.new('Optical normals','SUBSURF');sub.levels=1;sub.render_levels=2
    sc.cycles.max_bounces=10
    sc.cycles.sample_clamp_indirect=120.
    sc.cycles.samples=512
    sc.cycles.blur_glossy=0.
    sc.cycles.use_adaptive_sampling=True
    sc.cycles.adaptive_min_samples=32
    sc.cycles.adaptive_threshold=.008
    # The crop is a sample budget, not a different camera. This entire
    # view can also be rendered at high quality by disabling Render Region.
    r=sc.render
    r.use_border=True
    r.use_crop_to_border=True
    r.border_min_x=296/1920.;r.border_max_x=408/1920.
    r.border_min_y=360/1080.;r.border_max_y=592/1080.
    sc.frame_set(9399)
    save(OUT/(tag+'.blend'))

def leaves(tag):
    sc=reopen('Evergreen',tag)
    for o in sc.objects:
        if o.type in ('MESH','CURVE'):o.hide_render=True
    m=bpy.data.objects['Wall | light well'].active_material.copy()
    m.name='Lighting only | at the open hand'
    nodes=m.node_tree.nodes
    # Read the same stencil through the very same moving canopy.
    ramp=next(n for n in nodes if n.type=='VALTORGB')
    target=next(n for n in nodes if n.type=='EMISSION')
    m.node_tree.links.new(ramp.outputs[0],target.inputs['Color'])
    group('26 | The hand under the canopy')
    # Fingertips are nearest the old watch, wrist nearer the camera.
    make('Dapple receiver',[p(-125,940,416),p(1483,940,339),p(1483,-102,135),p(-125,-102,174)],[(0,1,2,3)],m)
    sc.render.resolution_percentage=50
    sc.cycles.samples=2
    sc.frame_set(9432)
    save(OUT/(tag+'.blend'))

if __name__=='__main__':
    {'frost':frost,'leaves':leaves}[sys.argv[1]](sys.argv[2])
