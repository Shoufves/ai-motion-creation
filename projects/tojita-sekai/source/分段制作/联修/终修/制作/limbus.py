from bench import *
sys.path.insert(0,str(S/'Egress10'))
import project
def draw():
    s=project.Stage(1920)
    return s.picture
if __name__=='__main__':
    ids=[11781,11786,11790,11791,11792,11793,11794,11795,11796]
    render=draw()
    if 'test' in sys.argv:tile([(f,render(f)) for f in ids],'limbus')
    else:
        encode('Limbus10',11778,11796,(render(f) for f in range(11778,11796)))
        check('Limbus10',11778,11796,ids)
