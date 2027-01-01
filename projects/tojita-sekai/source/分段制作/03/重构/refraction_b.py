"""Local changes in F3647..3664 and F4165..4191 only, using the original assembly."""
from refraction import timeline,run

def second_print(s,f):
    s.polish=3647<=f<3665 or 4165<=f<4192
    timeline(s,f)

if __name__=='__main__':run(second_print,review=True)
