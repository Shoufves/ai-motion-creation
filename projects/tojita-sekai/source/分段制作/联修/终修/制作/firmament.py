from limbus import *
a,b=11866,12283
ids=[11866,11880,11893,11907,11918,11931,11947,11979,12018,12052,12098,12132,12185,12226,12281]
if __name__=='__main__':
    d=draw()
    if 'test' in sys.argv:tile([(f,d(f)) for f in ids],'aircheck')
    else:
        encode('Canopy10',11936,b,(d(f) for f in range(11936,b)),keys=(12040,12154))
        check('Canopy10',11936,b,ids)
