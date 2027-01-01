"""Director assembly only. 3375..3449 context; the recast itself starts at 3450."""
import air
from atelier import run
from release import passage

def timeline(s,f):
    if not 3375<=f<4320:
        raise ValueError(f)
    s.edition=True
    if f<4139:
        air.lead(s,f)
    else:
        passage(s,f)

if __name__=='__main__':run(timeline,review=True)
