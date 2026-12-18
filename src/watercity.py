"""Common geometry for the Nandu handscroll. Y points up."""
import numpy as np, random, math, struct, os, json, sys, time, hashlib
from math import pi,sin,cos,sqrt,atan2
from pathlib import Path
from functools import lru_cache
R=random.Random(1597)
un=R.uniform;pick=R.choice
OUT=Path(os.environ.get('NANDU_OUT','.'))
allFaces=[]
vessels=[]
O=X=Z=0.; C=1.;S=0.
def space(x=0,z=0,angle=0):
    global X,Z,C,S
    X=x;Z=z;C=cos(angle);S=sin(angle)
def w(v):
    x,y,z=v
    return (x*C-z*S+X,y,x*S+z*C+Z)
def tri(a,b,c,t,m=0):
    allFaces.append((w(a),w(b),w(c),t,m))
def q(a,b,c,d,t,m=0):
    tri(a,b,c,t,m);tri(a,c,d,t,m)
def tint(c,k):return sum(int(min(255,max(0,((c>>s)&255)*k)))<<s for s in (16,8,0))
def box(x,y,z,sx,sy,sz,t,m=0):
    a=x-sx/2;b=x+sx/2;h=y+sy;u=z-sz/2;v=z+sz/2
    q((a,h,u),(a,h,v),(b,h,v),(b,h,u),t,m)
    q((a,y,u),(b,y,u),(b,y,v),(a,y,v),t,m)
    for i,j,k,l in [(a,u,b,u),(b,u,b,v),(b,v,a,v),(a,v,a,u)]:
        q((i,y,j),(i,h,j),(k,h,l),(k,y,l),t,m)
def beam(a,b,r,t,r2=None,n=4):
    if r2 is None:r2=r
    x,y,z=a;u,v,j=b;dx=u-x;dy=v-y;dz=j-z
    l=max(.000001,sqrt(dx*dx+dy*dy+dz*dz));k=atan2(dz,dx)
    m=sin(k);d=cos(k);e=dy/l;f=sqrt(dx*dx+dz*dz)/l
    for i in range(n+1):
        p=(i+.5)*2*pi/n;h=cos(p);o=sin(p);g=-m*h+d*e*o;qa=d*h+m*e*o
        A=(x+r*g,y-r*f*o,z+r*qa);B=(u+r2*g,v-r2*f*o,j+r2*qa)
        if i:q(U,V,B,A,t)
        U,V=A,B
def bulb(x,y,z,r,h,t,n=6,m=0,rz=1):
    for i in range(n+1):
        a=2*pi*i/n;u=cos(a)*r;v=sin(a)*r*rz
        b=(x+u*.72,y+h*.57,z+v*.72);c=(x+u,y-h*.23,z+v)
        if i:
            tri((x,y+h,z),B,b,t,m);q(B,D,c,b,t,m);tri(D,(x,y-h,z),c,t,m)
        B,D=b,c
ivory=0xeee0c5
wood=0x5a392b
tile=0x354351
gold=0xe2b35e
sienna=0xa54229
clay=0xcaaa86
water=-1.32
# Idle motion metadata stays separate from the rigid export.
poses=[]
def living(draw):
    from functools import wraps
    @wraps(draw)
    def mark(x,y,z,*args,**kwargs):
        begin=len(allFaces)
        origin=w((x,y,z))
        draw(x,y,z,*args,**kwargs)
        if y<.42:poses.append((begin,len(allFaces),origin))
    return mark
@living
def person(x,y,z,h=1,t=None):
    col=t or pick([0x426274,0x354962,0x455865,0x935343,0xd5bd96,0xa37256,0x374446,0x6d7164])
    # Long robe, contrasted sash, split sleeves and cloth cap or topknot.
    b=y+h*.22;top=y+h*1.22
    for i in (-1,1):
        beam((x+i*.105*h,y,z+.04*i),(x+i*.085*h,b+.25*h,z),.081*h,0x302b2d)
        beam((x+i*.16*h,y+1.12*h,z),(x+i*.297*h,y+.72*h,z+.14*h),.115*h,col,.144*h)
    beam((x,b,z),(x,top,z),.341*h,col,.246*h,5)
    beam((x,y+h*.791,z),(x,y+h*.855,z),h*.313,0x53332d,h*.307,5)
    bulb(x,y+1.34*h,z,h*.145,.202*h,0xd59566,5)
    for side in (-1,1):
        tri((x+.021*h*side,y+.868*h,z+side*.254*h),(x-.16*h*side,y+1.216*h,z+side*.158*h),(x-.082*h*side,y+1.211*h,z+side*.188*h),0xe3d4b4)
    bulb(x,y+1.474*h,z,h*.175,.093*h,0x2e2728,5)
    hat=R.random()
    if hat<.21:bulb(x,y+1.525*h,z,h*.318,.139*h,0xb88245,6)
    elif hat<.68:beam((x,y+1.48*h,z),(x,y+1.66*h,z),.15*h,0x27252a,.096*h,5)
    else:bulb(x,y+1.591*h,z,.08*h,.106*h,0x211f20,4)
def roof(x,y,z,w,d,rise,focus):
    shade=pick([0x515c66,0x47525a,0x535a5a,0x535765,0x465264])
    for side in (-1,1):
        def dot(t,u):return (x+t*w/2,y+rise*((1-u)**1.48)+abs(t)**7*(.19+u*.29),z+side*d*.5*u)
        for i in range(-4,4):
            for j in range(3):
                u=i/4;v=j/3
                q(dot(u,v),dot(u+.25,v),dot(u+.25,v+1/3),dot(u,v+1/3),tint(shade,1+.08*(2-j)))
            beam(dot(i/4,1),dot((i+1)/4,1),.115,0x283035)
        if focus:
            for i in range(22):
                a=(i/21-.5)*2
                for v in [0,.5]:
                    beam(dot(a,v),dot(a,v+.5),.036,0x777b76)
    beam((x-w/2,y+rise+.16,z),(x+w/2,y+rise+.16,z),.139,tile)
    for l in [-1,1]:beam((x+l*w*.44,y+rise+.14,z),(x+l*w*.51,y+rise+.46,z),.127,tile,.064)
def house(x,z,w,d,k,front=False,base=0):
    y=base+2.85*k
    stucco=pick([0xfff2d8,0xf1e3c7,0xf1e3c7,0xc9baa5,0xdac9ae])
    box(x,base,z,w,y-base,d,stucco)
    roof(x,y,z,w+.82,d+1,un(.98,1.48),front)
    for side in ((1,-1) if front else (1,)):
        zz=z+side*(d*.5+.09)
        for i in range(k):
            h=base+i*2.85
            box(x,h+2.49,zz,w+.08,.235,.225,wood)
            box(x,h+.09,zz,w+.02,.19,.2,wood)
            for j in range(4):
                u=x+w*(j/3-.5)
                box(u,h,zz,.138,2.7,.158,wood)
                if j<3:
                    b=u+w/6
                    box(b,h+(.22 if not i else .9),zz,w*.255,2 if not i else 1.22,.13,0x43362b)
                    if front:
                        for t in (-1,0,1):
                            box(b+t*.35,h+.92,zz+side*.07,.049,1.16,.047,0xb28b67)
        if front:
            box(x,y-1.05,zz+side*.22,2.24,.56,.125,0x432724)
            for j in (-1,0,1):box(x+.55*j,y-.974,zz+side*.296,.26,.33,.023,gold)
            if k==2:roof(x,y-2.98,zz-.251*side,w+.22,1.8,.31,False)
            for j in (-1,1):
                zz1=zz+side*.42
                beam((x+w*j*.395,y,zz1),(x+w*j*.395,y-1.21,zz1),.026,wood)
                bulb(x+w*j*.395,y-1,zz1,.26,.376,0xcb3921,7)
    if front:
        for a in [-1,1]:
            px=x+a*w*.5
            for j in [-1,1]:
                i=(px,y-.03,z);f=(px,y+1.16,z);t=(px,y+.12,z+j*d*.5)
                tri(i,f,t,stucco)
            box(px,base+.05,z,.108,.37,d,0x82796a)
            for j in [-1,1]:
                box(px+.036*a,base+1.64,z+j*d*.179,.08,.64,.524,0x5e5040)
                for v in (-.14,0,.14):box(px+.079*a,base+1.64,z+j*d*.179+v,.031,.654,.045,0xb18b67)
def tower(x,z,y,n,size):
    for i in range(n):
        r=size*(.887**i)
        b=y+2.385*r
        def edge(j,rho,h):
            a=j*pi/4+.1;return (x+r*rho*cos(a),h,z+r*rho*sin(a))
        for j in range(8):
            p=lambda a,h:edge(a,1.88,h)
            q(p(j,y),p(j+1,y),p(j+1,b),p(j,b),ivory)
            q(p(j+.15,y+.42*r),p(j+.85,y+.42*r),p(j+.85,b-.26*r),p(j+.15,b-.26*r),0x564034)
            beam(p(j,y),p(j,b),r*.134,sienna)
            for f in (.37,.62):beam(p(j+f,y),p(j+f,b),.064*r,wood)
            for f in (0,.5):
                def e(o,t):
                    return edge(j+o,3.38-2.04*t,b+r*(1.43*t*t+.32*abs(2*o-1)**2*(1-t)))
                for j2 in range(3):
                    g=j2/3
                    q(e(f,g),e(f+.5,g),e(f+.5,g+1/3),e(f,g+1/3),tile)
                    if f==0:beam(e(0,g),e(0,g+1/3),r*.079,0x929091)
                beam(e(f,0),e(f+.5,0),r*.136,wood)
                beam(edge(j+f,2.36,y+.44*r),edge(j+f+.5,2.36,y+.44*r),r*.06,sienna)
            beam(edge(j,2.36,y),edge(j,2.36,y+.5*r),r*.08,sienna)
            q(edge(j,2.46,y),edge(j+1,2.46,y),edge(j+1,2.46,y+.186*r),edge(j,2.46,y+.186*r),wood)
        y+=3.38*r
    beam((x,y-.45,z),(x,y+2.8,z),1.47*r,wood,.028,8)
    for i in range(6):bulb(x,y+1.26+i*.206,z,.28-i*.028,.098,gold,7)
def tree(x,z,s,willow=False):
    c=pick([0x546949,0x526a60,0x798047,0xa89551,0x496452,0x6a7b47,0xb4884d])
    beam((x,0,z),(x+.22,4.27*s,z),.245*s,wood,.108*s,6)
    for j in range(7):
        u=j*2.39;b=s*un(.64,2.17);v=x+cos(u)*b;w0=z+sin(u)*b;h=s*un(3.13,5.54)
        beam((x+.11,h*.555,z),(v,h,w0),.113*s,wood,.055*s)
        bulb(v,h,w0,un(.93,1.8)*s,s*un(.84,1.38),tint(c,un(.79,1.23)),6,4)
        if willow:
            for _ in range(4):
                a=un(0,pi*2);f,g=cos(a)*1.125*s,sin(a)*1.125*s
                p=(v+f,h,w0+g);u1=(v+f*1.23,h-un(.83,1.42)*s,w0+g*1.23)
                beam(p,u1,.093*s,0x718143,.071*s)
                beam(u1,(u1[0]+.18,u1[1]-un(.2,1.81)*s,u1[2]),.073*s,0x697841,.02*s)
def bridge():
    stone=0xbcb198
    dark=0x837865
    def line(s):return 4.84*(1-(s/18.6)**2)
    def arch(i,a,d=.0):
        r=5.75 if i==0 else 4.06
        return (i*11.2+cos(a)*(r+d),-1.66+(5.34-abs(i)*2.85+d)*sin(a))
    for i in (-1,0,1):
        for j in range(24):
            a=j*pi/24;b=a+pi/24
            x,y=arch(i,a);u,v=arch(i,b)
            q((x,y,-2.8),(x,y,2.8),(u,v,2.8),(u,v,-2.8),dark)
            for k in (-1,1):
                z=2.8*k
                q((x,y,z),(u,v,z),(u,line(u),z),(x,line(x),z),stone)
                r,s=arch(i,a,.39);a1,b1=arch(i,b,.39)
                z+=.035*k
                q((x,y,z),(u,v,z),(a1,b1,z),(r,s,z),tint(0x998d77,un(.9,1.14)))
    for x,u in [(-18.6,-15.26),(-7.14,-5.75),(5.75,7.14),(15.26,18.6)]:
        for z in (-2.8,2.8):
            q((x,-1.7,z),(u,-1.7,z),(u,line(u),z),(x,line(x),z),stone)
    for j in range(48):
        x=-18.60+j*.775;u=x+.775;h=line(x);g=line(u)
        q((x,h,-2.8),(x,h,2.8),(u,g,2.8),(u,g,-2.8),0xd6cbb5)
        for z in (2.7,-2.7):
            if j%2==0:
                box(x,h,z,.226,1.011,.23,stone);bulb(x,h+1.02,z,.18,.165,0xd5cbaf,5)
            for dy in (.1,.74):
                beam((x,h+dy,z),(u,g+dy,z),.129,0xb7a789)
        if j%3==1:person(x,h,un(-1.78,1.89),un(.85,1.09))
def boat(x,z,a,l,sail=False,style=0):
    start=len(allFaces)
    space(x,z,a)
    b=l*.107;r=l*.5
    hue=pick([0x733d28,0x583525,0x805032,0x845135])
    def at(t,k):
        return (t*r,water+.684+.437*t**4,k*b*(1-.88*t**4))
    for i in range(12):
        t=i/6-1;u=t+1/6
        q(at(t,-1),at(t,1),at(u,1),at(u,-1),0xb08455)
        for k in (-1,1):
            A=at(t,k);B=at(u,k)
            q(A,B,(u*r*.91,water-.31,B[2]*.69),(t*r*.91,water-.31,A[2]*.69),hue)
            beam(A,B,.086,0x462b20)
    ht=water+.67
    for j in range(8 if style in [0,3] else 0):
        def p(i,dx):return (dx,ht+b*sin(i*pi/8),b*.91*cos(i*pi/8))
        q(p(j,-.62*r),p(j,.22*r),p(j+1,.22*r),p(j+1,-.62*r),pick([0xba925c,0xb8935d,0xa47d50]) if style==0 else pick([0x826549,0x75573d,0x8a6747]))
        for s in (-.62,-.39,-.15,.05,.22):beam(p(j,s*r),p(j+1,s*r),.035,wood)
    if style==1:
        for j in [-1,0,1]:
            box((j*.26-.185)*r,ht,0,r*.241,.56,b*1.33,0x85532e)
            box((j*.26-.185)*r,ht+.54,0,r*.249,.074,b*1.36,0xb68448)
            for k in (-1,1):
                box((j*.26-.185+.072*k)*r,ht,0,.047,.624,b*1.38,0x543620)
    if style==2:
        for j in (-1,0,1):beam(((.21*j-.177)*r,ht+.11,-b*.78),((.21*j-.177)*r,ht+.11,b*.78),.13,wood)
        person(-.315*r,ht+.04,0,.88)
    if l>5:
        person(.56*r,ht+.07,0,.98)
        beam((r*.38,ht+1.56,-.44),(r*.93,water-.24,-b*1.82),.058,wood)
        beam((r*.86,water+.072,-b*1.551),(r*.93,water-.24,-b*1.82),.105,0x392b25)
        if R.random()<.6:person(-.69*r,ht+.115,0,.877)
    if sail:
        h=l*.725
        beam((.277*r,ht,0),(.277*r,h,0),.096,wood,.048)
        def sailpt(j,t):
            g=j/7
            return (.277*r+t*.245*l+.478*sin(g*pi),1.43+(h-1.98)*g,t*b*.732+.861*sin(g*pi))
        for j in range(7):
            q(sailpt(j,-.5),sailpt(j,.5),sailpt(j+1,.5),sailpt(j+1,-.5),pick([0xf7e0af,0xedd2a1,0xf0d6a7]))
            for side in [-.04,.04]:
                def batten(t):
                    a,b0,c=sailpt(j,t);return a,b0,c+side
                beam(batten(-.54),batten(.54),.043,0x8f684b)
        tri((.277*r,h,0),(.277*r,h-.72,0),(.277*r-1.82,h-.26,.29),0xa04031)
        for side in (-1,1):beam((.277*r,h-.53,0),(side*r*.76,.04,side*b*.4),.022,wood)
    vessels.append((start,len(allFaces),x,z,a))
    space()
def kiosk(x,z,c):
    space(x,z)
    for u in [-1.42,1.42]:
        for v in [-.74,.74]:beam((u,0,v),(u,2.67,v),.078,wood)
    box(0,.07,0,2.64,.74,1.32,wood)
    box(0,.81,0,2.78,.08,1.44,clay)
    for j in range(7):
        u=-1.7+j*.488;v=u+.488
        for k in [-1,1]:
            q((u,2.98,0),(v,2.98,0),(v,2.47,k*1.07),(u,2.47,k*1.07),tint(c,1.-.014*(j%2)))
            q((u,2.47,k*1.07),(v,2.47,k*1.07),(v,2.24,k*1.07),(u,2.24,k*1.07),tint(c,1.-.014*(j%2)))
    for j in range(-3,4):bulb(j*.33,1,0,.24,.224,pick([0xde7b23,0x97a243,0xb78642]),5)
    space()
