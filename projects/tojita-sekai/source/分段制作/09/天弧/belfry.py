"""Limb: travel from eyelash to vault. No changes to the locked memories."""
from mneme import *

class Belfry(Trace):
    def setup(self):
        if self.prepared:return
        super().setup()
        final=read('tangent.frag').replace('vec4 enamel(',read('apse.glsl')+'\nvec4 enamel(')
        final=final.replace('if(mode==1)return','if(mode==13)return citadel(u);\n    if(mode==1)return')
        self.vessel=self.c.program(vertex_shader=read('tangent.vert'),fragment_shader=self.common+read('intaglio.glsl')+final)
        a,b=grid(self.c)
        self.face=self.c.vertex_array(self.vessel,[(a,'2f','xy')],b)
        self.views=self.common+read('intaglio.glsl')+read('arches.frag')
        self.elements=[q for q in self.elements if q[0] not in (56,87,109,121,165,181,191,208,218,241,250,257)]
        self.elements.extend(rig(row) for row in [
            (56,2,1,8.54,3.08,50.,-.126,.34,.373,.77,-.77,.52,.39),
            (87,3,1,8.39,-1.61,52.,-1.39,.431,.491,-.77,.44,.24,.16),
            (110,8,0,8.,4.26,39.,1.16,.34,-.47,.37,-.44,.18,.13),
            (123,5,1,-5.42,-2.6,33.,1.51,.502,.41,.52,-.52,.08,.19),
            (152,2,0,6.63,10.23,41.,-.075,.546,-.61,.83,.41,-.16,.37),
            (164,2,1,4.83,8.12,77.,-.19,.33,-.34,1.47,.4,.62,.54),
            (179,8,1,5.,9.,72.,.05,.273,-.99,-.57,-.37,.7,.43),
            (190,4,0,-11.6,-5.15,79.,-.21,.363,.29,.52,-.24,.54,-.29),
            (200,5,1,-19.08,-7.03,41.,-.318,.41,.27,-.85,-.06,.046,-.48),
            (214,3,1,14.,-7.1,82.,.34,.32,-.84,.27,.22,.21,-.35),
            (226,13,0,-11.37,9.68,116.,.093,.576,.207,.212,.148,-.12,-.09),
            (232,6,1,20.12,-11.96,73.,-.23,.5,.16,-.69,-.43,.35,.36),
            (249,3,0,-13.06,-17.6,108.,.42,.389,-.88,-1.21,-.33,.79,.37),
            (258,4,0,33.,21.1,157.,-.28,.496,-.84,-.43,-.39,.21,.22)])
        self.elements.sort(key=lambda q:q[0])
if __name__=='__main__':run(Belfry)
