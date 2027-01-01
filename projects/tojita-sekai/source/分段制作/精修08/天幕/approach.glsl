    float onset=ss(6990.,7026.,f);
    float lung=turn.x*(.11+.47*turn.y+.73*turn.z+.74*turn.w);
    float spread=lowerLip-upperLip;
    vec2 shellFar=canopy(p.x+.37+.07*lung,upperLip,9.5);
    shellFar.y-=.047*sq(p.x+.37+.07*lung);
    vec2 shellMid=canopy(p.x-.23+.19*lung,upperLip,6.68);
    shellMid.y-=.073*sq(p.x-.23+.19*lung);
    vec3 space=mix(vec3(.011,.034,.167),vec3(.032,.181,.544),
                   ss(.02,.96,1.+upperLip/max(.017,spread))*.68);
    space+=vec3(.04,.096,.135)*(stroke-.44)+vec3(.023,.059,.109)*rim;
    space+=vec3(.023,.061,.135)*exp(-abs(upperLip+.105)*15.);
    float reachTown=min(1.45,spread*1.08+.207)*ss(-.08,.15,spread);
    float splay=force.w+.8*lung;
    vec3 structure=skyline(space,city,shellFar,lowerLip,reachTown*1.19,
                           .18-.08*lung,.74,.457,splay,.16,.71);
    structure=skyline(structure,city,shellMid,lowerLip,reachTown*.84,
                      .42-.27*lung,.89,.56,splay,.91,.92);
    float lane=upperLip+(.047+.031*turn.z)*ss(.0,.37,spread);
    float glimmer=ss(.0,.83,cos(1.53*p.x+.72*lung));
    vec2 hazeUV=vec2(.53+.189*p.x+.015*lung,.12-.94*upperLip);
    float smoke=texture(mist,hazeUV).a;
    structure=mix(structure,dusk,smoke*.17*ss(.0,.41,lowerLip));
    structure=mix(structure,azure,.27*lipLine(lane,.003));
    structure+=vec3(.067,.14,.169)*glimmer*exp(-41.*abs(lane));
    structure=mix(structure,vec3(.68,.897,1.),.23*exp(-abs(upperLip)*39.));
    vault=mix(vault,structure,onset);
    vec2 fascia=canopy(p.x+.64+.13*lung,upperLip-.017,5.62);
    fascia.y-=.089*sq(p.x+.64+.13*lung);
    vec3 capLight=ceramic(sky,city,fascia,-.22*lung,.068+.047*lung,.43,stroke);
    sky=mix(sky,capLight,onset*ss(-.021,.004,upperLip)*ss(.08,.021,upperLip)*.45);
