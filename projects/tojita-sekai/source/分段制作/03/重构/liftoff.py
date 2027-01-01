"""Director cut only: [3375,3450) context + [3450,4320) new flight."""
import air
import take
from berth import roadstead
from refraction_b import second_print
from milkglass import Ice
from atelier import run

def flight(s,f):
    if not 3375<=f<4320:raise ValueError(f)
    s.edition=True
    if f<3450:air.context(s,f)
    elif 3647<=f<3665:take.weightless(s,f)
    elif f<3718:roadstead(s,f)
    else:second_print(s,f)

if __name__=='__main__':run(flight,review=True,stage_type=Ice)
