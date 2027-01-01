from base import S

def scene(stage, key):
    common = (S/'press.glsl').read_text('utf8')
    art = dict(etch='Crust', bn='Mezzotint', stellar='Parallax',
               district='district', skerry='Taiga', arcade='Spindles', billow='morning')
    if key == 'egress':
        art.update(limbus='iris', lid='lids', sclera='eyeWhite',
                   back='Sleeve', profile='Return', intaglio='Strata', pilot='Leap', vault='bank')
    else:
        art.update(petal='Bloom', basin='Basins',span='Colonnade',pulse='Current',front='Front', relief='Cameo',plates='Veins', rails='LightRail')
    maps={k:'Art/'+v for k,v in art.items()}
    if key == 'egress':
        maps['choir']='choir'
    return stage.build(key+'.glsl', maps, common)
