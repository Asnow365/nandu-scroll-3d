"""South capital, eastern approaches. Roadside enterprises, inns, and the first arrivals."""
from watercity import *
from ground import banks,road
from signs import sign

rng=random.Random(1573)
U=rng.uniform
P=rng.choice
red=0xb53524
larch=0x86472e
grey=0xa89d87
blue=0x3f7a84
ochre=0xc6975a
ink=0x302b2d
plaster=0xe8d3af
pores=0x43362b
linen=0xf4e5c9

def torch(x,y,z,style=0):
    beam((x,y,z),(x,y-.5,z),.023,wood)
    if style:
        box(x,y-.91,z,.6,.55,.6,0xf5d197)
        for dx in [-.3,.3]:
            for dz in [-.3,.3]:box(x+dx,y-.94,z+dz,.026,.59,.026,red)
        for h in (-.96,-.4):box(x,y+h,z,.65,.054,.65,red)
    else:
        bulb(x,y-.67,z,.276,.347,0xcb3921,8)
        for dt in [-.964,-.394]:beam((x,y+dt,z),(x,y+dt+.056,z),.17,gold,n=7)
    beam((x,y-.94,z),(x,y-1.184,z),.048,red,.075)

def top(x,y,z,sx,sz,h=1.4,straw=False):
    c=P([0xb99358,0xa57943]) if straw else P([0x505453,0x4a5156,0x555f60])
    for j in (-1,1):
        def corner(t,u):
            return (x+t*sx*.5,y+h*(1-u)**1.45+(.12+.25*u)*abs(t)**6,z+j*sz*.5*u)
        for i in range(12):
            a=i/6-1;b=a+1/6
            for k in range(3):
                p=k/3;q1=p+1/3
                q(corner(a,p),corner(b,p),corner(b,q1),corner(a,q1),tint(c,U(.93,1.09)))
            beam(corner(a,1),corner(b,1),.113,wood if straw else 0x323738)
        count=int(sx*3.5)
        for i in range(count+1):
            u=2*i/count-1
            p=corner(u,0)
            for k in range(3):
                r=corner(u,(k+1)/3)
                beam(p,r,.041 if straw else .05,tint(c,U(1.09,1.31)))
                p=r
    beam((x-sx/2,y+h+.15,z),(x+sx/2,y+h+.15,z),.144,tint(c,1.36))
    for i in (-1,1):
        beam((x+sx*i*.435,y+h+.15,z),(x+(sx*.5+.06)*i,y+h+.43,z),.151,c,.079)

def rail(a,b,z,y,c=red):
    for dy in [.11,.69,1.08]:
        box((a+b)/2,y+dy,z,b-a,.06,.087,c)
    n=max(1,int((b-a)*4))
    for i in range(n+1):
        x=a+i*(b-a)/n
        box(x,y,z,.049,1.19,.048,c)
        if i%6==0:
            box(x,y,z,.104,1.26,.104,c)
            bulb(x,y+1.3,z,.091,.086,ochre)

def gallery(x,z,w,d,upper=False,market=True,straw=False):
    # Open fronts. Inset shopkeeper's bay and galleries suspended on timber brackets.
    h=3.66 if not straw else 3.15
    zf=z+d/2
    zb=z-d/2
    box(x,0,z,w,.18,d,grey)
    box(x,.18,z,w-.1,.091,d-.09,0xc9b693)
    for i in [-1,1]:
        box(x+i*w*.5,.18,z-.71,.148,h-.13,d-1.42,plaster)
    box(x,.185,zb+.3,w-.088,h-.19,.6,plaster)
    n=round(w/4)
    for j in range(n):
        u=x-w/2+(j+.5)*w/n
        box(u,.86,zb+.626,w/n-.44,1.83,.12,pores)
        for k in range(6):box(u+(k-2.5)*w/(7*n),.86,zb+.709,.053,1.84,.049,larch)
        for k in (1.1,2.33):box(u,k,zb+.719,w/n-.44,.05,.065,larch)
    for t in range(1+upper):
        y=t*h
        if t:
            box(x,h,z-.45,w,3.66,d-.9,plaster)
            box(x,h-.06,z+.14,w+.56,.233,d+1.2,wood)
            box(x,h+.135,z+.14,w+.56,.08,d+1.2,clay)
            rail(x-w/2,x+w/2,zf+.68,h+.14)
            for j in range(n):
                u=x-w/2+(j+.5)*w/n
                f=zf-.855
                box(u,h+.46,f,w/n-.33,2.4,.14,pores)
                for m in range(13):
                    a=(m-6)*.29
                    for s in (-1,1):
                        lo=max(-1.15,-w/(2*n)+.2-a)
                        hi=min(1.15,w/(2*n)-.2-a)
                        if hi>lo:beam((u+a+lo,h+1.69+s*lo,f+.087),(u+a+hi,h+1.69+s*hi,f+.087),.021,red)
                if j!=n//2:
                    person(u+U(-.57,.57),h+.229,zf-.034,U(.88,1.07))
        for j in range(n+1):
            u=x-w/2+j*w/n
            box(u,y,zf,.18,h,.18,larch)
            box(u,y+.02,zf,.305,.29,.305,grey if not t else wood)
            for s in [-1,1]:
                beam((u,y+h-.81,zf),(u+s*.58,y+h-.19,zf),.081,larch)
            box(u,y+h-.22,zf+.24,.207,.135,1.31,wood)
        box(x,y+h-.265,zf,w+.54,.232,.257,larch)
        box(x,y+h-.07,zf,w+.66,.068,.291,gold if t else ochre)
    if upper:top(x,h+.02,zf+.18,w+1.25,2.09,.364)
    top(x,h*(1+upper),z,w+1.22,d+1.91,1.63,straw)
    for i in [-1,1]:
        tri((x+i*w/2,h*(1+upper)-.05,zb),(x+i*w/2,h*(1+upper)-.05,zf),(x+i*w/2,h*(1+upper)+1.66,z),plaster)
    if market:
        for s in [-1,1]:
            torch(x+(w*.5-1.18)*s,h-.19,zf+.58,upper)
            box(x+s*(w*.25+.47),.26,zf-1,w*.5-1.2,.785,1.02,wood)
            box(x+s*(w*.25+.47),1.05,zf-1,w*.5-1.13,.09,1.1,clay)
            for j in range(7):box(x+s*(w*.25+.47)+(j-3)*(w*.5-1.2)/7,.29,zf-.482,.039,.744,.038,larch)
            person(x+s*(w*.25+.26),.27,zf-2.22,1.08)
        for j in range(2):
            box(x,.055+j*.108,zf+.88-j*.446,2.23,.113,.45,grey)

def jar(x,y,z,sz=1,c=0x93a79b):
    r=sz*.264
    bulb(x,y+r,z,r,r*1.183,c,7)
    beam((x,y+r*1.58,z),(x,y+r*2.28,z),r*.53,c,r*.45,7)
    bulb(x,y+r*2.27,z,r*.51,r*.16,wood,7)

def bowl(x,y,z,s=.20):
    beam((x,y,z),(x,y+.66*s,z),s*.56,linen,s,9)
    beam((x,y+.45*s,z),(x,y+.54*s,z),s*.88,blue,s*.945,9)
    bulb(x,y+.61*s,z,s,.11*s,ivory,9)

def pennant(x,z,l=1):
    beam((x,0,z),(x,8.1,z),.069,wood)
    beam((x,7.95,z),(x+l,7.95,z),.054,gold)
    bulb(x,8.18,z,.13,.19,gold)
    for i in range(14):
        def edge(k,t):
            b=t/14
            return x+l*(.092+k*(.90-.84*b)+1.17*b*b),7.95-5.64*b,z+.17*sin(5*b)+.14*k+.17*b
        q(edge(0,i),edge(1,i),edge(1,i+1),edge(0,i+1),linen)
        beam(edge(1,i),edge(1,i+1),.017,0xba8670)

def lane(path,w):
    for p,n in zip(path,path[1:]):
        a,b=p
        c,d=n
        t=atan2(d-b,c-a)
        h=w/2
        def ground(x,z,l):return x-l*sin(t)*h,.068,z+l*cos(t)*h
        q(ground(a,b,-1),ground(a,b,1),ground(c,d,1),ground(c,d,-1),0xc7a779)
        for k in (-1,1):
            beam(ground(a,b,k),ground(c,d,k),.084,0xdbc39b)
        for s in range(int(math.hypot(c-a,d-b)*1.2)):
            g=U(0,1)
            u=a+g*(c-a)+U(-1,1)
            v=b+g*(d-b)+U(-1,1)
            tri((u,.082,v),(u+.31,.082,v-.024),(u+.45,.082,v+.056),0xa0845c)

def wheel(x,y,z,r):
    def p(i):return x+r*cos(i*pi/8),y+r*sin(i*pi/8),z
    for i in range(16):
        beam(p(i),p(i+1),.066,wood)
        if not i%2:beam((x,y,z),p(i),.032,larch)
    beam((x,y,z-.17),(x,y,z+.17),.114,0x966135, n=7)

def umbrella(x,z,c,y,r):
    beam((x,y-1.57,z),(x,y+.35,z),.039,wood)
    bulb(x,y+.42,z,.114,.14,gold)
    for j in range(14):
        a=x,y+.32,z
        def e(i):return x+r*cos(i*pi/7),y,z+r*sin(i*pi/7)
        f,g=e(j),e(j+1)
        tri(a,f,g,tint(c,.967 if j%2 else 1.06))
        beam(a,f,.018,ochre)
        q(f,g,(g[0],y-.17,g[2]),(f[0],y-.17,f[2]),tint(c,.79))
        beam(f,(f[0],y-.268,f[2]),.022,gold)

def street():
    lane([(472,54),(476,22),(475,15),(473,-7)],5.1)
    lane([(475,16),(484,21),(509,25),(533,27),(553,39),(571,43)],4.3)
    lane([(484,20),(484,27),(480,37),(479,51)],3.18)
    for i in range(10):
        person(461+i*1.058+U(-.1,.1),0,21.5+U(-1.9,2),U(.86,1.08))
    for i in range(6):
        person(473+U(2,4),.08,12.5+1.09*i,U(.91,1.14),P([0xb94528,blue,0xa3875a,ochre]))
    for x,z,w,d,u in [(466.7,40.7,12,8,False),(496.6,41.78,23,11,False),(516.54,44,14,10,False),
                      (495.4,10.6,15.6,10,True),(512.1,12.7,15.3,10,True),(486,75.2,14,7,False),
                      (502.7,75.2,16,6.9,False),(566,69,15,8,False),(549,68.5,15,7,False)]:
        gallery(x,z,w,d,u)
    for x,z,w,d in [(467.1,29.3,11.6,7.8),(494,30.7,15.4,7.85),(513.3,34.5,14,5.91),(524.23,20,5.8,5.4),(534,14,9,7)]:
        house(x,z,w,d,1)
    for x,z,t in [(462,45.8,'漆器'),(466,46.23,'網巾'),(470,45.9,'梳篦老舖'),(478,28,'上細官醋'),(481.7,40,'各樣鐵器'),(487,47.67,'張樓'),
                  (462.5,69,'調和布店'),(479.4,70,'調和布店'),(491,70.8,'錢莊'),(506,70.6,'銀庫'),(550.35,63,'雜貨'),(560.21,63.93,'福廣海味'),(570,62.09,'金銀店')]:
        sign(x,.004,z,t,h=4.38 if len(t)<4 else 5.42,w=.93)
    for x in [487.47,500.32]:pennant(x,18)
    for x in [487.3,494.1,501.82,506.6,517.33]:
        person(x,.07,20.7+U(0,1.72),U(.84,1.074))
    for x,z in [(466,43.6),(462.21,43.67),(484,74),(507.56,78.4),(569,71.84),(544.42,71.03)]:
        for j in range(5):
            jar(x+.51*j,1.14,z,U(.61,.95),P([0x639597,0x43728c,0xa6744a,0xb55e36]))
    # The front of Zhang Lou has red rails, hanging butcher's wares and stacked bowls.
    for x in [490.6,503.54]:
        rail(x-4.91,x+4.12,48.84,.066)
        box(x,.24,47.9,7.73,.61,.66,larch)
        for i in range(10):
            for j in range(1+(i%4)):bowl(x-2.76+.53*i,.86+.11*j,47.91)
        torch(x,3.5,48.44,True)
        beam((x,0,48.01),(x,3.68,48.01),.073,wood)
        beam((x,3.48,48.01),(x,3.48,48.62),.064,wood)
    for j in range(5):
        u=501.4+j*1.082
        beam((u,3.395,47.24),(u,2.82,47.24),.023,wood)
        bulb(u,2.48,47.24,.222,.51,P([0xc47649,0xb05031,0xc7a581,linen]))
    for j,c in enumerate([0x6c8b67,0xb95744,0x58828b]):
        u=511.17+4.39*j
        box(u,2.55,49.19,2.19,.42,.067,c)
        box(u,1.68,49.17,1.23,1.27,.089,c)
        beam((u-.43,2.91,49.24),(u+.33,2.04,49.24),.043,linen)
        box(u,1.99,49.25,1.27,.113,.036,ochre)
        box(u,3.02,49.21,.048,.423,.055,wood)
    bx=516.53
    for i in range(12):
        a=bx-7.46+1.24*i
        b=a+1.24
        c=tint(blue,U(.89,1.073))
        q((a,3.382,49.6),(b,3.382,49.6),(b,3.04,50.714),(a,3.04,50.714),c)
        q((a,3.04,50.714),(b,3.04,50.714),(b,2.71,50.714),(a,2.71,50.714),c)
        tri((a,2.71,50.714),(b,2.71,50.714),((a+b)/2,2.51,50.714),c)
    for i in range(6):
        x=477+.49*(i-3)
        beam((x,.83,40),(x,1.62,40),.041,larch)
        jar(x,.91,40.57,.9)
    for z in [39.8,41.2]:wheel(477,.664,z,.63)
    box(477,.71,40.5,3.3,.221,1.45,wood)
    umbrella(476.63,40.42,blue,2.7,1.89)
    person(478.34,0,42.11,1.11)
    for i in range(12):person(461.37+1.25*i,.054,48+U(-.81,2.03),U(.87,1.08))
    for i in range(14):
        x=462.38+3.69*i
        person(x,.075,road(x)+U(-4.81,4.97),U(.88,1.11))
    for i in range(9):person(487.6+i*4.2,.034,50+U(-.11,1.95),U(.94,1.07))

def beast(x,z,a,kind='donkey',c=0x504139):
    space(x,z,a)
    ishorse=kind=='horse'
    long=kind in ('horse','donkey')
    wool=kind=='sheep'
    s={'horse':1.39,'donkey':1.06,'sheep':.765,'pig':.69}[kind]
    dark=tint(c,.68)
    def p(u,v,w0=0):
        return (u*s,v*s+.043,w0*s)
    def joint(b,e,d,col,d1):beam(p(*b),p(*e),s*d,col,s*d1,6)
    # Spine, haunches and chest
    joint((-.45,.91),(.42,.91),.301,c,.323)
    for u in (-.48,.48):
        bulb(*p(u,.9),.336*s,.36*s,c,7)
        for k in (-1,1):
            m=.18*k*P([1,-1]);g=.182*k
            joint((u,.96,g),(u+.09*m,.53,g),.137,c,.063)
            joint((u+.09*m,.53,g),(u+m,.09,g),.058,dark,.047)
            joint((u+m,.12,g),(u+m-.016,.026,g),.055,ink,.076)
    if long:
        h=1.62 if ishorse else 1.37
        joint((-.46,1.06),(-.86,h),.237,c,.152)
        joint((-.86,h),(-1.153,h-.28),.194,c,.104)
        joint((-.35,1.21),(-.776,h+.128),.083,ink,.061)
        bulb(*p(-1.16,h-.282),.119*s,.125*s,dark,6)
        for k in (-1,1):
            joint((-.856,h+.066,k*.06),(-.754,h+(.273 if ishorse else .412),k*.15),.079,c,.009)
            bulb(*p(-.99,h-.025,k*.141),.026*s,.024*s,0x181219,5)
            joint((-1.16,h-.214,k*.103),(-.07,1.43,k*.22),.013,wood,.009)
        joint((.745,.97),(.954,.65),.076,ink,.071)
        joint((.954,.65),(1.22,.375),.093,ink,.031)
        if ishorse:
            joint((-.4,1.199),(.39,1.199),.23,red,.22)
            for k in [-1,1]:
                box(.031*s,.765*s,k*.356*s,.68*s,.466*s,.042,0x76a996)
                box(.031*s,.744*s,k*.356*s,.69*s,.024,.053,gold)
                joint((0,1.393,.139*k),(-.193,1.112,.372*k),.13,0x94703f,.093)
                joint((-.193,1.112,.372*k),(-.114,.824,.39*k),.095,0x94703f,.079)
                bulb(*p(-.166,.819,.39*k),.131*s,.061*s,ink,5,rz=.62)
                joint((0,1.96,.137*k),(-.258,1.731,.253*k),.109,0x916339,.122)
                joint((-.258,1.731,.253*k),(-.437,1.59,.133*k),.113,0xa97846,.096)
                joint((-.438,1.591,.131*k),(-1.16,h-.214,k*.103),.014,wood,.012)
            joint((.012,1.313),(-.054,1.969),.243,0x9a673d,.215)
            bulb(*p(-.091,2.102),.146*s,.195*s,0xc08359)
            bulb(*p(-.067,2.242),.164*s,.084*s,ink)
            bulb(*p(-.029,2.329),.077*s,.08*s,ink)
    else:
        joint((-.584,.976),(-.852,.837),.216,dark,.155)
        joint((-.877,.874),(-1.073,.754),.144,dark,.092)
        for k in (-1,1):
            joint((-.84,.922,k*.073),(-.783,1.046,k*.217),.071,c,.024)
        if wool:
            for j in range(14):
                u=U(-.55,.55);k=U(0,pi)
                bulb(*p(u,.937+.233*sin(k),.224*cos(k)),.189*s,.163*s,tint(c,U(.92,1.12)),6)
    space()

def fence(a,b,u,v):
    for h in [.39,.89]:
        beam((a,h,b),(u,h,v),.061,0x815839)
    n=max(1,round(math.hypot(u-a,v-b)/.61))
    for j in range(n+1):
        t=j/n
        x=a+(u-a)*t
        z=b+(v-b)*t
        beam((x,.015,z),(x,U(1.05,1.45),z),.064,wood,.049,5)

def trough(x,z,width):
    for i in [-1,1]:
        box(x,.48,z+.443*i,width,.227,.08,larch)
        box(x+(width-.08)*.5*i,.48,z,.08,.227,.91,larch)
        for k in [-1,1]:box(x+i*(width*.5-.23),0,z+.316*k,.117,.513,.11,wood)
    box(x,.447,z,width,.117,.86,ochre)
    for i in range(42):
        u=x+U(.14-width*.5,width*.5-.14);v=z+U(-.32,.32)
        bulb(u,.567,v,.07,.043,P([0xdbb763,0xc6a667,0xbc8755]),4)

def yard():
    for x,z,w,d in [(465.8,-2.4,10,6.9),(482.65,-11.47,12.4,7.72),(496.88,-5.06,10.15,5.5)]:
        gallery(x,z,w,d,False,False,True)
    for x,z,t in [(470.05,1.32,'驢行'),(487.2,-7.32,'豬行'),(493.98,-1.81,'羊行')]:sign(x,.004,z,t,h=3.42,w=.91)
    for x,z,a in [(462.37,5.23,-1.82),(464.94,5.37,-1.56),(467.07,5.69,-1.78),(468,10.31,1.41)]:
        beast(x,z,a,c=P([0x5a4f47,0x443933,0x634735]))
    trough(465.55,7.85,6.95)
    trough(481.66,-2.21,3.91)
    trough(496.21,.12,4.78)
    for x0,x1,z0,z1,kind in [(476.42,488.99,-8.13,2.75,'pig'),(490.23,503.88,-1.78,5.41,'sheep')]:
        for x in (x0,x1):fence(x,z0,x,z1)
        fence(x0,z1,x1-2.2,z1)
        for j in range(9):
            x=x0+1.36+(j%4)*2.77
            z=z0+1.38+(j//4)*3.13
            if kind=="sheep":z-=.16+.65*(j==8)
            if kind=="pig" and j==8:z-=.32
            if kind=="sheep" and j<4:z-=.41
            beast(x,z,U(-1.28,1.83),kind,P([0x403936,0x524138,0x69524a]) if kind=='pig' else P([0xeee0bc,0xd1b098,0xe7c690]))
    for i in range(8):
        x=462+3.15*i
        person(x,.047,13.01+U(-.89,1.31),U(.89,1.11))
    for i in range(3):
        x=466.72+2.67*i
        z=-9.06
        for n in range(12):
            a=n*pi/6
            beam((x+cos(a)*.856,.05,z+sin(a)*.856),(x+cos(a+.89)*.399,.942,z+sin(a+.89)*.399),.022,wood)
            beam((x+cos(a)*.856,.05,z+sin(a)*.856),(x+cos(a-.89)*.399,.942,z+sin(a-.89)*.399),.022,wood)
        for j in range(6):
            bulb(x+U(-.4,.4),.32,z+U(-.37,.37),.219,.23,ochre)
        person(x,.05,z+1.36)
    lane([(471,banks(471)[1]+1.33),(473,-7)],3.34)
    lane([(516,banks(516)[1]+2.77),(520,1.12),(525,11.88),(529.19,18),(528.81,26)],3.59)
    lane([(585,banks(585)[1]+2.61),(581,-8),(577,13),(572,28.93),(566,41)],3.36)

def procession():
    # Raised black sedan under a pitched canopy. The two poles rest on the carriers' shoulders.
    x=575
    z=road(x)-2.1
    space(x,z,-.197)
    matte=0x302b29
    for k in (-1,1):
        beam((-4.74,1.378,k*.776),(4.74,1.378,k*.776),.058,matte,.069,7)
        for j in (-1,1):
            u=k*(3.13+(.679 if k*j<0 else 0))
            person(u,.05,j*1.027,1.163,P([0x577a7d,0x52858b,0xba8143,0x448476]))
        for u in [-1.02,1.02]:
            box(u,.53,.756*k,.084,2.1,.086,matte)
            box(u,1.882,.755*k,.09,.028,.092,gold)
        box(0,.57,.756*k,1.995,.77,.051,matte)
        box(0,1.274,.756*k,2.13,.037,.078,ochre)
        box(0,.627,.756*k,2.019,.051,.083,larch)
        for j in range(10):
            a=-1+j*.2
            box(a,.75,k*.789,.027,.401,.025,larch)
    box(0,.51,0,2.09,.129,1.63,ink)
    box(.993,.63,0,.09,1.992,1.48,matte)
    box(.21,.619,0,.91,.132,1.14,larch)
    person(-.074,.755,0,1.122,0xbb3326)
    box(0,2.43,0,2.41,.12,1.85,matte)
    for k in range(4):
        def e(j,t):
            a=(1,-1,-1,1)[j%4]
            b=(1,1,-1,-1)[j%4]
            return a*t*1.31,3.17-.96*t+.456*t**3,b*t*1.112
        for i in range(1,7):
            m=i/6;n=(i-1)/6
            q(e(k,n),e(k+1,n),e(k+1,m),e(k,m),0x373936)
            beam(e(k,n),e(k,m),.033,0x7f694a)
        p=e(k,1)
        beam(p,(p[0],p[1]-.47,p[2]),.025,red)
        bulb(*p,.069,.081,gold)
    bulb(0,3.29,0,.134,.163,gold)
    person(-6.82,.047,1.01,1.15,0x916437)
    umbrella(-6.92,.79,red,2.524,1.712)
    person(-5.24,.043,-.9,1.053,0x607f7a)
    space()
    beast(595,road(595)+2.76,.218,'horse',0xe7dfcf)
    for x in [544.5,546.24]:
        z=road(x)-1.97
        person(x,.05,z,1.05,blue)
        beam((x-.29,1.01,z+.262),(x+1.7,3.41,z-.11),.032,red)
        tri((x+1.7,3.41,z-.11),(x+1.27,2.86,z-.01),(x+2.66,3.57,z+.21),red)
    person(552,.047,road(552)+2.34,.99,linen)
    umbrella(551.72,road(552)+2.32,linen,2.33,1.11)

def mill():
    x=550;z=27
    top(x,4.38,z,15.83,8.32,1.41,True)
    for k in [-1,1]:
        for j in [-1,1]:
            beam((x+7.39*j,.016,z+3.41*k),(x+7.39*j,4.39,z+3.41*k),.151,larch,.135,6)
        box(x,4.17,z+3.41*k,15.36,.221,.209,larch)
    box(x,.04,z-3.29,14.61,4.09,.25,plaster)
    box(x,.031,z,14.88,.17,6.91,0xb69367)
    for k in range(2):
        u=x+4.53*k-3.12
        for h in [.21,.41,.62]:
            beam((u,h,z),(u,h+.2,z),1.064,0xb1a68b,1.11,16)
        bulb(u,.806,z,.841,.27,0xeedbb0,10)
        for i in range(18):
            a=U(0,2*pi);r=U(.41,.894)
            bulb(u+cos(a)*r,.92,z+r*sin(a),.058,.051,linen,4)
        if k==0:
            beam((u,.89,z),(u,3.76,z-.42),.106,larch)
            person(u,.229,z-1.31,1.17,blue)
        else:
            tri((u-.91,1.41,z+.25),(u+.91,1.41,z+.25),(u,1.01,z-.38),ochre)
            person(u,.211,z-1.16,1.084,ochre)
        torch(u,4.18,z+3.54)
    for j in range(4):
        u=x+5.046;v=z+2.38-j*1.49
        beam((u,.21,v),(u,1.42,v),.61,0xa57742,.71,9)
        for y in [.33,.74,1.22]:beam((u,y,v),(u,y+.047,v),.63+.09*(y-.2),wood,n=9)
        bulb(u,1.393,v,.73,.331,0xe7c384,8)
        for n in range(10):
            a=n*pi/5
            beam((u+.61*cos(a),.22,v+.61*sin(a)),(u+.71*cos(a),1.38,v+.71*sin(a)),.023,larch)
    for i in range(2):house(549.4+13.89*i,12.14,11.1,6.51,1)
    for i in range(2):house(584.2+7.46*i,6.19-6.26*i,9.28,5.01,1)

def orchard(x,z,k,kind='pine'):
    """Clusters along individual branches, with pendant leaves along willows."""
    def p(u,h,v):return (x+k*u,h*k,z+k*v)
    base=0x584334
    c=P([0x4b6547,0x466151,0x536442]) if kind=='pine' else P([0x7d8a45,0x758454,0x657849])
    if kind=='peach':c=P([0xedb29f,0xf9d8c1,0xe59c94,0xdea7a3])
    fork=p(U(-.48,.49),1.9,U(-.27,.27))
    beam(p(0,0,0),fork,.217*k,base,.124*k,7)
    for i in range(5):
        theta=1.92+i*2.41
        r=k*U(.42,.94)
        beam(p(0,.378,0),(x+r*cos(theta),.019,z+r*sin(theta)),.12*k,base,.023*k,5)
    for i in range(8):
        t=2.4*i
        r=U(1.29,2.55)*(1-i*.1)
        y=U(2.81,3.41)+i*.3
        u=r*cos(t);v=r*sin(t)
        joint=p(.63*u,y*.79,.63*v)
        beam(fork,joint,.125*k,base,.071*k,5)
        beam(joint,p(u,y,v),.08*k,base,.043*k,5)
        for j in range(3):
            a=t+U(-.31,.31)+j*2.01
            b=U(.4,1.12)
            ma=u+b*cos(a)
            mb=v+b*sin(a)
            my=y+U(.139,.976)
            cen=p(ma,my,mb)
            beam(p(u,y,v),cen,.046*k,base,.016*k)
            shade=tint(c,U(.78,1.17))
            if kind=='peach':
                bulb(*cen,.531*k,.314*k,shade,6,4)
                for j2 in range(12):
                    dx=U(-.67,.67);dy=U(-.48,.46);dz=U(-.65,.69)
                    e=p(ma+dx,my+dy,mb+dz)
                    if j2%4==0:beam(cen,e,.018*k,base,.011*k)
                    hue=P([0xffe9d9,0xe98e84,0xe1a393,0xfac5c0,0xf3d1b5])
                    bulb(*e,.138*k,.112*k,hue,4,4)
            elif kind=='willow':
                bulb(*cen,.985*k,.828*k,shade,6,4)
                for n in range(6):
                    ang=n*1.047+t
                    dx=cos(ang)*.82;dz=sin(ang)*.82
                    drop=U(1.26,2.49)
                    def tassel(f):
                        return p(ma+dx*(.679+.473*sin(2.7*f))+.136*f,my-drop*f+.196,mb+dz*(.671+.59*sin(2.73*f)))
                    for m in range(5):
                        a0=tassel(m/5);b0=tassel((m+1)/5)
                        tri(a0,b0,(a0[0]+.136*k,a0[1]-.131*k,a0[2]-.047*k),tint(shade,U(.94,1.45)),4)
                        tri(a0,b0,(b0[0]-.084*k,b0[1]+.29*k,b0[2]+.09*k),tint(shade,U(.76,1.17)),4)
            else:
                bulb(*cen,1.03*k,.67*k,shade,6,4)
                for n in range(4):
                    a0=n*1.58+U(-.25,.25)
                    x0,z0=ma+.73*cos(a0),mb+.73*sin(a0)
                    bulb(*p(x0,my+U(-.25,.37),z0),U(.52,.78)*k,U(.35,.68)*k,tint(shade,U(.78,1.26)),5,4)

def field(x0,x1,start,end,col,rows=6,grain=6):
    """A band of raised furrows, responding to bends in the road and the river."""
    dx=(x1-x0)/8
    def patch(i,j,y=.046):
        u=x0+dx*i
        return u,y,start(u)+(end(u)-start(u))*j/rows
    for j in range(rows):
        shade=tint(col,U(.91,1.08))
        for i in range(8):
            q(patch(i,j),patch(i+1,j),patch(i+1,j+1),patch(i,j+1),tint(shade,U(.987,1.023)),1)
            for k in [0,.48]:
                q(patch(i,j+k+.011,.056),patch(i+1,j+k+.011,.056),
                  patch(i+1,j+k+.063,.056),patch(i,j+k+.063,.056),tint(shade,1.142))
            if i==0 or i==7:
                p=0 if not i else 8
                s=.14 if not i else -.14
                q(patch(p,j,.08),patch(p+s,j,.08),patch(p+s,j+1,.08),patch(p,j+1,.08),0xc2a26c)
            for n in range(grain):
                f=U(.03,.96);l=j+P([.25,.74])+U(-.06,.06)
                x,y,z=patch(i+f,l)
                h=U(.169,.46)
                for k in range(3):
                    sx=U(-.25,.29);sz=U(-.18,.22)
                    tri((x,.058,z),(x+.073,.046,z+.064),(x+sx,h+U(-.051,.043),z+sz),tint(shade,U(.67,1.31)),4)
    for b in [0,rows]:
        for i in range(8):
            beam(patch(i,b,.046),patch(i+1,b,.046),.15,0xb49a69)

def shrubs(x,z,r,n=8):
    for i in range(n):
        theta=U(0,2*pi);rq=r*U(.216,.87)
        u=x+rq*cos(theta);v=z+rq*sin(theta)
        h=r*U(.19,.473)
        b=P([0x778544,0x5c6b4b,0x748353,0x636846])
        bulb(u,h*.547,v,h,h*.838,b,5,4)
        for k in range(9):
            a=U(-.56,.56)*h;d=U(-.52,.52)*h
            tri((u+a,.02,v+d),(u+a+.108,.052,v+d+.095),(u+a*2.31,h*U(.89,1.883),v+d*2.26),tint(b,U(.83,1.38)),4)

def groves():
    for x,z,s in [(530.4,46.6,1.56),(536.3,41.1,1.49),(539.07,42.97,1.19),(567.51,24.19,1.76),
                  (571.3,20,1.607),(565.7,17.91,1.54),(633,-9.84,1.2),(628,-11.5,.977),(504.59,-4.09,.877)]:
        orchard(x,z,s)
    for x,z,s in [(521.03,72.5,1.63),(528.42,70.61,1.34),(546.27,5.29,1.39),
                  (554.38,3.89,1.78),(559.77,2.41,1.63),(566.01,.56,1.61),(560.11,-.38,1.48)]:
        orchard(x,z,s,'willow')
    for x,z,s in [(529.18,19.49,1.06),(534.26,19.46,1.154),(540.19,19.47,.98),(595.87,10.94,.961),
                  (600.11,9.76,1.24),(605.29,4.09,.831),(488.76,25.26,.738),(499.22,26.06,.693),(519.77,76.3,1.103)]:
        orchard(x,z,s,'peach')
    for x,z,r in [(485.73,21.28,1.61),(532.62,45.4,2.26),(533.46,47.91,2.49),(534.58,35.73,1.81),
                  (566.92,24.47,1.74),(558.54,1.59,1.43),(555.42,8.32,1.69),(595.5,11.9,1.93),
                  (592.53,14.64,1.51),(628.81,-10,1.93),(607.74,-17.43,1.72),(614.69,-18.59,2.13),(631.11,-17.91,1.49),
                  (622.47,-12.64,1.31),(520.71,75.74,1.63),(510.47,24.12,1.51),(464.11,35.46,1.31)]:
        shrubs(x,z,r)

def farmland():
    def edge(x):return banks(x)[1]+1.42
    def near(x):return road(x)-7.36
    def far(x):return road(x)+7.47
    def diagonal(x):return 11.38-(x-596)*.544
    for a,b,c in [(598,613,0x909553),(613.66,626,0x9a9a56),(626.72,639.73,0x989752)]:
        field(a,b,edge,diagonal,c,8,15)
        field(a,b,lambda x:diagonal(x)+.64,lambda x:near(x)-8.96,tint(c,.86),8,13)
        field(a,b,lambda x:near(x)-8.31,near,0xb2a15d,5,12)
    field(579.01,597.63,lambda x:14.85+.191*sin(x),near,0xb99f66,7,11)
    field(586.53,597.19,edge,lambda x:-5.97,0xa48e4d,5,8)
    for a,b,c in [(582.94,599.61,0xb8a360),(600.27,619.17,0xb7a261),(619.79,639.49,0xb6a566)]:
        field(a,b,far,lambda x:79.75,c,7,10)
    field(526.73,537.26,lambda x:67+.31*sin(.12*x),lambda x:79.67,0xa29d52,6,9)
    field(527.19,539.12,lambda x:edge(x)+.72,lambda x:8.99,0xb09c6b,4,7)
    field(526.97,538.6,lambda x:32.23,lambda x:36.49,0x9b9c59,4,7)

def build():
    rng.seed(1573)
    space()
    street()
    yard()
    mill()
    procession()
    groves()
    farmland()
    details()
    space()

def lapdog(x,z):
    space(x,z,-.07)
    black=0x35322d
    beam((-.29,.424,0),(.27,.407,0),.166,black,.131,7)
    for k in [-1,1]:
        for j in [-1,1]:
            beam((k*.211,.384,j*.081),(k*.243,.087,j*.086),.053,black,.039,5)
            bulb(k*.245,.083,j*.087,.068,.046,linen)
    bulb(-.344,.605,0,.164,.154,black)
    beam((-.38,.59,0),(-.57,.532,0),.112,linen,.052)
    for k in [-1,1]:
        bulb(-.416,.656,k*.114,.031,.034,ochre)
        bulb(-.311,.673,k*.122,.083,.126,black)
    for i in range(9):
        def tail(t):
            t*=.46
            return .334+.133*sin(t),.556-.149*cos(t),0
        beam(tail(i),tail(i+1),.036,black)
    space()

def bamboo(x,z,r):
    for i in range(8):
        a=i*2.399
        u=x+r*cos(a)*.62;v=z+r*sin(a)*.62
        h=U(4.13,6.89)
        for j in range(8):
            def p(k):
                return u+.071*k*cos(a),k/8*h,v+.07*k*sin(a)
            c=P([0x657342,0x668050,0x546446])
            beam(p(j),p(j+1),.055,c,.045)
            if j>3:
                b=a+U(-1.47,1.47)
                base=p(j)
                for d in [-1,1]:
                    w0=b+.49*d
                    tip=base[0]+cos(w0)*1.201,base[1]+.51,base[2]+sin(w0)*1.201
                    beam(base,tip,.026,c,.009)
                    for l in range(9):
                        a0=w0+(l%2-.5)*U(.87,1.99)
                        u0=tip[0]-.051*l*cos(w0);v0=tip[2]-.051*l*sin(w0)
                        tri((u0,tip[1],v0),(u0+.098,tip[1]+.149,v0+.17),
                            (u0+.739*cos(a0),tip[1]-U(.15,.84),v0+.739*sin(a0)),tint(c,U(.7,1.37)),4)

def details():
    lapdog(492.46,49.86)
    # Ornamented turquoise lane lintel between the comb shop and the food stalls.
    for i in [-1,1]:
        x=478.39+i*3.66
        box(x,.048,33.17,.562,.448,.555,grey)
        beam((x,.38,33.17),(x,5.647,33.17),.147,wood,n=6)
        for y in [.589,3.91,4.03,5.17,5.25]:
            beam((x,y,33.17),(x,y+.064,33.17),.171,gold,n=6)
        box(x,5.35,33.17,.478,.19,2.038,wood)
        beam((x,3.091,33.17),(x-1.36*i,4.41,33.17),.114,larch)
        torch(x-.58*i,4.315,33.17)
    box(478.39,4.305,33.17,7.97,.252,.277,wood)
    box(478.39,4.578,33.17,7.319,.895,.214,0x537c6a)
    box(478.39,4.689,33.297,6.412,.594,.06,0xffe6be)
    for j in range(10):
        u=475.38+.646*j
        q((u,4.806,33.343),(u+.19,4.984,33.343),(u,5.178,33.343),(u-.19,4.984,33.343),blue)
    top(478.39,5.51,33.17,8.61,2.86,1.11)
    # A travelling sugar seller's stove, covered stand, kettles and little stacked dishes.
    x=469.51;z=51.17
    for j in range(3):
        beam((x,.066+.331*j,z),(x,.393+.331*j,z),.677,red,.657,10)
        beam((x,.362+.331*j,z),(x,.397+.331*j,z),.691,larch,.691,10)
    beam((x,1.049,z),(x,1.172,z),.686,ochre,.92,10)
    for i in range(12):
        t=i*pi/6
        u=x+cos(t)*.598;v=z+sin(t)*.598
        for j in range(2):bowl(u,1.199+.092*j,v,.141)
    umbrella(x,z,blue,2.766,1.197)
    person(x-1.06,.048,z-.036,1.06,ochre)
    # Bamboo beside the clothier and willow bank. Rough carts outside the animal market.
    for x,z,k in [(506.14,29.03,1.13),(523.9,37.06,.894),(572.91,6.01,1.1),(542.66,8.61,.85),(541.47,72.24,.79)]:
        bamboo(x,z,k)
    for x,z in [(506.31,.653),(533.14,29.61),(559.91,36.2)]:
        for k in [-1,1]:
            wheel(x,.74,z+.965*k,.71)
            beam((x-1.11,.668,z+.623*k),(x+3.46,.91,z+.623*k),.057,wood)
            box(x,.91,z+.787*k,3.019,.416,.081,larch)
        box(x,.737,z,3.04,.178,1.59,wood)
        for j in range(6):
            u=x+(j//2-1)*.866;v=z+.367*(2*(j%2)-1)
            bulb(u,1.164,v,.47,.388,0xcca571,6)
            beam((u,1.464,v),(u,1.653,v),.076,ochre,.148)
    # More pedestrians crowd the transition from the open road into the shops.
    for i in range(5):
        for j in range(4):
            x=460.67+i*1.437+U(-.19,.19)
            z=64.21+j*1.09+U(-.124,.143)
            person(x,.059,z,U(.831,1.121))
    for x,z in [(472.7,-13.86),(470.2,-13.91),(516.58,-.37),(517.78,.03),(583.47,-13.84),(582.67,-12.86)]:
        person(x,.077,z,1.025)
    for i in range(9):
        x=473+i*1.131;z=67.39+U(-.571,.437)
        person(x,.059,z,U(.854,1.12))
    # The long board under the butcher's windows is filled with platters and pork cuts.
    for j in range(7):
        x=487.89+j*.948
        beam((x,1.411,44),(x,1.83,44.3),.351,0x986244,.386,9)
        beam((x,1.45,44.06),(x,1.876,44.32),.241,0xbe8751,.304,9)
    for i in range(3):
        box(491,1.281+i*.112,43.96,7.95,.132,1.112,wood)
    for j in range(11):
        jar(511.39+j*.678,3.9,18.05,.752 if j%2 else .931,0xa59572)
    for x,z in [(519.1,4.69),(538.86,24.63),(575.1,9.64),(565.72,54.76),(517.09,68.49),(588.79,32.31),
                (575.99,66.51),(529.91,52.62),(474.12,75.89),(630.67,41.37),(606.89,36.29),(521.51,23.79)]:
        shrubs(x,z,1.083,5)
