from bench import *
insert('联修/人物','07/回光C')
import nacre
nacre.tmp=lambda:None
import ripple,breath
for k in ('TEMP','TMP','TMPDIR'):os.environ[k]=str(OUT/'tmp')
def spring():
    stage=ripple.Lines(1920)
    shader=swap(stage.src,breath.source('corona.glsl'),(S/'radiance.glsl').read_text('utf8'))
    # All collimated layers including the old lake slit are removed at the source.
    left=shader.index('vec2 point=vec2(.071')
    right=shader.index('    return body;',left)
    stage.src=shader[:left]+'''body+=corona(p,frame,rough);
    '''+shader[right:]
    def render(f):
        stage.draw(f)
        stage.run('halation',stage.src,frame=float(f),kind=0)
        return stage.read(3)
    return render
if __name__=='__main__':
    d=spring()
    ids=[8258,8259,8260,8261,8264,8267,8271,8276,8282]
    if 'test' in sys.argv:tile([(f,d(f)) for f in ids],'light')
    else:
        encode('Radiance07',8260,8283,(d(f) for f in range(8260,8283)),matrix='bt601')
        check('Radiance07',8260,8283,ids)
