"""Blue-green ridge, mountain pageant, timber wharf, dragon dance and outlying farms."""
from watercity import *
from ground import banks
from signs import sign, ink

leaf=0x3d624b
stone=0xb9ad92
bark=0x473328
red=0xaa3325
blue=0x325b77
costume=[red,0xb66737,0xd5a557,0x38837f,0x437693,0x69654b,0x903630,0x53706b,0xbf8f67]

def clamp(a): return min(1.,max(0.,a))
def smooth(a):
    b=clamp(a)
    return b*b*(3.-2.*b)
def mix(a,b,f):return sum(int((a>>c&255)*(1-f)+(b>>c&255)*f)<<c for c in (16,8,0))

def blossom(x,z,s):
    """Twisted trunk and sprays of late-winter peach blossom."""
    def at(a,b,c):return x+a*s,b*s,z+c*s
    root=at(.29,1.65,-.13)
    beam(at(0,0,0),root,.21*s,bark,.14*s,6)
    for i in range(9):
        a=i*2.4
        r=un(1,2.1);h=un(2.55,3.78)
        u=r*cos(a);v=r*sin(a)
        p=at(u*.65,h*.62,v*.65)
        beam(root,p,.082*s,bark,.057*s)
        beam(p,at(u,h,v),.062*s,bark,.025*s)
        col=pick([0xf9d4c7,0xeeaaa2,0xd77f7e,0xeaa8ae,0xe89788,0xf7bfc9])
        for j in range(4):
            b=a+j*1.57
            pt=at(u+.5*cos(b),h+un(-.24,.24),v+.52*sin(b))
            bulb(*pt,un(.35,.59)*s,un(.26,.54)*s,tint(col,un(.91,1.07)),5,4)
            for k in range(2):
                xx,yy,zz=pt
                bulb(xx+un(-.42,.42)*s,yy+.29*s,zz+un(-.42,.42)*s,.135*s,.08*s,0xffe3d9,3,4)

def pine(x,z,s,y=0):
    trunk=(x,y,z)
    for j in range(4):
        a=j*1.57
        h=1.7+1.29*j
        p=x+cos(a)*s*.47,y+h*s,z+sin(a)*.42*s
        beam(trunk,p,(.25-.041*j)*s,0x4d4034,(.21-.041*j)*s,6)
        trunk=p
        if j==0:continue
        for k in range(4):
            b=k*1.76+j*2.43
            r=un(1.8,3.46)-j*.35
            u=x+r*cos(b)*s;v=z+r*sin(b)*s
            hh=y+(h+un(.49,1.23))*s
            mid=(u-.63*cos(b)*s,hh-.25*s,v-.6*sin(b)*s)
            beam(p,mid,.115*s,bark,.037*s)
            beam(mid,(u,hh,v),.063*s,bark,.028*s)
            for f in range(4):
                bulb(u+un(-.75,.75)*s,hh+un(-.14,.22)*s,v+un(-.65,.65)*s,
                     un(.58,1.18)*s,un(.28,.62)*s,tint(pick([0x324d42,0x5a704a,0x3c5d53]),un(.84,1.16)),6,4)

def willow(x,z,s):
    def at(a,b,c):return x+a*s,b*s,z+c*s
    a=at(-.32,1.72,.29)
    b=at(.1,3.79,.06)
    beam(at(0,0,0),a,.34*s,bark,.226*s,6)
    beam(a,b,.243*s,bark,.144*s,6)
    hue=pick([0x6a844d,0x62784a,0x49654c,0x536947])
    for j in range(10):
        f=j*2.4
        r=un(1.26,2.7)
        h=un(3.04,5.29)
        u=r*cos(f);v=r*sin(f)
        m=at(u*.64,h-.32,v*.64)
        beam(a if h<4 else b,m,.128*s,bark,.065*s)
        beam(m,at(u,h,v),.07*s,bark,.021*s)
        bulb(*at(u,h,v),un(.94,1.48)*s,un(.74,1.34)*s,tint(hue,un(.83,1.1)),7,4)
        for k in range(8):
            g=k*.785
            hh=un(.9,2.9)
            xx=u+cos(g);zz=v+sin(g)
            t=at(xx,h,zz)
            d=at(xx+.4*cos(g),h-.4*hh,zz+.4*sin(g))
            e=at(xx+.22*cos(g)+.23,h-hh,zz+.26*sin(g))
            beam(t,d,s*.138,tint(hue,1.14),s*.101,3)
            beam(d,e,s*.11,tint(hue,1.27),s*.018,3)

def track(z):
    return 279+7*cos(.169*(z+31))

def mountain(x,z):
    # Lower terraces remain flat below the village. The path winds down
    # from the saddle, literally part of the same ground tessellation.
    start=smooth((x-137)/31)*smooth((317-x)/21)
    edge=-48+18*smooth((x-259)/10)*smooth((293-x)/5)
    crest=-65+1.3*sin(.164*x)+.68*sin(.47*x)+.32*sin(.66*x)
    if z>=edge:return -.07,0,0
    profile=smooth((z+80)/(crest+80)) if z<crest else smooth((edge-z)/(edge-crest))
    profile=profile**.78
    height=10.2+4*cos((x-189)*.086)+1.24*sin(.25*x)+.9*sin(.65*x)+2.7*math.exp(-((x-194.)/8)**2)
    wrinkle=(.69*cos(.78*x-.36*z)+.32*sin(x*1.65+.64*z)+.7*sin(x*.53+.58*z))
    y=(height*profile+wrinkle*profile**.5)*start
    u=abs(x-track(z))
    if u<6 and z>=-73:
        t=clamp((-z-30)/38)
        path=smooth((z+73)/8)*(1.-smooth((u-2.3)/3.7))
        y=y*(1-path)+9.3*t*path
    return y-.068,profile,wrinkle

def banner(x,y,z):
    beam((x,y,z),(x,y+5.76,z),.063,red,.036)
    bulb(x,y+5.72,z,.104,.21,gold)
    def v(a,b):
        return (x+4.3*a,y+5.39-1.4*a-2.95*b*(1-a),z+.31*sin(7*a))
    for j in range(12):
        f=j/12;g=(j+1)/12
        if j<11:q(v(f,0),v(g,0),v(g,1),v(f,1),tint(0xca2a25,1.+.081*sin(7*f)))
        else:tri(v(f,0),v(g,0),v(f,1),red)
        for k in (0,1):
            beam(v(f,k),v(g,k),.066,blue)
            if not j%2:
                a,b,c=v(f,k)
                tri((a,b,c),v(g,k),(a+.18,b+.24*(1-2*k),c+.065),gold)
    for j,ch in enumerate('水滸'):
        for l,r,t in ink(ch):
            def letter(u,v):
                a=.188+u*.212
                return (x+4.3*a,y+4.61-.91*j+v*.849,z+.332*sin(7*a)+.016)
            q(letter(l,t),letter(r,t),letter(r,t-.054),letter(l,t-.054),0x282327)

def ridge():
    rows=[]
    for i in range(188):
        x=137+i;row=[]
        for j in range(51):
            z=j-80
            u=min(z,banks(x)[0]-1.)
            h,m,n=mountain(x,u)
            row.append((x,h,u,m,n))
            if i and j and row[-1][2]>row[-2][2] and rows[-1][j][2]>rows[-1][j-1][2]:
                a,b,c,d=rows[-1][j-1],rows[-1][j],row[-1],row[-2]
                if max(a[1],b[1],c[1],d[1])<0:continue
                hue=mix(0xbb995f,0x7f905b,smooth(m*1.43))
                hue=mix(hue,0x549383,smooth((m-.32)*2.3))
                hue=mix(hue,0x327c97,smooth((-n-.23)*1.3)*m)
                hue=mix(hue,0x92ba8c,smooth((m-.85)*6.5)*clamp(n+.76))
                if abs(x-.5-track(z-.5))<2.1 and z>-67:hue=0xc4a06b
                hue=tint(hue,un(.951,1.045))
                tri(a[:3],b[:3],c[:3],hue)
                tri(a[:3],c[:3],d[:3],tint(hue,un(.97,1.035)))
                if h>2 and m>.53 and abs(x-track(z))>4 and R.random()<.046:
                    for k in range(3):
                        bulb(x+un(-.25,.25),h+.08,u+un(-.14,.14),un(.26,.54),un(.2,.54),
                             pick([0x294642,0x3d5342,0x2c4244,0x57734d]),4,4)
        rows.append(row)
    lane([(286,-30.55),(285,-29.05)],3.56)
    for j in range(31):
        z=-64+j*1.09
        x=track(z)+(-.73 if j%2 else .73)
        y=max(0,mountain(x,z)[0])
        person(x,y,z,un(.95,1.09),pick(costume))
        u=x+.37
        if j in (4,8,12,24,27,30):
            beam((u,y+.76,z),(u,y+3.93,z),.048,red)
            sign(u,y+2.01,z+.099,'水滸' if j<18 else '安天會',1.91,.56)
        elif j==22:banner(u,y+.08,z)
        else:
            p=(u+un(-.91,.91),y+un(2.63,3.35),z+.28)
            beam((u,y+.25,z),p,.043,red)
            a,b,c=p
            bulb(a,b,c,.074,.14,red,4)
            beam(p,(a,b+.5,c+.1),.125,pick([ivory,gold,0xbacfc9]),.011)
    for i in range(11):
        x=212+un(0,30)
        z=un(-76.5,-72.3)
        pine(x,z,un(.57,.93),max(0,mountain(x,z)[0]-.18))
    for x,z,s in [(151,-40,1.24),(154,-42,1.7),(159,-41,2.03),(162,-45,1.21),
                  (200,-43,1.03),(204,-45,1.31),(262,-40,1.2),(265,-35,1.05)]:
        pine(x,z,s,max(0,mountain(x,z)[0]-.24))
    for x,z,width in [(170,-41,9),(182,-42,12),(194,-41,9),(219,-43,12),(232,-43,10),(244,-43,11),(255,-43,9),
                      (246,-34,9),(256,-34,8),(297,-42,8),(306,-43,7),(302,-34,9)]:
        house(x,z,width,5.6,1 if x!=256 else 2,x>=245)
    for x in (143,146,192,210,213,224,226,231,237,260,294,311):
        tree(x,-34.8 if x<300 else -43,un(.71,1.15))

def arch():
    """Stone causeway linking the willows to the timber quarter."""
    # Island edged with slightly battered masonry.
    for j in range(54):
        def pt(i,y,f):
            a=i*pi/27
            return 397.6+12.1*f*cos(a),y,-34.1+4.52*f*sin(a)
        a,b=pt(j,0,1),pt(j+1,0,1)
        tri(a,b,(397.6,0,-34.1),0x968450)
        q(a,b,pt(j+1,-1.56,1.03),pt(j,-1.56,1.03),tint(0x807464,un(.9,1.1)))
        beam(a,b,.114,0xc2b79d)
        if j%2==1:bulb(*pt(j,-1.13,1.035),.62,.64,0x8a8270,5)
    for x,z,s in [(389,-34,1.08),(393,-36,1.42),(398,-35,1.19),(401,-33,1.03),(395,-31.9,.8)]:
        willow(x,z,s)
    # Bridge inclined towards the southwest bend.
    space(406.9,-43,.061)
    def deck(t):return 2.56*(1-t*t)
    def outer(t,k=1):return (1.58*k,deck(t),t*8.32)
    def inner(t,k=1,d=0):
        return (1.58*k,-1.51+(3.37+d)*cos(t*pi/2),(4.82+d)*sin(t*pi/2))
    for j in range(32):
        t=j/16-1;u=t+1/16
        q(outer(t),outer(t,-1),outer(u,-1),outer(u),tint(0xd7bc9d,un(.92,1.05)))
        q(inner(t),inner(t,-1),inner(u,-1),inner(u),0x887762)
        for k in (-1,1):
            q(outer(t,k),outer(u,k),inner(u,k),inner(t,k),stone)
            def rim(s,d):return (1.619*k,)+inner(s,k,d)[1:]
            q(rim(t,0),rim(u,0),rim(u,.27),rim(t,.27),tint(0xcdb88f,un(.8,1.15)))
            for h in (.09,.69):
                beam((k*1.48,deck(t)+h,t*8.32),(k*1.48,deck(u)+h,u*8.32),.108,0xdbc7a8)
            if j%3==0:
                box(k*1.48,deck(t),t*8.32,.19,.88,.19,stone)
                bulb(k*1.48,deck(t)+.9,t*8.32,.157,.154,ivory)
        if j in [3,5,12,20,23,27]:person(un(-.81,.8),deck(t),t*8.32,un(.91,1.06),pick(costume))
    for i in (-1,1):
        for k in (-1,1):
            q(outer(i,k),inner(i,k),(k*1.58,-1.51,i*8.32),(k*1.58,-.21,i*8.32),stone)
    space()
    # Sawyers, logs and sloping gangway.
    for i in range(19):
        x=373+i*.39
        z=banks(x)[0]-1
        beam((x,.21,z),(x+.46,.23,z-6),.209,pick([0xb17540,0x8b4e28,0xaa6739]),.175,6)
    for z in (-57.9,-60.1):beam((373,.4,z),(380.6,.4,z+1.5),.087,bark)
    for x in [372.5,379,381.6]:person(x,.46 if x==379 else 0,banks(x)[0]-1.79)
    for x,z,s in [(317,-56,1.04),(324,-56,1.12),(329,-60,1.49),(335,-64,1.16),(342,-65,1.25),
                  (347,-66,1.46),(352,-64,1.66),(357,-64,1.15),(363,-63,1.13),(369,-60,1),(380,-57,.84)]:
        willow(x,z,s)
    for x,z,s in [(387,-71,.95),(392,-72,1.22),(399,-66,1.13),(405,-67,1.23),(409,-62,.98)]:
        blossom(x,z,s)
    tower(395,-70,0,2,.84)
    tower(400,-59,0,1,.97)
    house(381,-70,9,5,1)
    house(386,-62,8.75,5,1,True)
    sign(382.89,.52,-59,'木行',2.2,.83)
    sign(390.29,.15,-59,'船行',2.38,.84)
    for j in range(6):
        x=390.2+j*2.66
        box(x,.015,-55.53,2.65,.08,3.48,tint(0xbba784,un(.92,1.08)))
        person(x,.12,-55.55+un(-.74,.5))

def shop(x,z,d,wid,hue,high=False,stage=False):
    """Stage opens towards the water. Screens, hanging lamps and slatted balcony."""
    space(x,z)
    a=wid*.5
    e=d*.5
    fl=.39 if stage else .13
    levels=2 if high else 1
    box(0,0,-.65,wid,fl,d-1.3,0x94846f)
    box(0,fl,-.75,wid,2.88*levels,d-1.5,0xead0a7)
    if stage:
        for i in range(19):
            u=-a+.08+i*(wid-.16)/18
            beam((u,-1.59,e+.87),(u,fl,e+.87),.114,wood)
            for k in (-1,1):beam((u,0,e-.54),(u+.28*k,fl,e+.84),.083,wood)
    for i in range(levels):
        y=i*2.88+fl
        length=e+(1.18 if stage and i==0 else .43)
        box(0,y-.11,e-1.5,wid+.13,.14,(length-e+1.5)*2,wood)
        for j in range(5):
            u=wid*(j/4-.5)
            box(u,y,e+.16,.177,2.89,.17,red if stage else wood)
            box(u,y+2.48,e+.17,.45,.22,.33,gold)
            beam((u,y+2.19,e+.16),(u,y+2.79,e+.79),.081,wood)
            if j==4:break
            span=wid/4
            c=u+span*.5
            box(c,y+.17,e-1.44,span-.086,2.27,.158,0x43362b)
            if not stage or j in (0,3):
                for v in range(8):
                    box(u+span*(v+.5)/8,y+.125,e-1.32,.061,2.36,.07,hue)
                for v in (.15,.79,1.26,1.8,2.43):box(c,y+v,e-1.29,span,.073,.081,hue)
            if (not i and not stage) or j in (0,3):
                beam((c,y+2.57,e+.24),(c,y+2.12,e+.24),.034,wood)
                bulb(c,y+2.16,e+.24,.248,.31,0xcb3921,8)
                beam((c,y+1.75,e+.24),(c,y+1.91,e+.24),.057,gold)
            if i or stage:
                if j!=2 or i:
                    for h in (.07,.62):box(c,y+h,length,span,.11,.112,hue)
                    for v in range(7):
                        box(u+span*v/7,y+.09,length,.065,.58,.065,hue)
                if j in (1,2):person(c,y+.045,e-.47,un(.88,1.05),pick(costume))
        box(0,y+2.66,e+.19,wid+.43,.23,.28,hue)
        box(0,y+2.62,e+.345,wid+.45,.08,.076,gold)
        if high and not i:roof(0,y+2.63,e-.47,wid+.82,3.22,.39,False)
    height=fl+2.88*levels
    roof(0,height,0,wid+1.26,d+1.71,1.33,True)
    for k in (-1,1):
        tri((k*a,height,-e),(k*a,height,e),(k*a,height+1.37,0),0xe8d1aa)
        for z0 in (-e+.13,-e*.41,0,e-1.61):
            box(k*a,fl,z0,.178,levels*2.88,.148,wood)
        for j in range(levels):
            box(k*a,fl+.27+j*2.88,-.75,.177,.155,d-1.45,wood)
    space()

def dragon():
    # The northern bank shows a long blue dragon carried aloft on poles.
    space(431,-35.25,.061)
    def centre(u):return u,3.06+.464*sin(2.12*u),.166*cos(1.37*u)
    for i in range(109):
        u=(i-54)*.13
        x,y,z=centre(u)
        r=.235*min(1,(i+3)/18)
        bulb(x,y,z,r,r,tint(0x258b9e,un(.85,1.17)),6)
        if i%2==0:
            tri((x-.12,y+r*.67,z),(x+.12,y+r*.67,z),(x+.22,y+r*1.91,z),gold)
        if i:
            a,b,c=centre(u-.13)
            beam((a,b-r*.63,c+.04),(x,y-r*.63,z+.04),r*.54,0xf2c76a)
            if i%3==1:bulb(x,y,z+r*.85,r*.44,r*.34,0x246779,5)
        if i%12==6:
            person(x-.25,0,z,.967,pick([red,0x286c86,0xd98a32]))
            beam((x,.71,z),(x,y,z),.041,0x996333)
    x,y,z=centre(7)
    bulb(x+.24,y,z,.49,.417,0x247988,9)
    for j in (-1,1):
        v=z+.28*j
        beam((x+.18,y+.2,v),(x-.42,y+.83,v),.087,gold,.023)
        beam((x+.12,y+.6,v),(x-.75,y+.64,v+.144*j),.054,gold,.019)
        bulb(x+.5,y+.135,z+j*.371,.123,.15,ivory,7)
        bulb(x+.56,y+.135,z+j*.438,.075,.079,bark,6)
        beam((x+.82,y,v),(x+1.14,y-.3,v+.38*j),.033,gold)
        for k in range(6):
            beam((x+.07*k,y-.24,v),(x-.31+.09*k,y-.93+.041*k,v+.11*j),.056,0x338391,.013)
    for i in (0,1):
        beam((x+.34,y-.28*i,z),(x+.93,y-.11-.23*i,z),.194,0x30767d,.118,6)
    bulb(x+.77,y-.21,z,.14,.125,red,6)
    person(8.76,0,.16,1.04,0xd09231)
    beam((8.43,.83,.07),(8.73,3.28,0),.047,wood)
    bulb(8.73,3.38,0,.32,.32,0x569d87,8)
    for i in range(20):
        def pt(k):return 8.73+.386*cos(k*pi/10),3.38+.386*sin(k*pi/10),.05
        beam(pt(i),pt(i+1),.042,gold)
    space()

def north_market():
    for x,z,s in [(420,-60,1.1),(424,-57,.89),(444,-56,1.31),(448,-55,.94),(453,-57,1.2)]:
        blossom(x,z,s)
    for x,z,a in [(412,-52,8),(420,-48,6),(431,-57,10),(438,-48,11),(450,-48,10),(459,-49,6)]:
        house(x,z,a,5.37,1 if x!=431 else 2,True)
    for x,z,d,a,c in [(415.35,-43.82,6.65,7.56,red),(424,-41.15,6.48,8,wood),
                      (433.5,-40.72,6.28,9.18,0x6a5637),(444.71,-40.32,6.12,10.95,blue)]:
        shop(x,z,d,a,c)
    for x,z,t in [(418.98,-39.32,'茶行'),(428,-37.26,'刻字書鋪'),(437.77,-37.02,'刻字鐫碑'),
                  (449.41,-36.78,'銅錫老店'),(448,-45.7,'京式小刀')]:
        sign(x,0,z,t,4.22,.81)
    for i in range(46):
        x=410+i;z=banks(x)[0]-.61
        b=banks(x+1)[0]-.61
        if i<5:continue
        for h in (.17,.81):
            beam((x,h,z),(x+1,h,b),.107,0xd5c8ab)
        if i%3==0:
            box(x,0,z,.228,1.01,.228,stone)
            bulb(x,1.07,z,.174,.163,ivory,5)
        for row in range(3):
            if R.random()>.68:continue
            u=x+un(-.12,.12)
            v=z-.71-row*1.26+un(-.23,.23)
            if v< -36.34 or (422<x<441 and abs(v-(-35.25+.061*(x-431)))<.83):continue
            person(u,0,v,un(.85,1.12),pick(costume))
    dragon()
    # Cymbals, drum, and banners at the front of the procession.
    for i in range(5):
        x=442+i*1.6;z=-34.63+un(-.31,.25)
        person(x,0,z,.99,pick(costume))
        if i%2:
            beam((x+.12,.96,z+.34),(x+.12,1.04,z+.94),.374,red,.37,9)
            bulb(x+.12,1.04,z+.94,.371,.349,0xe5bd73,8,0,.13)
        else:
            for k in (-1,1):bulb(x+k*.22,1.14,z+.41,.18,.18,gold,7,0,.21)

def lane(points,width):
    for i in range(len(points)-1):
        x,z=points[i];u,v=points[i+1]
        a=atan2(v-z,u-x)
        h=.054+i*.0021
        def p(k,s):return (x+(u-x)*k-width*s*sin(a)*.5,h,z+(v-z)*k+width*s*cos(a)*.5)
        q(p(-.02,1),p(-.02,-1),p(1.02,-1),p(1.02,1),0xd1b687)
        for k in [1,-1]:beam(p(0,k),p(1,k),.058,0xaa8f60, n=3)

def basket(x,y,z):
    beam((x,y,z),(x,y+.53,z),.29,0xa7733a,.378,8)
    bulb(x,y+.53,z,.34,.086,0xe1c275,8)
    for h in [.034,.17,.416,.508]:
        beam((x,y+h,z),(x,y+h+.025,z),.302+.18*h,0x694831,n=8)
    for i in range(10):
        a=i*pi/5
        beam((x+.31*cos(a),y,z+.31*sin(a)),(x+.4*cos(a),y+.53,z+.4*sin(a)),.014,0x744724,n=3)

def carrier(x,z):
    person(x,0,z,1,pick([0x4c7786,0x326677,0xb19554]))
    for k in (-1,1):
        beam((x,1.24,z+.19),(x+1.28*k,1.07,z+.19),.043,bark)
        basket(x+1.28*k,.22,z+.19)
        for t in (-1,1):
            beam((x+1.28*k,1.07,z+.19),(x+1.28*k,.66,z+.19+.35*t),.014,wood,n=3)

def paddies():
    # Irrigated plots behind the foot of the bridge.
    for i in range(6):
        for j in range(3):
            def pt(u,v,h=.03):
                return (479.4+8.1*u+1.65*sin(v*2.4+u*.49),h,-48.4-v*5.02+1.24*sin(1.3*u+v))
            a,b,c,d=pt(i,j),pt(i+1,j),pt(i+1,j+1),pt(i,j+1)
            col=pick([0x919745,0x8c9951,0xa7a759,0x989862,0xb0ac6a,0xa99f5b,0x748f69])
            q(a,b,c,d,col)
            for u,v in ((a,b),(b,c),(c,d),(d,a)):
                beam(u,v,.175,0x87803e, n=5)
                beam((u[0],.177,u[2]),(v[0],.177,v[2]),.092,0xc2ab69)
            for k in range(18):
                for s in range(10):
                    p=(k+.5)/18;r=(s+.5)/10
                    x,y,z=[(1-r)*(a[m]*(1-p)+b[m]*p)+r*(d[m]*(1-p)+c[m]*p) for m in range(3)]
                    for l in range(4):
                        u=un(-.157,.157);v=un(-.173,.173)
                        tri((x-.045,.04,z),(x+.04,.04,z+.01),(x+u,un(.22,.47),z+v),tint(col,un(.75,1.29)),4)
    carrier(481.5,-41.4)
    carrier(501.5,-45.46)
    person(486,.12,-49.24,1.06,0x6d7666)
    basket(484.79,.04,-47.11);basket(487,.04,-46.9)
    beam((485.6,1.1,-49),(487,.15,-47.41),.047,wood)
    bulb(487.05,.12,-47.386,.23,.103,0x84816b)
    for i in range(4):
        x=495+i*2
        for j in range(11):
            beam((x+un(-.42,.42),.06,-46.3+un(-.34,.34)),(x+un(-.32,.32),1.42,-46.26),.045,0xae873e,n=3)
        beam((x,.68,-46.29),(x,.76,-46.29),.298,wood,n=7)
    for x,z,s in [(456,-39,.96),(461,-42,1.31),(465,-44,1.79),(470,-47,2.26),
                  (473.2,-44,1.43),(476,-49,1.75),(481,-54,1.17)]:
        pine(x,z,s)
    for i in range(8):
        person(473+i*.72,0,-40.27+un(-.96,.56),un(.89,1.11),pick(costume))
    for x,z,d in [(489,-68,8.3),(498,-71,8),(507,-68,8.5)]:
        house(x,z,d,5.74,1)
    lane([(455,-33.8),(471,-38),(483,-41),(503,-44.72),(507,-39.1)],2.36)
    lane([(471,-34.98),(471,-38.36)],3.37)
    lane([(507,-39.1),(514,-37.4),(521,-36.4),(537,-37.61),(553,-37.1),(569,-33),(584,-32),(585,-27.3)],2.19)
    for i in range(22):
        tree(un(460,480),un(-72,-56),un(.64,1.56))
    for x,z,s in [(514,-39.28,.73),(517,-35.94,.94),(520,-32.37,1.08),
                  (542,-42,1.23),(545,-40,.91),(564,-40,1.21)]:
        blossom(x,z,s)

def teahouses():
    shop(525.3,-31.39,6.74,9.8,red,True,True)
    shop(535.11,-29.82,6.79,8.33,0x775039,False,True)
    shop(545.16,-29.71,6.93,10.19,blue,True,True)
    for j in range(14):
        x=520.64+j*.73
        beam((x,.09,-27.84),(x,.09,-27.84+.49+.08*j),.28,0x875b39,n=4)
        if j%3==0:beam((x,-1.56,-27.41+.08*j),(x,.16,-27.41+.08*j),.107,wood,n=5)
    for i in range(3):
        u=523.64+i*10.25
        box(u,.05,-26.49+i*.71,3.27,.22,.54,wood)
        for k in (-1,1):
            beam((u+k*1.45,.18,-26.39+.71*i),(u+k*1.45,.96,-26.39+.71*i),.092,red)
    for x,z in [(523,-43),(533,-44),(551,-44),(559,-49),(573,-48),(584,-45)]:
        house(x,z,8.6,6.18,1,x==551)
    for x,z,s in [(553,-28.96,1.18),(557,-28,1.23),(560,-30,1.41),(563,-27,1.21),
                  (567,-30,1.13),(571,-29,.92),(571,-53,1.16),(578,-48,1.28),
                  (581,-56,1.12),(585,-55,.87),(590,-55,.98),(594,-54,.96)]:
        willow(x,z,s)
    for j in range(8):
        x=552.3+j*2.04
        box(x,0,-26.03,.19,.972,.184,wood)
        for h in (.26,.78):box(x+1,.15+h,-26.04,2.11,.088,.076,wood)

def frontier():
    # The right edge fades into low tilled furrows and a blush of peach.
    for j in range(5):
        for i in range(25):
            def pt(v,w):
                return 588.+v*1.98,.016,-32.9-w*8.55-2.75*sin(v*.23+w*.41)
            q(pt(i,j),pt(i+1,j),pt(i+1,j+1),pt(i,j+1),[0xbab16f,0xabaa62,0xbdb26e,0xaba35a,0xb2aa64][j])
            for r in (0,.5):
                a,b=pt(i,j+r),pt(i+1,j+r)
                beam(a,b,.12,tint(0x9c914f,un(.93,1.08)),n=3)
    for x,z,s in [(576,-38,1.15),(581,-36,.96),(585,-39,1.05),(589,-40,.82),(597,-52,1.19),
                  (601,-51,.93),(610,-58,.92),(613,-63,1.02),(618,-65,.93)]:
        blossom(x,z,s)
    for i in range(51):
        x=un(588,629);z=-36.-.65*(x-588)+un(-3.5,3.5);r=un(.76,1.96)
        c=pick([0x606943,0x69734a,0x596945,0xa1a059,0x4d624d])
        for j in range(7):
            a=j*2.394
            bulb(x+cos(a)*r*.69,r*.694,z+sin(a)*r*.71,.884*r,r*.92,tint(c,un(.82,1.21)),6,4)
    for i in range(11):
        x=594+i*1.76
        for k in range(39):
            s=un(-4,4)
            z=-44-(x-594)*.53+s
            u=x+un(-.82,.82)
            for j in range(5):
                v=u+un(-.24,.24)
                tri((u,.064,z),(u+.073,.064,z),(v,un(.39,1.15),z+un(-.23,.23)),pick([0x7f8641,0xa1994f,0x9ca046]),4)

def build():
    space()
    ridge()
    arch()
    north_market()
    paddies()
    teahouses()
    frontier()
    contours()
    space()

def contours():
    """Low earth embankments behind the settlements and woodland edges."""
    for x0,x1,z0,rise in [(322,378,-67,4.5),(404,459,-61,5.7),(516,588,-60,4.84)]:
        def pt(x,z):
            t=(z+80)/(z0+80)
            d=smooth((x-x0)/7)*smooth((x1-x)/8)
            f=.69+.19*cos(x*.265+z*.32)+.084*cos(z*.9+x*.77)
            return (x,rise*d*f*(max(0,sin(t*pi))**.89)-.11,z)
        for x in range(x0,x1):
            for z in range(-80,z0):
                a,b,c,d=pt(x,z),pt(x+1,z),pt(x+1,z+1),pt(x,z+1)
                q(a,d,c,b,tint(mix(0xb0a669,0x798e61,clamp(a[1]/rise)),un(.96,1.04)))
                if R.random()<.068 and a[1]>1.12:
                    for j in range(3):
                        bulb(x+un(-.67,.78),a[1]+.46,z+un(-.6,.6),un(.83,1.28),un(.78,1.36),
                             pick([0x5b6d45,0x556849,0x586c50,0x809452]),5,4)
    # Screen depth across the blank retaining strips, with the original
    # painting's dark dotted foot vegetation.
    for x0,x1,z0,z1 in [(140,148,-45,-34),(180,200,-48,-46),(218,246,-49,-46),
                        (295,304,-47,-46),(409,418,-59,-56),(488,515,-77,-75),
                        (452,457,-43,-40),(396,401,-76,-73),(565,578,-45,-41)]:
        for j in range(int((x1-x0)*1.35)):
            x=un(x0,x1);z=un(z0,z1);r=un(.32,.8)
            hue=pick([0x526742,0x5d773f,0x68784c,0x77804d])
            for i in range(5):
                bulb(x+un(-r,r),un(.31,.86),z+un(-r,r),r*un(.62,1.26),un(.53,1.21),
                     tint(hue,un(.87,1.21)),5,4)
    for x in (184,208,214,234,281,352,359,371,424,463,488,552,562):
        for j in range(14):
            u=x+un(-2.02,2.02)
            v=un(-76,-72)
            h=max(0,mountain(u,v)[0]) if x<310 else 0
            bulb(u,h+.47,v,un(.47,.95),un(.53,1.3),pick([0x687b52,0x496747,0x708247]),5,4)
    # Tiny cargo stacks, mooring posts and tied bamboo baskets.
    for x,z in [(356,-60.24),(381.4,-56.86),(392,-58),(396,-58),(542,-35.19),(519,-30)]:
        for j in range(7):
            y=.04 if j<5 else .6
            u=x+.69*(j%3)
            basket(u,y,z-.74*(j//3 if j<5 else .31))
