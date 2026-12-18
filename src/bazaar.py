"""South market in the Nandu scroll, from the Ao Mountain lantern float to the cattle pens.
Coordinates come from the 640 x 160 tracing grid. All scenery shares the city mesh.
"""
from watercity import *
from ground import banks,road
from signs import sign

red=0xaa3325
verm=0xc5422b
blue=0x30738a
ink=0x282a30
pearl=0xffedce
sun=0xdba542
verd=0x42847a
cinn=0x84442d
skin=0xe9af7b
dark=0x43362b
cloth=[0xc48c52,0x90837a,0x76949b,0x649685,0xc76047,0x4a7891,0x8e9e83,0xac8867,0x945455,0xd59961,0x397398,0xc6bc96,0x6a5a57]
ladies=[0xe89a72,0x84bd9c,0xd45542,0xeaad81,0x5e969b,0x9f757c,0x729e94]
lantern=0xcb3921

def rod(x,y,z,h,r=.07,t=wood):
    beam((x,y,z),(x,y+h,z),r,t)

def lamp(x,y,z,r=.33):
    rod(x,y-2.0*r,z,2*r,.027,wood)
    bulb(x,y-2*r,z,r,r*1.22,lantern,8)
    rod(x,y-3.16*r,z,r*.36,r*.61,sun)
    rod(x,y-3.94*r,z,r,.044,verm)

@living
def personage(x,y,z,a=0,h=1,c=None,woman=False,pose=0):
    """Ming street costume. Local positive z is the direction of the gaze."""
    co=cos(a);si=sin(a)
    def p(u,v,d): return x+h*(co*u-si*d),y+h*v,z+h*(co*d+si*u)
    c=c or pick(ladies if woman else cloth)
    band=tint(c,.57)
    f=pick([skin,0xd39968,0xd8a276,0xe2ab80]) if not woman else 0xf1bb8b
    for k in (-1,1):
        t=.105*k
        step=.14*k if pose==1 else .016*k
        beam(p(t,.065,step),p(t,.5,0),h*.092,ink,h*.119)
        beam(p(t,.057,step-.04),p(t,.07,step+.16),h*.077,ink,h*.06)
        wrist={2:(.65,.32),3:(1.28,.3),4:(1.72,.06)}.get(pose,(.73-k*step*.6,.16-k*step*.77))
        elbow=p(.312*k,1.23 if pose==4 else .85,.035)
        beam(p(.185*k,1.14,0),elbow,.105*h,c,.128*h)
        hand=p((.30 if pose==4 else .20)*k,*wrist)
        beam(elbow,hand,.134*h,c,.091*h)
        bulb(*hand,.069*h,.079*h,f,4)
    beam(p(0,.094 if woman else .3,0),p(0,.824,.0),.346*h,tint(c,.94),.228*h,6)
    beam(p(0,.78,0),p(0,1.207,0),.229*h,c,.267*h,6)
    beam(p(0,.79,0),p(0,.86,0),.244*h,band,.247*h,6)
    for k in (-1,1):beam(p(.121*k,1.2,.163),p(-.04*k,1.047,.218),.028*h,pearl)
    bulb(*p(0,1.345,.026),.154*h,.194*h,f,6)
    bulb(*p(0,1.466,-.017),.173*h,.102*h,ink,6)
    if woman:
        bulb(*p(0,1.527,-.112),.128*h,.114*h,ink,5)
        bulb(*p(.105,1.531,-.065),.052*h,.042*h,sun,4)
        beam(p(-.234,1.56,-.095),p(.22,1.524,-.1),h*.011,gold)
    elif pose!=4:
        beam(p(0,1.456,-.013),p(0,1.614,-.039),.171*h,ink,.191*h,5)
        if un(0,1)>.74:beam(p(0,1.305,.149),p(0,1.108,.201),.061*h,0x403331,.02*h,4)
    if h>.93:
        for k in (-1,1):beam(p(.039*k,1.367,.159),p(.089*k,1.378,.145),.012*h,ink)

def row(x,z,n,dx,dz=0,a=0,y=.04,female=False):
    randomizer=random.Random(round(10*x+31*z))
    for i in range(n):
        # Break long queues into couples and families. The alley bends behind the arch.
        sidestep=randomizer.uniform(-.27,.27)
        drift=.39*sin(i*1.72+z)+randomizer.uniform(-.14,.14)
        if dx<.6:
            u=x+i*dx+drift*2.456;v=z+i*dz+sidestep
        else:
            u=x+i*dx+sidestep;v=z+i*dz+drift
        personage(u,y,v,a+un(-1.05,1.05),un(.81,1.118),woman=female,pose=pick([0,1,2]))

def rail(x,y,z,b,h=.95,t=verm):
    for f in (0,.42,.95):
        box(x,y+f*h,z,b,.082,.096,t)
    n=math.ceil(b/1.16)
    for i in range(n+1):
        u=x+b*(i/n-.5)
        box(u,y,z,.094,h+.084,.11,t)
        if i<n:
            box(u+b/(2*n),y+h*.42,z,.062,h*.56,.073,t)
        if i%3==0:bulb(u,y+h+.124,z,.097,.092,gold,4)

def tiles(x,y,z,b,d,rise,shade=0x52555a,trim=0x7a7566,up=.63,hip=0):
    """Striped pantiles laid over a slightly swept roof with raised corner ridges."""
    n=max(8,round(b/.36))
    for k in (-1,1):
        def pt(u,v):
            return (x+(b*.5-hip*(1-v))*u,y+rise*(1-v)**1.54+up*abs(u)**7*(.38+.62*v),z+k*d*.5*v)
        for i in range(n):
            a=i*2/n-1;e=a+2/n
            for j in range(4):
                v=j*.25;u=v+.25
                q(pt(a,v),pt(e,v),pt(e,u),pt(a,u),tint(shade,1.11-.033*j-.095*(i%2)))
                if i%2==0 or i==n-1:
                    beam(pt(a,v),pt(a,u),.043,trim)
            beam(pt(a,1),pt(e,1),.118,wood)
            bulb(*pt(a,1),.1,.109,trim,4)
        for m in (-1,1):
            for i in range(4):
                beam(pt(m,i*.25),pt(m,(i+1)*.25),.105,trim)
            if hip:
                mid=(x+m*(b/2-hip),y+rise+.38*up,z)
                for i in range(4):
                    a=pt(m,i*.25);e=pt(m,(i+1)*.25)
                    c=(x+m*(b/2-hip+hip*.25*i),y+rise*(1-i*.25)**1.54,z)
                    f=(x+m*(b/2-hip+hip*.25*(i+1)),y+rise*(1-(i+1)*.25)**1.54,z)
                    if i:q(a,e,f,c,shade)
                    else:tri(mid,e,f,shade)
    for k in (-1,1):
        a=(x+k*(b/2-hip),y+rise+up*.38,z)
        beam((x,y+rise+.117,z),a,.167,trim)
        beam(a,(a[0]+k*.246,a[1]+.413,z),.169,trim,.078)

def lattice(x,y,z,b,h,t):
    box(x,y,z,b,h,.08,dark)
    n=round(b/.37)
    for i in range(n+1):box(x+b*(i/n-.5),y,z+.078,.052,h,.083,t)
    for j in (0,.18,.85,.93,1):box(x,y+j*h,z+.082,b+.06,.061,.08,t)
    for j in range(n):
        u=x+b*(j/n-.5)
        beam((u,y+h*.49,z+.065),(u+b/n,y+h*.68,z+.065),.028,t)
        beam((u,y+h*.49,z+.065),(u+b/n,y+h*.32,z+.065),.028,t)

def shop(x,z,b,d,k,accent,angle=0,marquee=False):
    """Front edge at z, with recessed show windows and projecting balcony."""
    space(x,z,angle)
    floors=3.48*k
    off=b/2
    bays=max(2,round(b/3.6))
    w0=b/bays
    lime=pick([0xe4c695,0xe7d6b8,0xd9bb92,0xebc98e])
    box(0,0,-d/2,b,.27,d,0x928470)
    box(0,.27,-d/2-.83,b,floors-.25,d-1.66,lime)
    for l in range(k):
        base=l*3.48
        top=base+3.48
        box(0,base+.214,-.78,b,.113,1.84,0xaf895f)
        box(0,top-.34,-.03,b+.17,.32,.21,accent)
        box(0,top-.398,-.026,b+.22,.064,.242,gold)
        for j in range(bays+1):
            u=w0*j-off
            box(u,base+.24,0,.168,3.19,.182,cinn)
            box(u,base+.22,0,.277,.28,.27,0x86776a)
            box(u,top-.55,0,.49,.2,.26,cinn)
            box(u,base+.26,-1.584,.16,3.22,.23,accent)
            if j==bays:continue
            a=u+w0*.5
            lattice(a,base+.447,-1.614,w0-.21,2.593,accent)
            for i in (-1,1):
                beam((a+i*(w0*.5-.13),top-.35,.064),(a+i*(w0*.5-.55),top-.11,.064),.044,gold)
            if not l:
                box(a,.222,-.466,w0-.35,.779,.65,wood)
                box(a,.985,-.453,w0-.27,.09,.78,clay)
                for i in range(5):
                    v=a+(i-2)*w0*.155
                    if j%2:
                        for f in range(3):box(v,1.081+.107*f,-.35,.452,.103,.426,pick(cloth))
                    else:
                        bulb(v,1.223,-.433,.213,.239,pick([0xacc4b6,0x7496a4,0xe8deb9,0xac6948]),6)
                        rod(v,1.338,-.433,.156,.109,0xd4e1cd)
                personage(a,.334,-1.13,un(-.32,.32),.99,pose=2)
            elif j%3!=2:
                for i in (-1,1):
                    personage(a+i*.531,base+.338,-.49,un(-.43,.43),un(.88,1.03),woman=bool(j%2))
            if j%2==0:lamp(a,top-.01,.44)
        if l:rail(0,base+.321,.146,b,.91,accent)
        if 0<l<k:
            tiles(0,base-.168,.056,b+.61,2.41,.387,up=.275)
        for side in (-1,1):
            for j in range(3):
                box(side*off,base+.18,-2-j*(d-2)/3,.123,3.309,.17,wood)
                box(side*off,base+.855,-2-(j+.5)*(d-2)/3,.14,1.46,(d-2)/4.5,dark)
            box(side*off,top-.39,-d*.5,.13,.242,d,wood)
    for s in (-off,off):
        tri((s,floors-.11,-d),(s,floors+1.626,-d*.5),(s,floors-.11,-1.66),lime)
    tiles(0,floors,-d*.5,b+1.23,d+2.125,1.862,shade=pick([0x535758,0x554c43,0x4c565a,0x60605a]))
    if marquee:
        for j in range(bays):
            u=-off+w0*j
            for i in range(5):
                x0=u+w0*i/5;x1=x0+w0/5
                c=tint(accent,1+.16*(i%2))
                q((x0,3.002,.1),(x1,3.002,.1),(x1,2.481,2.127),(x0,2.481,2.127),c)
                q((x0,2.481,2.127),(x1,2.481,2.127),(x1,2.235,2.127),(x0,2.235,2.127),c)
            rod(u,0,2.127,2.55,.051,cinn)
    space()

def shade(x,z,b,d,y,c):
    for k in (-1,1):
        for l in (-1,1):rod(x+k*b*.5,.02,z+l*d*.5,y+.113,.06,cinn)
    def pt(i,j):
        return (x+b*(i/8-.5),y-.482*sin(pi*i/8)-.28*sin(pi*j/7)-.21*j/7,z+d*(j/7-.5))
    for j in range(7):
        for i in range(8):
            q(pt(i,j),pt(i+1,j),pt(i+1,j+1),pt(i,j+1),tint(c,1-.02*(j%2)))
            if j in (0,3,6):beam(pt(i,j),pt(i+1,j),.035,pearl)
            if j==6:
                a=pt(i,7);v=pt(i+1,7)
                tri(a,v,((a[0]+v[0])*.5,a[1]-.437,a[2]),tint(c,.89))

def parasol(x,z,y,r,c):
    rod(x,0,z,y,.042,cinn)
    def tip(j):
        a=pi*j/6;return x+cos(a)*r,y-r*.34,z+sin(a)*r
    for j in range(12):
        tri((x,y,z),tip(j),tip(j+1),tint(c,.95+.06*(j%2)))
        beam((x,y-.02,z),tip(j),.021,wood)
    bulb(x,y+.042,z,.105,.104,gold)

def cake(x,z):
    box(x,0,z,2.52,.84,1.15,cinn)
    box(x,.81,z,2.65,.124,1.23,clay)
    for i in (-1,1):
        rod(x+i*.643,.939,z,.22,.516,0xaa652d)
        for j in range(3):
            for k in range(3-j):
                for m in range(3-j):
                    bulb(x+i*.643+.223*(m-1+j*.5),1.164+.133*j,z+.241*(k-1+j*.5),.143,.116,pearl,5)
    personage(x,0,z-.874,0,1,pose=2)

def viewing(x,z,b):
    """Two tiers of spectators in the sailcloth grandstands."""
    d=7.25
    box(x,1.52,z,b,.23,d,0x854932)
    shade(x,z,b+.47,d+.17,5.51,0xc6a36d)
    for j in range(3):
        y=1.75+j*.528
        v=z+2.41-2.41*j
        box(x,y-.528,v,b,.528,2.408,tint(0x8c5337,1+.052*j))
        for a in range(round(b/1.2)):
            u=x-b*.5+.61+1.14*a
            personage(u,y,v-.304,un(-.3,.3),un(.88,1.065),woman=True,pose=2)
            if a%4==1:personage(u+.266,y,v+.35,.5,un(.51,.72),pick(ladies),woman=True)
    rail(x,1.73,z+3.58,b,.67,wood)
    for k in (-1,1):
        for i in range(round(b/.78)+1):rod(x-b*.5+b*i/round(b/.78),0,z+3.49*k,1.55,.087,wood)
        lamp(x+(b*.5-.66)*k,5.03,z+3.7,.345)
    for j in range(7):
        box(x+b*.5+.38+j*.48,0,z+2.42,.49,1.748-.243*j,2.28,0xa87149)

def stilt(x,z,direction=0,style=0):
    space(x,z,direction)
    a=1.94+.33*sin(x)
    c=pick([red,blue,verd,sun])
    for k in [-1,1]:
        foot=(.187*k,a,0)
        beam((.41*k,.08,.224*k),(.155*k,a+.661,0),.043,verm)
        beam((0,a+.106,.01*k),(.239*k,a+.106,.01*k),.056,wood)
    personage(0,a+.13,0,0,1.061,c,pose=3)
    if style==0:
        for k in [-1,1]:
            beam((k*.221,a+1.418,.33),(k*.601,a+2.591,.48),.024,cinn)
            rod(k*.601,a+2.56,.48,.087,.345,blue)
            rod(k*.601,a+2.635,.48,.034,.36,pearl)
    elif style==1:
        rod(-.381,a+1.13,.39,1.826,.045,cinn)
        sign(-.381,a+1.844,.402,"江湖把戲",1.62,.456)
    else:
        for k in [-1,1]:
            bulb(.243*k,a+1.514,.336,.24,.243,gold,7,rz=.32)
    space()

def lion(x,z,k,color):
    # Front dancer under the papier-mache head, rear dancer under the skirt.
    for i in range(2):
        u=x+1.167*k*i
        for t in (-1,1):
            beam((u+t*.171,.14,z+t*.239),(u+t*.27,1.2,z+t*.23),.137,0xd38a39,.197)
            bulb(u+t*.17,.123,z+t*.23,.216,.136,red,6)
        bulb(u,1.152,z,.634,.734,color)
    for i in range(9):
        u=x+k*i*.209;y=1.325+.174*sin(i)
        bulb(u,y,z,.582,.594,tint(color,1+.12*sin(i)))
        for j in (-1,1):bulb(u,y-.327,z+j*.479,.143,.222,sun,5)
    face=x-k*.399
    bulb(face,1.656,z,.91,.948,color,9)
    for i in range(16):
        a=i*pi/8
        bulb(face+.825*sin(a),1.68+.799*cos(a),z+.364,.272,.267,tint(color,1+.227*(i%2)),6)
    for side in (-1,1):
        u=face+.341*side
        bulb(u,1.877,z+.655,.322,.347,verm,8)
        bulb(u,1.877,z+.773,.291,.291,pearl,7)
        bulb(u,1.839,z+.962,.162,.161,ink,7)
        bulb(u+.05,1.876,z+1.078,.049,.051,pearl)
        bulb(u+.075*side,2.094,z+.702,.365,.104,sun)
    bulb(face,1.281,z+.773,.536,.206,red,7)
    bulb(face,1.556,z+.82,.294,.181,sun,6)
    for i in range(7):
        u=face+(i-3)*.095
        beam((u,1.213,z+1.055),(u,1.125-.415*sin(i*pi/6),z+1.101),.045,pearl,.022)

def penny_gate():
    """The three-span painted gateway beyond the lion dancers."""
    x=364;z=36.65
    for k in (-1,1):
        for u,h in ((4.11,9.25),(7.524,6.14)):
            pos=x+k*u
            rod(pos,0,z,h,.174,verm)
            box(pos,0,z,.586,.632,.62,0x8c7a62)
            bulb(pos,h+.424,z,.213,.363,gold)
            for a in (-1,1):beam((pos,.16,z+1.26*a),(pos,3.21,z),.091,cinn)
        box(x+5.76*k,5.025,z,3.51,.707,.263,verd)
        tiles(x+5.76*k,5.82,z,4.57,1.66,.417,up=.24)
        lamp(x+6.512*k,5.14,z+.41)
        lamp(x+2.74*k,7.758,z+.41,.466)
    box(x,7.57,z,8.436,1.244,.33,verd)
    for h in (7.57,8.78):box(x,h,z,9.616,.181,.45,verm)
    for k in (-1,1):beam((x+k*4.11,6.332,z),(x+k*2.625,7.682,z),.134,red)
    tiles(x,8.894,z,10.221,2.56,.832,up=.49)
    for i,c in enumerate('街市南'):sign(x+(i-1)*1.211,7.674,z+.247,c,1.026,1.21)

def bell():
    x=339;z=-10
    box(x,0,z,12,1.23,10,0xb19a78)
    for i in range(6):box(x,0,z+5.205+i*.411,6.176,1.217-i*.201,.42,0xc3ad8c)
    for k in (-1,1):
        for j in (-1,1):
            box(x+k*4.663,1.23,z+j*3.45,.591,7.974,.605,cinn)
            beam((x+k*4.663,6.72,z+j*3.45),(x+k*3.067,8.8,z+j*3.45),.157,verm)
            lamp(x+k*4.183,8.681,z+j*4.421,.44)
        lattice(x+k*3.358,1.23,z+3.372,2.258,5.921,red)
        box(x+k*4.95,1.23,z,.37,7.89,7.75,clay)
        for i in range(9):
            rod(x+k*(.11+i*.236),1.23,z+3.47,2.856,.065,verm)
    box(x,1.23,z-3.47,9.91,7.871,.46,dark)
    rod(x,6.187,z,2.758,.166,ink)
    bulb(x,5.797,z,1.565,1.645,0x5e5a46,12)
    beam((x,3.22,z),(x,5.573,z),1.933,0x4a5448,1.551,12)
    for j in (3.193,3.583,5.187,5.863):rod(x,j,z,.108,2.041-.122*(j-3),0xa9874e)
    box(x,8.352,z,10.84,.828,8.634,verm)
    tiles(x,9.031,z,15.1,13,2.227,up=1.158,hip=3.61)
    box(x,10.137,z,8.71,1.754,6.13,red)
    tiles(x,11.847,z,13.614,10.414,3.558,up=1.301,hip=3.2)
    for k in (-1,1):
        for i in range(17):
            bulb(x+(i-8)*.613,11.334,z+k*3.322,.328,.354,pearl if i%2 else lantern)
    for i in range(3):bulb(x,15.398+i*.375,z,.424-i*.107,.352,gold)
    sign(x+4.66,2.025,z+3.969,"當",1.816,1.719)

def lantern_hill():
    x=319.25;z=6
    for i in range(3):
        u=x+(i-1)*5.651
        for k in (-1,1):
            rod(u+k*2.151,0,z,6.75,.138,red)
            box(u+k*2.151,.13,z+.199,.365,4.511,.13,pearl)
            lamp(u+k*1.767,5.682,z+.147,.27)
        box(u,5.624,z,5.77,1.011,.317,verm)
        box(u,5.708,z+.17,5.17,.812,.038,pearl)
        box(u,5.13,z,4.523,.555,.21,blue)
    for i,c in enumerate("山鰲"):sign(x+i*1.249-.624,5.736,z+.275,c,.781,1.001)
    for k in (-1,1):
        for a in (-.462,.462):
            beam((x+7.625*k,0,z-4.4+a*4),(x+7.018*k,8.051,z-2.2),.116,wood)
        beam((x+7.018*k,6.576,z-2.2),(x+4.343*k,10.241,z-3.502),.16,wood)
    for j in range(2):
        h=6.593+j*3.779;v=z-1.123-2.377*j
        box(x,h-.25,v,16.67-j*4,.358,4.35,wood)
        for i in range(36):
            u=x+(1-j*.214)*un(-7.467,7.467)
            bulb(u,h+un(.063,.78),v-1.147,.898,un(1.071,2.348),pick([0x477061,0x52614b,0x6c8361,0x515549]),5,4)
        for i in range(6):
            u=x+(i-2.5)*(2.625-j*.49)
            bulb(u,h+.269,v+.993,1.311,.339,verd,7)
            for k in range(8):
                a=k*pi*.25
                bulb(u+.825*cos(a),h+.431,v+.993+.917*sin(a),.332,.195,pick([0xcb5640,pearl,sun]),5)
            bulb(u,h+2.041,v+.867,1,.992,gold,10,rz=.274)
            bulb(u,h+2.051,v+.934,.889,.914,pearl,10,rz=.294)
            personage(u,h+.524,v+1.344,0,1.228,[verm,blue,sun,verd,red,0xc78a45][i],pose=3)
            lamp(u,h+.14,v+2.284,.368)
    for side in (-1,1):
        rod(x+side*1.776,11.31,z-2.896,3.24,.073,verm)
    tiles(x,14.55,z-2.896,5.421,3.117,1.166,0x467978,sun,up=.438,hip=1.48)
    bulb(x,16.234,z-2.896,.33,.565,sun)

def ox(x,z,angle,c):
    space(x,z,angle)
    for j in (-1,1):
        for k in (-1,1):
            u=j*.781
            beam((u+k*.18,.096,.295*k),(u,.921,.296*k),.074,0x604535,.122)
            bulb(u+k*.18,.101,.295*k,.095,.104,ink,4)
        bulb(j*.386,1.038,0,.792,.529,c,7,rz=.632)
    beam((-.638,1.128,0),(-1.277,1.281,0),.363,c,.219)
    bulb(-1.337,1.169,0,.294,.34,c)
    bulb(-1.566,1.003,0,.22,.192,0x583a2f,6)
    for k in (-1,1):
        beam((-1.222,1.344,k*.103),(-1.072,1.436,k*.446),.078,0x473127,.057)
        beam((-1.072,1.436,k*.446),(-.94,1.664,k*.511),.057,0x473127,.018)
        bulb(-1.451,1.269,k*.186,.043,.041,ink)
    beam((.989,1.34,0),(1.271,.547,.112),.037,wood)
    bulb(1.271,.542,.114,.071,.176,ink,4)
    space()

def cattle():
    # Rear cattle sheds, half-open to the lane.
    for i in range(3):
        u=424.1+i*12.938
        tiles(u,3.371,-4.225,13.016,10.195,1.514,up=.279)
        box(u,0,-8.067,12.845,3.543,.221,clay)
        for j in range(4):
            for k in (-1,1):
                box(u-6.311+j*4.208,0,-4.217+k*3.851,.192,3.396,.194,wood)
        for j in range(14):rod(u-6+j*.62,0,-.34,2.938,.058,wood)
        for j in (-1,0,1):ox(u+j*3.43,-4.725,un(-.3,.3),pick([0xb47d49,0x89613a,0x734b31,0x855834]))
    sign(445.814,1.741,-.176,"牛行",2.23,1)
    for i in range(7):
        ox(422+i*5.15,un(1.823,4.026),un(-.65,.65),pick([0xb47d49,0x89613a,0x423633,0x855834]))
        personage(424.175+i*5.15,0,2.716,1.12,1,pose=2)
    rail(438,0,5.476,30,.93,0x69523c)
    for k in (-1,1):
        rail(455.82,0,.231+k*1.62,3.725,.96,0x69523c)
    row(426,7.134,15,1.92,0,1.16)

def ladder_trick(x,z):
    for k in (-1,1):
        personage(x+k*.795,.04,z,.193,1.012,c=0xc79556,pose=4)
        beam((x+k*.951,1.677,z+.041),(x+k*.471,7.787,z-.163),.058,verm)
    for i in range(14):
        m=.949-i*.034
        beam((x-m,1.765+.443*i,z+.037-.015*i),(x+m,1.765+.443*i,z+.037-.015*i),.052,verm)
    for k in (-1,1):
        beam((x+k*.153,6.849,z+.287),(x+k*.509,7.515,z-.053),.091,blue,.076)
        beam((x+k*.115,7.076,z+.156),(x+k*.261,7.746,z+.312),.074,red)
        beam((x+k*.261,7.746,z+.312),(x+k*.372,8.225,z+.044),.061,skin)
        bulb(x+k*.372,8.225,z+.044,.099,.057,ink)
    bulb(x,6.464,z+.314,.144,.168,skin)
    bulb(x,6.374,z+.305,.151,.105,ink)
    beam((x,6.597,z+.244),(x,7.157,z+.216),.201,verd,.19,6)

def traffic():
    # The red stilts, plate spinners and the gong players cross the main road.
    for i,x in enumerate([314,318.1,322,326,330,334.5,339,343,347.9]):
        stilt(x,road(x)+(-1)**i*1.05,un(-.58,.58),i%3)
    for i in range(5):
        x=307.224+1.22*i
        personage(x,.064,road(x)+.5,1.127,.88,pose=1)
    for i in range(3):
        x=309+2.117*i;z=road(x)-4.88
        parasol(x,z,2.977,1.322,blue)
        box(x,.78,z,1.756,.083,.878,cinn)
        for k in (-1,1):rod(x+k*.676,0,z,.843,.068,wood)
        for k in (-1,0,1):bulb(x+.374*k,.994,z+.151,.183,.166,0x89b5a9)
    for i,text in enumerate(["吉慶有餘","五穀豐登","太平有象"]):
        x=351+i*2.246;z=road(x)-1.655
        personage(x,.081,z,1.157,1.017,c=blue,pose=2)
        rod(x-.34,.716,z,3.057,.029,red)
        sign(x-.34,1.836,z,text,2.125,.551)
    for i in range(5):
        x=364.628+i*1.64;z=road(x)-2.526+i%2
        personage(x,.081,z,.047,.978,pick(cloth),pose=3)
        bulb(x,1.167,z+.404,.358,.368,gold,9,rz=.39)
        bulb(x,1.167,z+.492,.114,.118,0x9e5f29)
    # red pushcart with spoked wheels and fruit
    x=378;z=52
    box(x,.642,z,2.61,.213,1.664,verm)
    for k in (-1,1):
        beam((x-.646,.82,z+k*.738),(x+2.875,.932,z+k*.738),.058,cinn)
        for i in range(5):box(x+.59*i-1.18,.746,z+k*.738,.086,.51,.086,verm)
        box(x,1.166,z+k*.738,2.611,.111,.136,verm)
        def rim(j):
            a=pi*j/8;return (x-.358+.636*cos(a),.71+.634*sin(a),z+k*.975)
        for i in range(16):
            beam(rim(i),rim(i+1),.079,red)
            beam((x-.358,.71,z+k*.975),rim(i),.032,cinn)
    for i in range(27):
        bulb(x+(i%9-4)*.246,1.033,z+.321*(i//9-1),.179,.187,pick([0xdf8a28,0xb34723,0x989348]),5)
    personage(380.928,.081,z,1.315,1.071,blue,pose=2)
    # Two groups of theatre crowds. Their backs face the viewer on the near side.
    for j,(u,v) in enumerate([(317,353),(384,419),(419,459)]):
        for i in range(round((v-u)/1.152)):
            x=u+1.152*i
            if i%7!=3:personage(x+.134*sin(i*2.91),.08,road(x)-5.82+un(-.553,.553)+.639*sin(i*1.23),un(-.84,.84),un(.78,1.085))
            if i%8!=4:personage(x+.153*cos(i*2.31),.09,road(x)+6.21+un(-.506,.506)+.639*cos(i*1.48),pi+un(-.98,.98),un(.86,1.08),woman=i%4==0)
            if i%5==1:personage(x,.08,road(x)+4.186,pi+un(-.4,.4),.637,c=pick(ladies))
    for i in range(49):
        x=386+i*1.48+.23*sin(i*1.31)
        personage(x,.082,road(x)+un(-1.162,1.381),1.371+un(-.21,.21),un(.813,1.08),pose=1)
    row(354,62.037,13,1.369,-.045,1.251)
    row(429,71.633,19,1.474,-.115,1.692)

def board(x,z,name,h,w=.934):
    rod(x,0,z-.119,h+.717,.066,cinn)
    box(x,h+.558,z,w+.28,.072,.219,cinn)
    sign(x,.531,z,name,h,w)

def build():
    space()
    state=R.getstate()
    R.seed(1578)
    # Parallel lanes on the levee, between the wards, and under the arches.
    for x,z,b,d in [(385,8.713,149,5.1),(392.16,31.426,72,4.87),(364,25.49,10,41.81),
                    (318,18.137,5.91,43.616),(385.4,35.702,5.85,38.415),(419.76,22.103,4.53,25.693)]:
        # The paths are laid just beneath the crown of the continuous main street.
        q((x-b/2,.019,z-d/2),(x-b/2,.019,z+d/2),(x+b/2,.019,z+d/2),(x+b/2,.019,z-d/2),0xc69f71)
    # Rear wall, bell pavilion and the temporary lantern mountain.
    shop(316.927,-11.72,19.776,10.324,2,blue)
    lantern_hill()
    bell()
    shop(351.917,-5.63,10.262,7.993,1,cinn)
    row(328,1.97,16,1.799,.058,1.561)
    row(312,10.329,11,1.474,-.054)
    for x in (310.517,327.746,331.273,353.126):tree(x,banks(x)[1]+3.076,1.075)
    # The acrobats on the quay. Their ladder runs upward between the roofs.
    for x in range(361,392,4):rail(x,0,banks(x)[1]+2.081,4.08,.986,0xc6b89a)
    ladder_trick(369.731,.077)
    row(360,-4.234,27,1.201,.023)
    row(362,-2.273,20,1.453,.014)
    row(372,1.705,8,1.525,.141)
    board(375,1.118,'走海俠手',3.54)
    tree(394.611,-.942,1.461,True)
    tree(399.138,.233,1.551,True)
    shade(409.131,.499,13.42,7.24,3.961,0xd9bc87)
    for i in range(3):
        u=404.748+4.117*i
        cake(u,1.128)
        personage(u+1.437,.063,1.834,1.253,1.093,pose=2)
    cattle()
    # Two-storey counting houses along the west frontage.
    shop(310.47,25.039,8.74,11.251,1,cinn)
    shop(329.108,33.35,15.735,15.639,2,red)
    shop(347.417,34.671,18.931,14.73,2,blue)
    for x,z,name,h in [(321.286,34.46,'兌換金珠',5.693),(328.859,34.39,'兌換金珠',5.693),
                       (331.94,34.97,'西北兩口皮貨',7.49),(336.864,34.622,'西北兩口皮貨發客',7.738),
                       (338.33,35.49,'東西兩洋貨物俱全',7.128),(346.573,35.61,'東西兩洋貨物俱全',7.293),
                       (356.334,35.477,'天之美祿',5.416)]:
        board(x,z,name,h,1.062)
    for x in (340.561,350.662,354.145):
        beam((x-.731,6.251,34.658),(x-.731,6.251,35.314),.051,cinn)
        beam((x-.731,6.251,35.314),(x+.732,6.251,35.314),.051,cinn)
        box(x,4.674,35.271,1.423,1.535,.027,blue)
        sign(x,4.855,35.326,'酒',1.235,1.163)
    for i in range(4):
        x=316.777+3.61*i
        cake(x,38.016)
    row(320,40.575,21,1.54,.087)
    row(336,38.621,13,1.567,.025)
    row(342.7,42.931,8,1.476,.163)
    # Festive arch, lions and hot cakes.
    penny_gate()
    lion(362.124,43.219,-1,0x307e87)
    lion(365.861,43.453,1,0x659b74)
    bulb(363.819,1.059,44.011,.389,.39,verm,8)
    beam((363.819,1.059,44.011),(363.931,1.136,45.592),.032,wood)
    personage(364.025,.053,45.729,pi,.979,red,pose=2)
    for i in range(3):
        x=373.481+3.59*i
        parasol(x,41.627,3.74,1.915,blue)
        cake(x,42.135)
        personage(x+1.133,.026,43.292,2.731,.966,pose=2)
    board(374,39.383,'細點',2.842)
    shop(379.73,32.86,14.287,13.764,1,verd,marquee=True)
    board(385.321,35.724,'京式靴鞋店',5.54,1.005)
    # High red lattices and the two packed awnings outside the silver shop.
    shop(402.621,40.511,26.578,13.33,2,red,.077)
    for i,x in enumerate((390.811,406.132,409.013,414.677)):
        t='萬源號通商銀舖' if i<2 else '極品官帶'
        board(x,42.817+.077*(x-402.61),t,8.531 if i<2 else 6.085,1.146)
    row(390.881,46.707,19,1.352,.104)
    row(398.324,48.867,11,1.474,.104)
    viewing(425.455,47.923,14.388)
    viewing(443.195,46.249,13.843)
    row(417,53.022,26,1.524,-.034)
    row(423.483,54.71,19,1.622,-.088)
    # Inner lanes and the hat merchant behind the sheds.
    shop(387.1,21.132,26.284,8.755,1,cinn)
    shop(445.54,34.626,25.436,12.749,1,blue)
    board(445.82,35.344,'帽店',3.541,1.041)
    for i in range(14):
        x=403.223+i*1.939
        tree(x,un(13.59,20.02),un(.87,1.637),i%5==1)
    for i in range(11):
        tree(421.41+i*.893,un(26.813,37.951),un(1.232,2.136))
    for i in range(8):tree(433.535+i*3.156,un(13.853,16.069),un(.789,1.43))
    row(431.403,38.12,16,1.647,.022)
    row(426.135,10.422,16,1.748,.097,1.43)
    row(365,14.644,8,.184,2.487,.162)
    row(319.673,16.427,9,-.071,2.019)
    # The near row is cropped at the bottom of the painted scroll.
    shop(314.55,73.31,16.289,9.423,1,blue,.127)
    shop(333.542,77.298,18.407,9.54,1,cinn)
    shop(377.487,76.814,15.312,10.435,1,cinn)
    shop(397.447,78.136,22.481,11.451,2,blue)
    for x,name in [(312,'川廣雜貨'),(316,'名茶發客'),(325,'名茶發客'),(329,'糧食豆穀老行'),(341,'生熟藥材')]:
        board(x,road(x)+13.031,name,5.862)
    for i in range(5):kiosk(346.116+4.514*i,71.117,pick([0x905536,blue,0xca9049]))
    for i in range(6):kiosk(417.121+6.79*i,76.446,pick([0xbf814e,blue,0x8e5144]))
    traffic()
    festivities()
    traders()
    space()
    R.setstate(state)

def festivities():
    """Street furnishings, the antler standard and embroidered parade banners."""
    for x,z,rotation in [(359.19,40.305,.323),(368.259,39.684,-.123)]:
        space(x,z,rotation)
        personage(.183,0,0,.16,1.081,verm,pose=3)
        rod(0,0,.32,5.153,.055,red)
        bulb(0,5.161,.32,.122,.154,gold)
        for side in (-1,1):
            beam((0,4.844,.311),(side*.69,4.903,.311),.057,gold)
            for i in range(11):
                def point(j,k):
                    d=j/11
                    return (side*(.079+.57*k+.21*sin(d*3.6)),4.848-d*(2.59+.417*k),.322+.143*sin(1.735*d*pi+.17*k))
                for j in range(3):
                    q(point(i,j/3),point(i,(j+1)/3),point(i+1,(j+1)/3),point(i+1,j/3),verm if j!=2 else sun)
            lamp(side*.646,4.874,.322,.193)
        space()
    personage(363.714,.02,39.38,0,1.107,blue,pose=3)
    rod(363.528,0,39.638,5.227,.074,cinn)
    for k in (-1,1):
        for j in range(4):
            a=(363.528+k*.221*j,3.084+.732*j,39.638)
            b=(a[0]+k*.226,a[1]+.738,39.638)
            beam(a,b,.103,verm,.072)
            beam(a,(a[0]+k*.526,a[1]+.399,39.631),.087,verm,.065)
            beam((a[0]+k*.526,a[1]+.399,39.631),(a[0]+k*.562,a[1]+.721,39.623),.068,verm,.021)
    # Several light strands tie the temporary awnings to the merchants' gallery.
    for x,z,b,ht in [(414.981,41.925,17.831,5.745),(433.824,40.48,16.391,5.823),(346.44,67.035,18.746,4.97)]:
        for i in (0,1):rod(x+b*i,0,z,ht+.321,.085,wood)
        for i in range(12):
            def point(j):
                f=j/12
                return (x+b*f,ht-.995*sin(f*pi),z)
            beam(point(i),point(i+1),.023,wood)
            if i%2:lamp(*point(i),.271)
    # Distinct paving bands in the inner alleys, behind the shopfronts.
    for x,z,n,dx,dz in [(310,8.65,94,1.567,0),(315.922,3.913,18,0,1.663),
                        (360.374,13.314,14,0,1.629),(367.416,13.314,14,0,1.629),
                        (377.318,47.381,10,1.147,0),(416.131,52.107,27,1.471,-.113)]:
        for i in range(n):
            u=x+i*dx;v=z+i*dz
            box(u,0,v,dx*.988 if dx else .437,.031,dz*.988 if not dx else .432,pick([0xcab695,0xad9a7e,0xc0a788]))
    # Flowering trees between the leased stands and the silver shop.
    for x,z in [(403.576,23.607),(409.761,22.956),(415.083,24.564),(417.784,19.637)]:

        tree(x,z,1.242)
        for i in range(96):
            f=i*.618*2*pi
            r=un(.77,3.443)
            a=(x+r*cos(f),6.748-r*.328+un(-.746,.588),z+r*sin(f))
            beam((x+cos(f)*.514,3.982,z+sin(f)*.514),a,.031,0x54382d,.019,3)
            bulb(*a,un(.18,.37),un(.18,.396),pick([0xdf9383,0xf8beac,0xe6a892,0xf3c4ae,0xffddce]),5,4)

def traders():
    def group(x,z,count,radius=1.32,style=0):
        for i in range(count):
            a=i*pi*2/count
            r=radius+un(-.124,.124)
            u=x+sin(a)*r
            v=z+cos(a)*r
            h=un(.868,1.093)
            if i==0 and style!=2:h=.671
            personage(u,.037,v,pi-a+un(-.37,.37),h,woman=style==1 and i%2==1,pose=pick([0,1,2]))
            if i==1 and style==1:
                parasol(u+.31,v-.233,2.419,1.088,pick([blue,0xa14b32,0xc19760]))
            if i==2 and style==2:
                rod(u+.315,.598,v+.082,2.441,.036,cinn)
                lamp(u+.315,3.048,v+.082,.234)
    def stall(x,z,angle=0):
        space(x,z,angle)
        parasol(0,-.114,3.126,2.014,pick([0xd6a555,blue,0x427d70,0x975742]))
        box(0,.727,.34,3.138,.119,1.215,cinn)
        for k in (-1,1):
            for j in (-1,1):rod(1.278*k,0,.341+j*.425,.744,.072,wood)
            lamp(1.414*k,2.623,.43,.208)
        for j in (-1,0,1):
            u=.966*j
            rod(u,.845,.41,.146,.445,0x98603d)
            c=pick([0xd1602e,0xeaa638,0x7a9149,0xddca9f])
            for a in range(6):bulb(u+.262*cos(a*pi/3),1.024,.41+.262*sin(a*pi/3),.133,.121,c,5)
            bulb(u,1.161,.41,.138,.123,c,5)
        personage(.395,.034,-.726,.358,.951,pose=2)
        personage(-1.242,.034,1.562,-2.578,.931,pose=1)
        space()
    for x,z,a in [(309.087,30.021,.051),(313.215,31.938,.268),(331.219,14.016,.031),
                  (342.321,13.427,-.078),(349.041,15.246,-.26),(376.853,9.245,.076),
                  (373.499,57.385,.378),(384.025,58.886,-.313),(447.278,18.845,-.506),
                  (452.832,40.642,-.343),(315.75,55.124,-.513),(356.626,58.014,-.216)]:
        stall(x,z,a)
    for x,z,n,style in [
        (307.562,35.476,5,1),(312.147,36.383,4,2),(316.969,30.024,3,0),
        (322.677,14.742,6,2),(327.152,11.762,5,0),(336.494,12.159,5,1),
        (344.264,7.126,5,0),(349.154,10.832,6,2),(354.462,6.238,4,0),
        (359.452,18.176,5,1),(361.384,28.681,4,2),(369.511,20.868,6,0),
        (367.358,8.241,5,0),(371.859,11.933,6,1),(386.612,4.312,6,2),
        (343.324,11.413,4,0),(397.623,6.857,6,1),(417.612,15.492,5,0),
        (331.746,38.619,4,2),(355.679,44.679,6,2),(375.021,47.924,5,1),
        (359.168,51.534,5,0),(373.698,62.352,6,0),(379.929,59.612,7,2),
        (348.637,63.681,4,1),(341.603,62.661,5,2),(334.406,63.053,4,0),
        (322.912,61.703,5,1),(310.575,56.186,4,2),(404.603,53.768,6,2),
        (418.461,72.206,5,1),(430.621,58.731,6,0),(442.511,58.247,5,2),
        (450.477,63.963,4,0),(455.06,45.343,6,2),(412.33,73.416,4,1)]:
        group(x,z,n,1.229,style)
    # Street musicians lead the lion dancers.
    for i in range(3):
        x=363.874+1.837*i
        z=48.374+sin(i*2.117)
        personage(x,0,z,.124,1.015,red if i%2 else verd,pose=3)
        rod(x,.681,z+.519,.518,.379,verm)
        for y in (.674,1.196):rod(x,y,z+.519,.047,.414,pearl)
        for k in (-1,1):
            beam((x+.224*k,1.279,z+.339),(x+.145*k,1.248,z+.694),.029,cinn)
            beam((x+.174*k,1.111,z),(x+.268*k,1.096,z+.619),.031,gold)
    # Smaller lantern tables tucked against the festival stands.
    for x,z in [(310,58.313),(328.604,64.472),(352.777,66.31),(440.587,73.115),(451.524,73.346)]:
        box(x,.762,z,2.52,.129,.704,wood)
        for k in (-1,1):rod(x+k*.98,.012,z,.817,.071,cinn)
        for k in (-1,0,1):
            rod(x+.76*k,.887,z,.178,.174,cinn)
            bulb(x+.76*k,1.272,z,.269,.31,lantern,7)
            bulb(x+.76*k,1.598,z,.086,.104,gold,5)
