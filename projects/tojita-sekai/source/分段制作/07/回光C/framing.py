"""Check absolute pixel registration inside the final gate, with the actual glove and type."""
from chime import *

def frame(tag,sets):
    w=1920
    engine=Chime(w)
    a=engine.mix
    samples=[]
    try:
        for art,f in sets:
            a.tex['token'].write(rgb(ART/(art+'.png')).tobytes())
            view=engine.render(f)
            path=REV/f'{tag}_{art}_{f}.png'
            assert not path.exists()
            Image.fromarray(view).save(path,compress_level=3)
            samples.append((f,view))
        sheet(tag,samples,height=531,cols=1)
    finally: engine.c.release()

if __name__=='__main__':
    frame(sys.argv[1], [(p,9495) for p in sys.argv[2:]])
