if(f>10244.5){
        // Both abutments enter as negative paper silhouettes before the gorge takes its colour.
        float b=ss(10244.7,10250.,f);
        vec2 q=p+vec2(.0,(1.-b)*.14);
        vec2 v=vec2(q.x<0.?min(.48,.286+.751*(q.x+.663)):max(.52,.712+.721*(q.x-.698)),
                   .486+.73*q.y+.049*q.x);
        vec4 cliff=plate(Banks,v);
        vec3 pigment=cliff.rgb/max(.003,cliff.a);
        float l=lum(pigment);
        vec3 pale=mix(vec3(.026,.176,.458),mix(ice,white,ss(.35,.77,l)),ss(.21,.38,l));
        float ascend=ss(-.77+1.16*b,-.89+1.16*b,p.y*-.67-abs(p.x)*.47+.13*l);
        c=mix(c,pale,cliff.a*ascend);
    }
