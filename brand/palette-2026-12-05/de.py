import math
def srgb2lab(h):
    h=h.lstrip('#'); r,g,b=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    f=lambda c: ((c+0.055)/1.055)**2.4 if c>0.04045 else c/12.92
    r,g,b=f(r),f(g),f(b)
    X=(0.4124*r+0.3576*g+0.1805*b)/0.95047; Y=(0.2126*r+0.7152*g+0.0722*b); Z=(0.0193*r+0.1192*g+0.9505*b)/1.08883
    t=lambda v: v**(1/3) if v>0.008856 else 7.787*v+16/116
    return 116*t(Y)-16, 500*(t(X)-t(Y)), 200*(t(Y)-t(Z))
def de2000(a,b):
    L1,a1,b1=srgb2lab(a); L2,a2,b2=srgb2lab(b)
    C1=math.hypot(a1,b1); C2=math.hypot(a2,b2); Cm=(C1+C2)/2
    G=0.5*(1-math.sqrt(Cm**7/(Cm**7+25**7))); a1p=(1+G)*a1; a2p=(1+G)*a2
    C1p=math.hypot(a1p,b1); C2p=math.hypot(a2p,b2)
    h1p=math.degrees(math.atan2(b1,a1p))%360; h2p=math.degrees(math.atan2(b2,a2p))%360
    dLp=L2-L1; dCp=C2p-C1p
    dh=h2p-h1p
    if C1p*C2p==0: dh=0
    elif dh>180: dh-=360
    elif dh<-180: dh+=360
    dHp=2*math.sqrt(C1p*C2p)*math.sin(math.radians(dh/2))
    Lm=(L1+L2)/2; Cmp=(C1p+C2p)/2
    hm=(h1p+h2p)/2 if abs(h1p-h2p)<=180 else (h1p+h2p+360)/2
    T=1-0.17*math.cos(math.radians(hm-30))+0.24*math.cos(math.radians(2*hm))+0.32*math.cos(math.radians(3*hm+6))-0.20*math.cos(math.radians(4*hm-63))
    dth=30*math.exp(-((hm-275)/25)**2); Rc=2*math.sqrt(Cmp**7/(Cmp**7+25**7))
    Sl=1+0.015*(Lm-50)**2/math.sqrt(20+(Lm-50)**2); Sc=1+0.045*Cmp; Sh=1+0.015*Cmp*T; Rt=-math.sin(math.radians(2*dth))*Rc
    return math.sqrt((dLp/Sl)**2+(dCp/Sc)**2+(dHp/Sh)**2+Rt*(dCp/Sc)*(dHp/Sh))
REF={'Omega purple':'#6D2077','Omega alt purple':'#5C216E','Omega old gold':'#B7A57A','Omega alt gold':'#CDA442',
     'Lakers purple':'#552583','Lakers gold':'#FDB927','LSU purple':'#461D7C','LSU gold':'#FDD023',
     'AKA salmon pink':'#F3B0B1','AKA apple green':'#A8DA61'}
OURS={'Look B violet':'#5A3FB8','Look B yellow':'#FFD24A','Look B pink':'#F7B3CF','Look B green':'#A8DE9A','Look B ink':'#1B1530'}
if __name__=="__main__":
 for n,h in OURS.items():
    print(n,h,' | '.join(f'{k} {de2000(h,v):.1f}' for k,v in REF.items() if (('purple' in k) == ('violet' in n)) or ('pink' in n and 'pink' in k) or ('green' in n and 'green' in k) or ('yellow' in n and 'gold' in k)))
