"""Read-only render of the actual final overprints, split into premultiplied films."""
from frame import *
sys.path.insert(0,str(eighth))
from echo08 import Chase
from turnback import typeplate
reset()

def take():
    scene=Chase(1920)
    shader=scene.end
    def coat(code,value):
        scene.end=code
        scene.passes.pop('grade',None)
        return scene.shot(10109,0)
    def seam(code,key):
        i=code.rindex(key)
        return code[:i]+'c=vec3(PAPERBASE);'+code[i:]
    def render(code,prefix):
        b=coat(code.replace('PAPERBASE','0.'),0)
        w=coat(code.replace('PAPERBASE','1.'),1)
        alpha=255-np.median(w.astype('i2')-b,axis=2).clip(0,255).astype('uint8')
        Image.fromarray(np.dstack((b,alpha))).save(art/(prefix+'.png'))
        print(prefix,round(float(alpha.mean()),2))
    whole=scene.render(10109)
    words=seam(shader,'return lastwords(c,px);')
    render(words,'Last')
    raw=shader.replace('return lastwords(c,px);','return c;')
    render(seam(raw,'vec4 brush=sampleCut(eyelash'),'Lid')
    clear=raw.replace('vec4 brush=sampleCut(eyelash','return c;vec4 brush=sampleCut(eyelash')
    render(seam(clear,'c=bloomprint(c,projectPage(px,1.82)'),'Bloom')
    pale=clear.replace('c=bloomprint(c,projectPage(px,1.82)','return c;c=bloomprint(c,projectPage(px,1.82)')
    render(seam(pale,'c=woodcut(c,p,1.'),'Coves')
    under=pale.replace('c=woodcut(c,p,1.','return c;c=woodcut(c,p,1.')
    basecoat=coat(under,0)
    Image.fromarray(basecoat).save(art/'Loam.png')
    # Same em, alignment, ink and atlas as lastwords, rendered outside the previous segment.
    de=shader.replace('return lastwords(c,px);','return mix(lastwords(c,px),ink,letter(px,30,vec2(1578.,863.),108.,0.));')
    render(seam(de,'return mix(lastwords(c,px)'),'LastDe')
    scene.c.release()
    for name in ('Coves','Bloom','Lid','Last'):
        q=np.asarray(Image.open(art/(name+'.png')))
        basecoat=np.clip(np.rint(q[:,:,:3]+basecoat.astype(float)*(1.-q[:,:,3:4]/255.)),0,255).astype('uint8')
    print('Mean overprint reconstruction error',cv.absdiff(basecoat,whole).mean())
if __name__=='__main__':take()
