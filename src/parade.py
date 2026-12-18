"""Northern Market street, government precinct and festival bridge.
Coordinates measured on the Palace-side section of the National Museum scroll.
"""
from watercity import *
from ground import road
from signs import sign

red=0xa43126
lacquer=0x662f28
blue=0x21687c
paper=0xf2e2bd
ink=0x292635
stone=0xd5c5a8
jasper=0x488078
mantles=[0xad382e,0x236884,0x368078,0xa88551,0x637579,0x924937,0x69714b]
def rod(a,b,r=.054,c=wood):
    beam(a,b,r,c)

def lamp(x,y,z,pale=False):
    rod((x,y+.55,z),(x,y-.54,z),.029,red)
    bulb(x,y,z,.247,.32,0xf2dba9 if pale else 0xcb3921,8)
    for k in [-1,1]:
        beam((x,y+.25*k,z),(x,y+.31*k,z),.12,gold,n=6)
    for j in range(3):
        u=j*pi/3
        rod((x,y+.27,z),(x+.236*cos(u),y-.06,z+.236*sin(u)),.012,lacquer)
        rod((x,y-.27,z),(x+.236*cos(u),y-.06,z+.236*sin(u)),.012,lacquer)

def valance(x,y,z,width,col):
    for i in range(8):
        a=x+width*(i/8-.5);b=a+width/8
        q((a,y,z),(b,y,z),(b,y-.7,z+1.2),(a,y-.7,z+1.2),tint(col,1+.075*(i%2)))
        q((a,y-.7,z+1.2),(b,y-.7,z+1.2),(b,y-.92,z+1.2),(a,y-.89,z+1.2),col)
        rod((a,y,z),(a,y-.69,z+1.2),.032,wood)
    for k in [-1,1]:
        u=x+k*width/2
        rod((u,y-1.47,z),(u,y-.7,z+1.2))
    rod((x-width/2,y-.7,z+1.2),(x+width/2,y-.7,z+1.2))

def shop(x,z,length,depth=7.8,floors=1,angle=0,names=(),fancy=1,openfront=True):
    if fancy:joinery(x,z,length,depth,floors,angle)
    space(x,z,angle)
    H=3.53;h=H*floors;d=depth/2;u=length/2
    stucco=pick([0xe8d4ad,0xd0ae81,0xefdcb7,0xd5bc95])
    timber=pick([lacquer,0x76432a,0x835231])
    n=max(2,round(length/3.1))
    box(0,.01,0,length+.31,.29,depth+.31,0x83796b)
    box(0,.23,-.87,length,h-.24,depth-1.74,stucco)
    for a in [-1,1]:
        x0=a*u
        box(x0,.25,d-.81,.153,h-.25,1.76,stucco)
        tri((x0,h,-d),(x0,h+1.64,0),(x0,h,d),stucco)
        rod((x0,h,-d),(x0,h+1.64,0),.087,timber)
        rod((x0,h,d),(x0,h+1.64,0),.087,timber)
        box(x0,.24,0,.174,.32,depth,0x928470)
        for i in range(floors):
            for k in [-1,1]:
                box(x0,i*H+1.38,k*1.31,.137,1.22,1.2,0x43362b)
                for m in range(5):
                    box(x0+a*.08,i*H+1.37,k*1.31-.6+.3*m,.059,1.24,.057,timber)
    roof(0,h,0,length+.95,depth+1.48,1.72,True)
    for i in range(floors):
        y=i*H+.3
        box(0,y-.08,0,length+.19,.12,depth+.42,timber)
        box(0,y+2.85,d,length+.38,.33,.24,timber)
        box(0,y+2.88,d+.125,length+.35,.059,.039,gold)
        for j in range(n+1):
            a=length*(j/n-.5)
            box(a,y,d,.19,3.19,.19,red if fancy==2 else timber)
            if fancy:
                box(a,y+2.68,d,.26,.14,.39,blue)
                box(a,y+2.8,d,.4,.09,.62,red)
            if j==n:break
            v=length/n-.238;b=a+length/n/2
            win=d-1.72 if not i else d-.56
            box(b,y+.28,win,v,2.53,.137,0x43362b)
            for k in range(8):
                w=b+v*(k/7-.5)
                box(w,y+.28,win+.079,.045,2.62,.06,timber)
            for k in [1.06,1.87,2.56]:
                box(b,y+k,win+.096,v,.062,.036,red if fancy==2 else timber)
            if i or not openfront:
                box(b,y,d,v,.25,.1,timber)
                box(b,y+.81,d,v,.11,.13,timber)
                for k in range(5):
                    box(b+(k-2)*v/5,y+.21,d,.043,.6,.06,timber)
                if fancy==2:
                    for k in range(4):
                        p=b+(k-1.5)*v/4
                        for side in [-1,1]:
                            rod((p+side*v/8,y+.93,d),(p-side*v/8,y+2.82,d),.028,red)
                if R.random()<.63:person(b,y,d-.29,.94,pick(mantles))
            elif j!=n//2:
                box(b,y,d-.38,v-.12,.71,.7,timber)
                box(b,y+.69,d-.38,v,.064,.81,clay)
                for m in range(5):
                    c=pick([0xdeb15b,0xabc4bd,0xbc7742,0x964131])
                    p=b+(m-2)*v/5
                    bulb(p,y+.91,d-.31,.149,.198,c,5)
                    if m%2:beam((p,y+.99,d-.31),(p,y+1.14,d-.31),.069,c)
                if R.random()<.75:person(b,y,d-1.08,1,pick(mantles))
            if fancy and (j%2==0 or n<3):lamp(b,y+2.38,d+.27,fancy==1 and (j%3==0))
    if floors>1:
        roof(0,H-.057,d-.28,length+.53,2.43,.45,False)
    if fancy:
        box(0,0,d+.57,3.1,.146,.74,0xc6b7a3)
        box(0,.14,d+.36,2.91,.13,.46,stone)
        if fancy==1 and R.random()<.71:valance(-u*.48,H-.55,d+.14,u*.86,blue)
    for j,name in enumerate(names):
        a=(.81 if j==0 else -.81)*u
        rod((a,4.63,d+.34),(a,4.63,d+1.78),.062)
        rod((a,.04,d+1.57),(a,5.29,d+1.57),.059)
        sign(a,.98,d+1.68,name,4.11,.92)
    space()

def parasol(x,z,y,r,c):
    beam((x,.08,z),(x,y+.22,z),.059,wood)
    bulb(x,y+.15,z,.092,.143,gold)
    for i in range(16):
        def p(j,t):
            return x+r*t*cos(j*pi/8),y-.55*t*t-.19*t,z+r*t*sin(j*pi/8)
        q(p(i,.18),p(i+1,.18),p(i+1,1),p(i,1),tint(c,1-.08*(i%2)))
        tri((x,y+.1,z),p(i,.18),p(i+1,.18),c)
        rod(p(i,.18),p(i,1),.024,tint(c,.6))
        rod(p(i,1),p(i+1,1),.03,gold)

def storefront(x,z,r):
    c=pick([blue,jasper,red])
    parasol(x,z,3.61,r,c)
    for a in [-1,1]:
        for k in [-1,1]:
            box(x+(r-.18)*a,.05,z+.54*k,.14,.83,.14,wood)
    box(x,.83,z,2*r,.12,1.32,0x895130)
    for j in range(3):
        b=x+(j-1)*r*.635
        beam((b,.88,z),(b,1.06,z),r*.231,0x8d5e36,r*.293,9)
        for i in range(7):
            bulb(b+sin(i*2.09)*.211,1.14+un(0,.095),z+cos(i*2.09)*.23,.163,.15,[0xc34129,0x87a24e,0xe49d45][j],5)
    person(x-.71,.07,z-1.06)

def arch(x,z,a):
    space(x,z,a)
    for j in [-1,1]:
        for k in [3.37,6.62]:
            h=7.74 if k<4 else 5.61
            box(j*k,.05,0,.75,.4,.88,stone)
            box(j*k,.45,0,.53,.56,.59,0xae9a7e)
            beam((j*k,.76,0),(j*k,h+.14,0),.195,red,n=8)
            for y in (1.11,h-1.89,h-.38,h-.22):
                beam((j*k,y,0),(j*k,y+.089,0),.221,gold,n=8)
            for s in [-1,1]:
                rod((j*k,.79,s*.86),(j*k,2.07,0),.159,0x916449)
                box(j*k,.08,s*.82,.44,.81,.45,stone)
    for k in [-1,0,1]:
        b=k*5;w0=3.49 if k else 6.92;h=5.6 if k else 7.56
        roof(b,h,0,w0+.97,2.4,.95 if k else 1.2,True)
        box(b,h-1.38,0,w0,1.34,.26,jasper)
        for d in [-1,1]:
            box(b,h-1.19,.15*d,w0-.49,.97,.045,paper if k else 0x225967)
            lamp(b+w0*.317*d,h-2.13,0,True)
        for y in [h-1.55,h-.24]:
            box(b,y,0,w0+.48,.21,.4,red)
            box(b,y+.07,0,w0+.55,.038,.49,gold)
        for i in range(-3,4):
            u=b+i*w0/7
            box(u,h-.08,0,.15,.15,1.51,blue)
            box(u,h+.04,0,.33,.12,1.93,lacquer)
        if not k:
            # The plaque reads right-to-left in the scroll.
            for j,ch in enumerate('街市北'):
                sign((j-1)*1.139,h-1.17,.247,ch,.922,.931)
    space()

def railing(a,b):
    x,h,z=a;u,g,v=b
    length=math.hypot(u-x,v-z)
    n=max(1,round(length/2.21))
    for i in range(n):
        t=i/n
        p=x+(u-x)*t;r=z+(v-z)*t;e=h+(g-h)*t
        box(p,e,r,.178,.82,.168,stone)
        bulb(p,e+.837,r,.12,.135,stone,5)
    for dy in (.22,.71):
        rod((x,h+dy,z),(u,g+dy,v),.066,stone)

def canal():
    # Paired bank walls follow the switchback beneath the three arches.
    axis=[(241,-28),(241,-13),(241,1),(244,8),(250,10),(258,11),(265,14),(270,21),(270,28),(270,39),(270,46),(272,52),(278,60),(286,69),(292,80)]
    offsets=[]
    for i,(x,z) in enumerate(axis):
        p=axis[max(0,i-1)];q1=axis[min(len(axis)-1,i+1)]
        a=atan2(q1[1]-p[1],q1[0]-p[0])
        offsets.append((sin(a),-cos(a)) if i+1<len(axis) else (1.16,0))
    def point(i,s,h):
        u,v=offsets[i]
        x,z=axis[i]
        return x+u*s,h,z+v*s
    for i in range(len(axis)-1):
        q(point(i,-4.36,.115),point(i,4.36,.115),point(i+1,4.36,.115),point(i+1,-4.36,.115),0x60887a,2)
        for k in [-1,1]:
            a=k*4.29;b=k*4.73
            q(point(i,a,0),point(i,a,.38),point(i+1,a,.38),point(i+1,a,0),0x857766)
            q(point(i,b,0),point(i,b,.38),point(i+1,b,.38),point(i+1,b,0),0x9a8a78)
            q(point(i,a,.38),point(i,b,.38),point(i+1,b,.38),point(i+1,a,.38),0xbeb193)
            q(point(i,b,.079),point(i,8.15*k,.079),point(i+1,8.15*k,.079),point(i+1,b,.079),0xc6a576)
            if i in [1,9]:continue
            railing(point(i,4.51*k,.38),point(i+1,4.51*k,.38))
    for j in range(1,9):
        x=241+un(-3.6,3.6)
        for i in range(5):
            z=-24+j*2.55+un(-.31,.31);t=un(.09,.57)
            tri((x-t,.121,z),(x+t,.121,z),(x,.121,z+.052),0xb1c1a8)

def bridgeY(x,scale=1):
    return .116+2.68*scale*(1-min(1,(x/(12.1*scale))**2))**1.39

def humpback(x,z,width=5.3,scale=1):
    space(x,z)
    a=width/2
    def top(t):return bridgeY(t,scale)
    for i in range(36):
        u=(i-18)*.67*scale;v=(i-17)*.67*scale
        h=top(u);g=top(v)
        q((u,h,-a),(u,h,a),(v,g,a),(v,g,-a),pick([0xd7c5a5,0xdccaa9,0xe1cdaf]))
        rod((u,h,-a),(u,h,a),.014,0x927e68)
        for k in (-1,1):
            r=k*(a-.087)
            rod((u,h,r),(v,g,r),.105,0x9e8f7b)
            for dy in (.261,.81):
                rod((u,h+dy,r),(v,g+dy,r),.071,stone)
            if i%3==0:
                box(u,h,r,.194,.95,.184,0xc1b293)
                bulb(u,h+.962,r,.129,.163,0xe8d7b8)
    for c,r,h in [(0,4.04,2.03),(-6.53,1.478,1.091),(6.53,1.478,1.091)]:
        def archpt(u,d=0):
            return (c+(r+d)*cos(u))*scale, .073+(h+d)*sin(u)*scale
        for j in range(20):
            t=pi*j/20;s=pi*(j+1)/20
            u,y=archpt(t);v,g=archpt(s)
            q((u,y,-a),(v,g,-a),(v,g,a),(u,y,a),0x726a61)
            for k in [-1,1]:
                b=a*k
                q((u,y,b),(v,g,b),(v,top(v),b),(u,top(u),b),0xbaab8c)
                m,n=archpt(t,.31);o,p=archpt(s,.31)
                b+=k*.021
                q((u,y,b),(v,g,b),(o,p,b),(m,n,b),tint(0xd9c9aa,un(.86,1.06)))
    for p,r in [(-12.06,-8.008),(-5.052,-4.04),(4.04,5.052),(8.008,12.06)]:
        for i in range(6):
            u=(p+(r-p)*i/6)*scale;v=(p+(r-p)*(i+1)/6)*scale
            for k in [-1,1]:
                b=a*k
                q((u,0,b),(v,0,b),(v,top(v),b),(u,top(u),b),0xb7a58e)
    space()

def horse(x,z,a=0,y=.08,col=0xf1e5cc,rider=False,lead=False,silk=jasper):
    # Oriented to local -X. Faceted haunch, withers, arched neck, knee, fetlock and hoof.
    space(x,z,a)
    hair=0x342827 if col!=0xf1e5cc else 0x756055
    def joint(x0,h,z0,w0,d,c,deep=1):
        bulb(x0,y+h,z0,w0,d,c,8,0,deep)
    def limb(o,p,r,s,c):
        beam((o[0],y+o[1],o[2]),(p[0],y+p[1],p[2]),r,c,s,6)
    profile=[(-.91,1.16,.136,.19),(-.72,1.21,.359,.431),(-.41,1.2,.421,.437),(.16,1.161,.394,.373),(.63,1.241,.435,.407),(.88,1.3,.321,.306),(1.,1.36,.14,.134)]
    def ring(i,j):
        u,h,s,r=profile[i]
        return u,y+h+cos(j*pi/5)*r,s*sin(j*pi/5)
    for i in range(6):
        for j in range(10):
            q(ring(i,j),ring(i,j+1),ring(i+1,j+1),ring(i+1,j),col)
    for i in [-1,1]:
        for k in [-1,1]:
            p=(i*.622,1.28,k*.244)
            t=(i*.639+.168*i*k,.68+.063*k,k*.272)
            b=(i*.731+.242*i*k,.171+(i*k<0)*.12,k*.281)
            d=(b[0]-.055,b[1]-.08,b[2])
            limb(p,t,.205,.098,col)
            joint(*t,.102,.127,col)
            limb(t,b,.09,.073,col)
            limb(b,d,.075,.084,col)
            limb(d,(d[0]-.052,d[1]-.096,d[2]),.088,.118,0x392b29)
        limb((.77,1.491,.064*i),(1.151,1.13,.091*i),.084,.131,hair)
        limb((1.151,1.13,.091*i),(1.42,.41,.177*i),.131,.026,hair)
    limb((-.592,1.214,0),(-.956,1.942,0),.391,.192,col)
    limb((-.876,1.969,0),(-1.364,1.494,0),.197,.128,col)
    joint(-.99,1.912,0,.206,.222,col)
    joint(-1.361,1.497,0,.112,.113,tint(col,.73))
    for k in [-1,1]:
        limb((-.97,2.011,k*.105),(-.887,2.232,k*.151),.068,.009,col)
        joint(-1.069,1.925,k*.182,.037,.03,0x2a201b)
        for p,t in [((-.94,2.053,k*.176),(-1.326,1.551,k*.153)),((-1.313,1.551,k*.153),(-1.385,1.629,0))]:
            limb(p,t,.027,.027,red)
        limb((-1.312,1.544,k*.159),(-.433,1.392,k*.431),.014,.014,lacquer)
        limb((-.433,1.392,k*.431),(-.218,1.798,k*.221),.015,.015,lacquer)
        if lead:limb((-1.341,1.49,k*.133),(-2.52,1.04,.13),.016,.016,blue)
        joint(-1.268,1.54,k*.163,.044,.04,gold)
        for j in range(4):
            u=-.711+j*.093
            joint(u,1.319-.053*j,k*.365,.051,.065,gold)
        b=k*.415
        q((-.481,y+1.574,b*.69),(.494,y+1.58,b*.69),(.431,y+.866,b),(-.39,y+.86,b),silk)
        rod((-.39,y+.862,b),(.43,y+.866,b),.031,gold)
        limb((-.434,1.573,.34*k),(-.39,.862,b),.032,.032,red)
        limb((.466,1.573,.34*k),(.43,.862,b),.032,.032,red)
    for j in range(8):
        t=j/8
        limb((-.874+.39*t,2.027-.462*t,0),(-.716+.412*t,1.944-.42*t,.067),.082,.057,hair)
    box(0,y+1.52,0,.96,.126,.79,silk)
    box(0,y+1.642,0,.752,.11,.61,red)
    if rider:
        co=0xb53524 if rider==1 else blue
        limb((.062,1.735,0),(.027,2.35,0),.301,.243,co)
        joint(.025,2.53,0,.153,.212,0xd69e69)
        joint(.038,2.69,0,.195,.136,ink)
        limb((.04,2.698,-.547),(.04,2.698,.547),.031,.031,ink)
        box(-.247,y+2.062,0,.04,.247,.277,gold)
        box(-.268,y+2.085,0,.043,.194,.219,0x4d5263)
        for k in [-1,1]:
            limb((0,2.263,.169*k),(-.372,1.994,.244*k),.147,.194,co)
            limb((-.359,1.998,.249*k),(-.466,2.011,.123*k),.086,.063,0xd9a67a)
            limb((.06,1.812,.248*k),(-.33,1.486,.441*k),.191,.22,co)
            limb((-.33,1.482,.439*k),(-.223,1.08,.483*k),.183,.205,co)
            limb((-.224,1.061,.471*k),(-.397,.992,.467*k),.082,.076,0x241d1c)
    if lead:person(-2.55,y+.005,.032,1.09,0xb18b57)
    space()

def flag(x,z,h,c=red,breeze=1):
    beam((x,.061,z),(x,h+.316,z),.077,red,.041,6)
    bulb(x,h+.349,z,.12,.183,gold)
    def corner(i,b):
        t=i/7
        return x+t*2.037*breeze,h-.13-.32*t-b*1.091+.115*sin(t*6.4),z+.355*sin(t*5.31)+b*.138
    for j in range(7):
        q(corner(j,0),corner(j+1,0),corner(j+1,1),corner(j,1),tint(c,1+.07*sin(j)))
        for b in [0,1]:rod(corner(j,b),corner(j+1,b),.027,gold)
    tri(corner(7,0),corner(7,1),(x+2.866*breeze,h-.826,z-.084),c)

def crowd(x,z,u,v,n,y=.078,variance=.375):
    for i in range(n):
        t=(i+.5)/n
        a=x+t*(u-x)+un(-.165,.165);b=z+t*(v-z)+un(-variance,variance)
        space(a,b,un(-pi,pi))
        person(0,y,0,un(.88,1.148),pick(mantles))
    space()

def trail(points,width=3.22,c=0xc09a67):
    old=None
    for i,(x,z) in enumerate(points):
        p,q0=points[max(0,i-1)];u,v=points[min(i+1,len(points)-1)]
        a=atan2(v-q0,u-p)
        h=.055
        corners=[(x+t*sin(a)*width,h,z-t*cos(a)*width) for t in (-1,1)]
        if old:
            q(*old,*reversed(corners),c)
            for j in (0,1):rod(old[j],corners[j],.062,0xe1bc88)
        old=corners

def lion(x,z,side):
    # Bronze guardians on stepped stone plinths.
    col=0x9b7542
    box(x,.78,z,1.32,.16,1.44,stone)
    box(x,.94,z,1.02,.77,1.15,0xb0a17c)
    box(x,1.71,z,1.29,.149,1.35,stone)
    bulb(x,2.31,z,.489,.589,col,8)
    for k in [-1,1]:
        beam((x+k*.218,2.581,z+.161),(x+k*.289,1.929,z+.372),.167,col,.118,6)
        bulb(x+k*.29,1.938,z+.412,.151,.089,0xc19a54)
    bulb(x,2.993,z+.132,.418,.424,col,9)
    for j in range(12):
        a=pi*j/6
        bulb(x+.39*sin(a),2.961+.401*cos(a),z+.114,.127,.126,0x926637,6)
    for k in [-1,1]:
        bulb(x+.144*k,3.045,z+.496,.079,.061,gold)
        bulb(x+.144*k,3.05,z+.552,.042,.041,ink)
    bulb(x,2.935,z+.53,.147,.087,0xbc9558,7)
    bulb(x+.32*side,1.988,z+.528,.191,.177,gold,8)

def court():
    trail([(137,-5),(160,-4),(176,-2),(185,0),(204,-7),(222,-5),(241,-6)],2.65)
    trail([(175,-3),(182,4),(185,16),(186,26),(186,39)],3.17)
    shop(151.5,-20.25,21,10,2,0,['蜀錦布匹','南北綢緞'],2)
    # Deep entry court. Side walls recessed towards the ritual hall.
    box(176,.06,-18.37,22,.74,20.6,0xab987c)
    for i in range(6):
        box(176,.079+i*.122,-5.91-i*.421,9,.126,.471,stone)
    for k in [-1,1]:
        box(176+10.78*k,.78,-17.04,.516,3.79,17.86,0xdec091)
        roof(176+10.78*k,4.51,-17.04,1.03,18.42,.376,False)
        rod((176+k*4.51,.358,-5.76),(176+k*4.51,1.05,-8.19),.19,stone)
        lion(176+k*5.48,-9.11,k)
        pole=176+k*7.74
        flag(pole,-7.6,14.62,0xb9422c,-k)
        for j in range(6):
            x=176+k*9.863;z=-9.248-j*1.321
            beam((x,.782,z),(x,3.96,z),.046,wood,n=5)
            beam((x,3.96,z),(x,4.4,z),.113,0xb8a477,.009,5)
            bulb(x,3.757,z,.125,.208,red,5)
        rod((176+k*9.863,1.32,-16.49),(176+k*9.863,1.32,-8.61))
    box(176,.799,-25.66,17.54,5.69,4.23,0xd6b586)
    roof(176,6.46,-23.751,19.68,10,2.376,True)
    roof(176,5.779,-19.49,9.37,4.71,1.89,True)
    for i in range(-3,4):
        x=176+i*2.81
        box(x,.789,-19.91,.255,5.94,.306,lacquer)
        box(x,.78,-19.91,.492,.511,.531,stone)
        lamp(x,4.98,-19.415)
        if i==3:break
        box(x+1.405,.84,-23.423,2.65,4.84,.235,0x43362b)
        for k in range(6):box(x+.242+.466*k,.85,-23.272,.091,4.91,.12,lacquer)
        box(x+1.405,2.165,-23.238,2.659,.098,.079,lacquer)
    box(176,5.165,-19.87,17.51,.631,.432,red)
    crowd(173,-14,179,-14,4,.8)
    crowd(172,-18,181,-18,5,.8)
    crowd(171,-3,182,-2,6)
    horse(166,-2,-.19,col=0x9e6742)
    horse(161,-1,-.15,col=0x4a352f)
    shop(196.85,-18.61,16.89,8.27,1,-.296,['人參發兌','燕窩發兌'])
    shop(212.46,-16.81,11.73,9.32,2,0,['祖傳相館'],2)
    shop(226.35,-16.89,13.916,9.35,2,0,['美酒'],2)
    for x in (210,223):
        for j in range(3):
            z=-10.41;x0=x+1.611*j
            beam((x0,.069,z),(x0,1.31,z),.573,0x388494,.47,8)
            beam((x0,1.25,z),(x0,1.42,z),.532,0xc59952,.53,8)
    crowd(141,-11,161,-11,11)
    crowd(140,-4,161,-2,14)
    crowd(192,-6,222,-6,12)
    for x,z in [(138,-24),(138,-18),(138,-13),(141,-9),(191,-26),(202,-26),(205,-24),(217,-26),(230,-25),(233,-26)]:
        tree(x,z,un(.92,1.88))

def medicine():
    shop(151,9,20.36,7.67,2,0,['藥材','藥材'],2)
    shop(169.39,9.97,13.11,8.531,1,0,['養壽堂'],1)
    shop(162,25.12,22.51,8.31,1,0,['發官寶藥','南北藥品'])
    shop(145.51,23.88,8.42,7.64,1,.16,['菜莊'])
    storefront(159,34.36,2.41)
    storefront(178.21,30.9,2.51)
    storefront(179.38,36.91,1.916)
    crowd(147,16.12,171,16.73,11)
    crowd(147,39,165,38,8)
    crowd(164,33.29,172,34,6)
    crowd(176,33.15,180,33.8,4)
    crowd(167,44,184,38.79,7)
    for x,z in [(139,1),(146,2),(163,2),(138.7,18),(142,34),(145,36),(149,35),(139,37)]:
        tree(x,z,un(.97,1.612))
    arch(185.85,19.72,-.108)
    shop(199.3,6.22,12.15,7.6,1,-.103,['古玩'],1)
    shop(214.111,4.77,14.58,6.69,1,0,['廣東'],1)
    shop(229.643,3.96,13.93,6.416,1,0,['金造'],1)
    shop(208.01,17.47,12.98,8,1,.032,['陽宅地理','卜卦命數'])
    shop(222.93,15.196,14.196,8.024,1,-.218,['上品精製粉色香皂'],2,False)
    sign(200.51,.576,23.328,'御藥寶膏名香發兌',6.5,1.03)
    horse(193.09,25.654,pi*.401,col=0x995939,silk=red)
    horse(195.22,25.543,pi*.48,col=0xf1e5cc,silk=red)
    horse(197.47,25.963,pi*.542,col=0x302a2c,silk=jasper)
    horse(205.51,33.34,.058,lead=True,silk=0x57a07d)
    for x in (191,194,197,199):
        person(x,.083,22.94,1.11,pick(mantles))
    crowd(202,26.14,221,24.39,17)
    crowd(208,28.78,227,22.26,12)
    crowd(180,22.17,188,25.42,5)
    crowd(198,29,202,29,4)
    crowd(188,3,188,17,6)
    crowd(232,7,232,18,5)
    for a,z in [(189.63,6.378),(193.69,13.17),(189.7,11.42),(233.984,21.451)]:
        tree(a,z,1.196)

def crossstreet():
    from palace import rampart
    rampart([(137,62),(150,62),(159,66),(164,74.86),(175,77),(192,76.8)],4.9)
    trail([(176,49),(179,59),(188,61),(199,54),(208,39)],2.78)
    for s in [-1,1]:
        u=182.834+s*5.72
        flag(u,64,6.702,0xd39a3e,s)
        sign(u+s*1.52,.682,63,'大小文武官員下馬',6.18,1.059)
    shop(180.861,69.566,15.566,5.831,1,pi,(),1,False)
    shop(200.626,64.173,15.727,8.556,1,pi+.147,['德森堂','香藥'],2)
    shop(218.72,46.57,13.62,8,1,.447,['畫扇'],2,False)
    shop(236.544,42.72,16.357,8.63,2,-.579,['畫寓','書畫'],2)
    shop(229.81,58.656,11.893,7.833,1,0,['古玩'])
    shop(248.246,63.379,19.14,7.094,1,pi-.059,['車裱扇面'],1)
    shop(264.62,69.16,12.265,8.307,1,.017,['成衣'],1)
    for x,z,w0,d,k in [(197,73.63,8,6,1),(224,71.4,17,7.8,1),(242,72.924,14,8,1),(251.376,74,4.89,7,1)]:
        house(x,z,w0,d,k,True)
    for x,z,s in [(141,54,1.85),(148,55,1.23),(152,54,1.12),(161,59,1.81),(169,55,1.03),(170,62,1.37),(157,57,1.39),
                  (192,55,1.34),(188,51,1.26),(208,49,1.72),(205,50,1.39),(203,47,1.03),(215,54,1.89),(217,60,1.42),(215,66,1.93),
                  (211,70,1.37),(208,74,1.94),(218,72,1.03),(278,72,1.48),(268,59,1.55),(271,64,1.24),(272,67,1.38),
                  (231,30,1.22),(238,29,1.17),(229,33,1.31),(233,27,1.09),(240,32,1.56),(243,30,1.44)]:
        tree(x,z,s,R.random()<.18)
    for i in range(22):
        t=i*2.3999
        tree(146+sqrt(i)*1.809*cos(t),70.6+sqrt(i)*1.319*sin(t),un(.83,1.61))
    crowd(171,56,185,55,8)
    crowd(190,57,201,51,7)
    crowd(219,37,231,26,6)
    horse(198,52,.72,col=0x915d42,rider=2)
    horse(193,49,.68,col=0xf1e5cc)
    crowd(222.18,53.11,225.16,53.51,3)
    arch(255.16,41.35,1.17)
    crowd(246,36,253,31,6)
    crowd(249,42,256,43,6)
    crowd(251,49,254,49,5)
    crowd(235,55,250,56,6)
    for j in range(4):
        horse(253.6+3.18*j,52.35+1.028*j,1.286,col=[0x975b32,0xf1e5cc,0x342930,0x724c37][j],silk=red if j%2 else jasper)
        person(252.63+3.184*j,.068,50.94+1.028*j,1.092,pick(mantles))
    storefront(259.77,59.427,1.811)

def culvert_market():
    # A dragon procession waves past stilt walkers wearing brightly coloured banners.
    trail([(285,-29),(277,-19),(264,-16),(246,-12),(239,-6)],2.31)
    shop(253,-24.8,12,5.58,1,0,(),0)
    shop(265.42,-24.4,10.9,6.074,1,.079,(),0)
    shop(295.43,-20.368,13.516,8.461,1,.032,['布莊'],1)
    shop(295.141,-8.74,16.29,7.738,1,-.108,['書廣','花綢'],2)
    shop(270.07,-5.881,18.8,6.872,1,.733,['古今字畫'],1)
    shop(282.476,8.088,14.5,6.719,1,1.052,['鮮明綢緞發客'],2)
    shop(294.874,18.926,14.71,7.646,1,.45,['弓箭盔纓','優製八百高弓'],1)
    shop(296.782,5.286,12.571,5.571,2,.099,['絲莊'],2)
    tree(274.508,-24.773,1.79)
    tree(280.38,-27.64,1.31)
    tree(285.009,-10.539,1.442)
    tree(286.401,-14.446,1.046)
    for j in range(6):
        x=247.334+j*2.604
        z=-5.933+.42*sin(j)
        y=2.452+.461*sin(j*1.4)
        c=[blue,red,0xc3a454,jasper,0xc68143,red][j]
        for i in [-1,1]:
            beam((x+i*.282,.056,z),(x+i*.144,y+.692,z),.052,red)
            rod((x+.051*i,y,z),(x+.328*i,y,z),.043)
        person(x,y,z,.928,c)
        beam((x-1.09,y+1.234,z),(x+1.093,y+.456,z),.035,wood)
        bulb(x-.919,y+1.17,z,.141,.144,red)
        bulb(x+.92,y+.49,z,.126,.146,red)
    crowd(247,-12,263,-12,12)
    crowd(265,-15.6,275,-16.92,8)
    crowd(275,-18,285,-26,9)
    for j in range(4):
        flag(277.7+j*1.91,-19.09-j*2.17,3.739+j*.28,red if j%2 else blue,-1)
    crowd(264,-1,273,6.798,10)
    crowd(271.763,8.34,276.836,14.264,6)
    crowd(279.56,16.91,284.5,21.23,8)
    crowd(243.76+3.27,-10,253.33,-8.53,4)
    for j in range(9):
        x=248.86+1.663*j
        z=.685+sin(j*1.038)
        person(x,.073,z,.944,red if j%2 else blue)
        rod((x,.98,z+.25),(x,2.827+.403*sin(j*1.334),z+.26),.042)
    def drag(t):
        return 248.86+1.663*t,2.827+.403*sin(t*1.334),.921+sin(t*1.038)
    for j in range(32):
        p=drag(j/4);r=drag((j+1)/4)
        beam(p,r,.336,[0x367b78,0x356883,0x399982,0xb63c29][j%4],n=7)
        beam(p,drag((j+.17)/4),.358,gold,n=7)
        x,y,z=p
        tri((x-.239,y+.224,z),(x+.187,y+.23,z),(x+.414,y+.606,z),red)
        for k in [-1,1]:
            tri((x-.186,y,z+.276*k),(x+.163,y,z+.285*k),(x+.227,y-.43,z+.332*k),gold)
    x,y,z=drag(0)
    bulb(x-.325,y+.092,z,.57,.524,red,8)
    for k in [-1,1]:
        bulb(x-.601,y+.284,z+.397*k,.154,.159,0xf9ebcd,8)
        bulb(x-.64,y+.277,z+.524*k,.069,.066,ink)
        beam((x-.238,y+.398,z+.214*k),(x+.119,y+.984,z+.43*k),.102,gold,.031,5)
        rod((x-.914,y-.18,z+.193*k),(x-1.461,y-.568,z+.533*k),.036,gold)
    bulb(x-.818,y-.083,z,.346,.184,0x468575,8)
    bulb(x-1.514,y+.218,z+.473,.216,.221,red,8)
    rod((x-1.514,.86,z+.473),(x-1.514,y+.218,z+.473),.047)
    person(x-1.524,.079,z+.267,1,jasper)
    crowd(247,3.758,254,4.628,7,variance=.191)
    crowd(259,4.637,265.1,6.94,7,variance=.171)
    horse(268.34,4.143,.647,col=0xf1e5cc,silk=red)
    umbrella=0xcc482c
    parasol(281.2,23.46,3.983,1.652,umbrella)
    crowd(277,19,278,25.538,5)
    crowd(282,27,291,35,8)
    crowd(286,25,297,30,10)
    # Tied bundles of arrows, hanging quivers and three recurved bows.
    space(294.58,28.831,.321)
    box(0,.084,0,5.33,1.097,1.44,0xa37548)
    for j in range(9):
        box(0,.118+j*.126,.732,5.311,.049,.067,wood)
    box(0,1.186,0,5.59,.129,1.596,0x805338)
    for j in range(5):
        u=-2.07+j*1.026
        for k in range(2):
            t=k-.5
            rod((u-t*.623,1.286,-.36),(u+t*.674,2.364,-.36),.076)
        for i in range(8):
            a=u-.196+i*.057
            rod((a,1.329,-.56),(a,2.921,-.853),.023)
            tri((a-.089,2.834,-.879),(a+.061,2.871,-.877),(a,3.19,-.906),0x4b5661)
    for j in range(3):
        a=-2.135+2.124*j
        rod((a-.851,1.389,.506),(a+.851,1.389,.506),.011,ivory)
        for i in range(7):
            def bow(t):
                return a+.851*t,1.39+.58*(1-t*t),.505
            rod(bow(i/3.5-1),bow((i+1)/3.5-1),.039,0x582d21)
    space()
    arch(299.564,39.962,pi/2)
    crowd(300.696,23.45,303.064,32.816,8)
    crowd(299.723,39.241,303.255,41.324,4)

def covered_cart(x,z,a):
    space(x,z,a)
    box(0,.751,0,2.44,.163,1.421,0x753923)
    for k in [-1,1]:
        for i in (0,1):
            box(0,.922+.595*i,k*.692,2.481,.089,.111,red)
            box(k*1.212,.922+.595*i,0,.091,.089,1.442,red)
        for i in range(8):
            box(i*.34-1.191,.925,.7*k,.061,.616,.058,lacquer)
        rod((-1.21,.9,k*.58),(-2.891,1.041,k*.588),.066,wood)
        for j in range(16):
            def rim(t,r):
                return .172+r*cos(t*pi/8),.802+r*sin(t*pi/8),k*.861
            rod(rim(j,.726),rim(j+1,.726),.069,red)
            rod(rim(j,.678),rim(j+1,.678),.036,gold)
            rod(rim(j,0),rim(j,.688),.038,wood)
        bulb(.172,.801,k*.891,.148,.153,gold)
    for j in range(3):
        b=.687*(j-1)-.094
        bulb(b,1.352,0,.35,.497,0xb8c8c0 if j%2 else 0x53838a,8)
        beam((b,1.486,0),(b,1.881,0),.159,0xa9beaf,n=8)
        beam((b,1.861,0),(b,1.944,0),.184,0x896440,n=8)
    person(-2.852,.078,0,1.128,0xa05032)
    space()

def procession():
    humpback(241,-6,4.31,.819)
    humpback(270,42,5.677)
    for x,z,c in [(238,-5.5,blue),(241,-6.59,red),(244,-5.98,jasper)]:
        person(x,bridgeY(x-241,.819),z,1.116,c)
    horse(270.31,42.147,-.034,bridgeY(.31),rider=1,silk=jasper)
    for x,z,c in [(266.921,42.196,0x996332),(273.331,41.171,blue),(273.662,43.247,0x7d452f),(275.761,41.818,red)]:
        y=bridgeY(x-270)
        person(x,y,z,1.114,c)
        if x<270:
            rod((x-.43,y+.82,z),(x+.272,y+2.797,z),.041,0x613122)
            bulb(x+.271,y+2.791,z,.089,.144,gold)
            tri((x+.24,y+2.64,z),(x+.127,y+2.21,z),(x+1.027,y+2.408,z+.043),ink)
    for j in range(6):
        x=263.693-j*1.21
        person(x,bridgeY(x-270),41.34+1.067*(j%2),1.042,[red,blue,jasper][j%3])
    for i in range(4):
        z=37.35-i*2.56
        x=279.72+i*2.32
        person(x,.08,z,1.12,pick(mantles))
        rod((x+.26,.079,z+.34),(x+.26,4.51,z+.34),.056)
        sign(x+.26,1.45,z+.41,'吉慶有餘',3.016,.69)
    parasol(278.17,37.483,3.617,1.637,red)
    parasol(285.36,35.785,3.711,1.27,blue)
    for i in range(3):
        z=37.915-i*3.278
        crowd(280.945+i*3.12,z,285.39+i*3.145,z+.344,4)
    crowd(283.7,43,296,45,9)
    crowd(289,40,296.3,40,5)
    covered_cart(288.512,52.891,-.062)
    parasol(289.181,52.81,3.448,1.947,blue)
    shop(298.78,59.62,10.366,7.5,2,.092,['川廣雜貨'],2)
    shop(299.5,74.93,8.45,6.588,1,pi,['生記'],1)
    storefront(295.228,52.994,1.814)
    crowd(292,49,303,49,8)
    crowd(296,68,303,68,6)
    horse(289.913,61.646,.878,col=0x644332,silk=red)
    tree(288.712,57.733,1.269)
    tree(292.247,64.338,1.582)
    # Drums and a small troupe performing before the eastern arch.
    for x,z in [(292.648,34.156),(295.758,35.774),(293.579,38.184)]:
        person(x,.074,z,1.082,pick([blue,red]))
        for k in [-1,1]:
            rod((x+k*.33,1.08,z+.229),(x+.06*k,1.421,z+.702),.039,wood)
        beam((x,.596,z+.592),(x,1.154,z+.592),.351,red,n=12)
        for h in [.621,1.119]:
            beam((x,h,z+.592),(x,h+.056,z+.592),.365,gold,n=12)
        beam((x,1.174,z+.592),(x,1.19,z+.592),.348,stone,n=12)

def joinery(x,z,length,depth,floors,angle):
    # Ridge caps, the rounded ends of the tiles, and paired details on both eaves.
    space(x,z,angle)
    h=3.53*floors
    n=round(length/.317)
    for j in [-1,1]:
        def tilepoint(i,t):
            f=(2*i/n-1)
            return (f*(length+.95)/2,h+1.72*(1-t)**1.48+abs(f)**7*(.19+t*.29)+.051,j*t*(depth+1.48)/2)
        for i in range(n+1):
            for t in (0,1/3,2/3):
                rod(tilepoint(i,t),tilepoint(i,t+1/3),.051,0x737977)
            p=tilepoint(i,1)
            beam(p,(p[0],p[1]-.014,p[2]+j*.116),.093,0x626866,.075,5)
    space()

def build():
    state=R.getstate()
    space()
    R.seed(1599)
    court()
    medicine()
    canal()
    culvert_market()
    crossstreet()
    procession()
    R.setstate(state)
    space()
