if(kind>=975.){
        float age=b-(kind-1000.);
        float t=clamp(age,-.95,1.12);
        float q=1.48*t+.95*t*t;
        a+=color*q;
    }
