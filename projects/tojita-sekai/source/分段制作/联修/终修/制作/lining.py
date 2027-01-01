from bench import *
insert('联修/人物')
import nacre
nacre.tmp=lambda:None
import windward,underlock,veil,vault
underlock.OUT=OUT/'tmp'
install=vault.vault
def lining(stage):
    def patch(src):
        return swap(src,'    sky=mix(sky,vault,opened);',(S/'lining06.glsl').read_text('utf8')+'\n    sky=mix(sky,vault,opened);')
    raw=veil.read
    frag=raw(veil.R/'rift.frag').replace('//sky05',raw(veil.FIVE/'sky05.glsl')).replace('//paper',raw(veil.V/'paper.glsl'))
    veil.register(stage,'rift',patch(frag))
    # windward snapshots passes before invoking vault. Keep that dictionary's program alive.
    first=stage.passes['rift']
    install(stage)
    approach=raw(veil.HERE/'approach.glsl')
    frag=swap(frag,'void main(){',raw(veil.HERE/'shell.glsl')+'\nvoid main(){')
    frag=swap(frag,'    sky=mix(sky,vault,opened);',approach+'\n    sky=mix(sky,vault,opened);')
    veil.register(stage,'rift',patch(frag))
    stage.original_rift=first
vault.vault=lining
import pressure
render0=pressure.Arc.render
def render(self,f):
    if f<6990:self.passes['rift']=self.original_rift
    return render0(self,f)
pressure.Arc.render=render
if __name__=='__main__':
    ctx,d=windward.setup()
    def frame(f):return d(f,'Silk')
    ids=[6950,6960,6971,6989,6990,7005,7016,7048,7057,7070,7096,7139]
    if 'test' in sys.argv:
        tile([(f,frame(f)) for f in ids],'lining')
    else:
        encode('Lining06',6925,7139,(frame(f) for f in range(6925,7139)),matrix='bt601',keys=(6990,7050))
        check('Lining06',6925,7139,ids)
