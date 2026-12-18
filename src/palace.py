"""Western palace precinct. The ground plane lies beneath all raised courts."""
from watercity import *

red=0xab3326
ox=0x71241e
jade=0x167669
peacock=0x135c7a
blue=0x1d4459
brass=0xdeab55
stone=0xe2d7be
basecol=0xb7a98e
pair=(-1,1)


def crown(x,y,z,s):
    beam((x,y,z),(x,y+1.49*s,z),.108*s,brass,.025*s,7)
    for i,(dy,r,h) in enumerate(((0,.35,.14),(.22,.26,.19),(.49,.32,.26),(.82,.2,.12),(1.12,.14,.24))):
        bulb(x,y+dy*s,z,r*s,h*s,(brass,0xb3702e,0xdfb05e)[i%3],8)


def lantern(x,y,z):
    beam((x,y,z),(x,y-.5,z),.028,ox)
    bulb(x,y-.82,z,.31,.42,0xcb3921,8)
    for v in (-.51,-1.13):bulb(x,y+v,z,.189,.059,brass,7)
    beam((x,y-1.13,z),(x,y-1.45,z),.03,red,.08)


def roof4(wd,dp,b,rise,col,level=0,cut=1.):
    """Four sloping planes with swept corners and glazed tile channels."""
    a=wd*.5;d=dp*.5
    hip=min(.89*d,.85*a)
    n=(5,4,3)[level]
    high=tint(col,1.32)
    def dot(k,t,v,dy=0):
        u=(a if k==0 else d)*(1-v)+(a-hip if k==0 else 0)*v
        yaw=t*u
        offs=(d*(1-v) if k==0 else a-hip*v)
        h=b+rise*v**1.66+abs(t)**6*(1-v)*min(.83,d*.126)+dy
        return (yaw,h,s*offs) if not k else (s*offs,h,yaw)
    for s in pair:
        for k in (0,1):
            count=int((a if k==0 else d)*(5.,3.6,2.2)[level])+1
            for j in range(count):
                t=2*j/count-1;u=t+2/count
                c=tint(col,1+.026*(j%3))
                for i in range(n):
                    lo=i*cut/n;hi=(i+1)*cut/n
                    A=dot(k,t,lo);B=dot(k,u,lo);E=dot(k,t,hi);F=dot(k,u,hi)
                    if k and hi==1:tri(A,B,E,c)
                    else:q(A,B,F,E,c)
                    if level<2:
                        v=t+.49/count
                        G=dot(k,v,lo,.051)
                        H=dot(k,v,hi,.051*(1-hi*k))
                        if k and hi==1:tri(A,G,E,high)
                        else:q(A,G,H,E,high)
                        if k and hi==1:tri(G,dot(k,t+.83/count,lo),E,col)
                        else:q(G,dot(k,t+.83/count,lo),dot(k,t+.83/count,hi),H,col)
                    if i==0:
                        q(A,B,dot(k,u,0,-.23),dot(k,t,0,-.23),ox)
                        def soffit(v):
                            if k:return (s*(a-.5),b-.30,v*(d-.5))
                            return (v*(a-.5),b-.30,s*(d-.5))
                        q(dot(k,u,0,-.23),dot(k,t,0,-.23),soffit(t),soffit(u),
                          0x713322 if j%2 else 0x9a4c2b)
                        if level==0 and not (k and j==0):
                            x,y,z=A
                            bulb(x,y-.027,z,.08,.087,brass,4)
            for j in range(10):
                t=j*.2-1
                for dy,l,c in ((-.21,.105,red),(-.09,.057,brass)):
                    beam(dot(k,t,0,dy),dot(k,t+.2,0,dy),l,c)
        for t in pair:
            for i in range(n):
                beam(dot(0,t,cut*i/n,.117),dot(0,t,cut*(i+1)/n,.117),.141,brass)
            x,y,z=dot(0,t,0)
            beam((x,y+.1,z),(x+.29*t,y+.59,z+.28*s),.139,brass,.04)
            if level==0:
                for j in range(1,5):
                    u,v,o=dot(0,t,j*.06,.23)
                    beam((u,v,o),(u+.071*t,v+.24,o+.07*s),.094,0xc48137,.062)
                    bulb(u+.067*t,v+.232,o+.069*s,.088,.103,brass,5)
                beam((x,y-.227,z),(x,y-.738,z),.021,wood)
                beam((x,y-.773,z),(x,y-.548,z),.152,brass,.057,6)
                bulb(x,y-.827,z,.05,.097,brass,5)
    if cut==1:
        h=b+rise
        box(0,h-.01,0,2*(a-hip),.32,.25,blue)
        beam((hip-a,h+.39,0),(a-hip,h+.39,0),.159,brass)
        for s in pair:
            x=s*(a-hip)
            beam((x,h+.13,0),(x+s*.31,h+.93,0),.235,col,.093,6)
            bulb(x+s*.21,h+.65,0,.174,.18,brass,5)
        if level==0:crown(0,h+.44,0,.87)
    box(0,b-.303,0,wd-1,.18,dp-1,ox)


def railing(x,z,u,v,y,yo=None,span=1.72,first=True,last=True):
    if yo is None:yo=y
    n=max(1,round(math.hypot(x-u,z-v)/span))
    def p(i,d):return (x+(u-x)*i/n,y+(yo-y)*i/n+d,z+(v-z)*i/n)
    for j in range(n+1):
        if (j!=0 or first) and (j!=n or last):
            beam(p(j,0),p(j,1.05),.14,stone)
            bulb(*p(j,1.085),.126,.153,ivory,5)
        if j<n:
            q(p(j,.18),p(j,.63),p(j+1,.63),p(j+1,.18),0xd8cbb0)
            for d in (.134,.72):beam(p(j,d),p(j+1,d),.102,ivory)
            diamond=(p(j+.25,.422),p(j+.50,.565),p(j+.75,.422),p(j+.50,.28))
            for side in pair:
                q(*[(a+.012*(z-v)/n*side,b,c+.012*(u-x)/n*side) for a,b,c in diamond],basecol)


def bracket(x,y,z,detailed):
    """Stepped corbels under the trabeation."""
    box(x,y-.86,z,.49,.26,.49,brass)
    for n in range(3 if detailed else 2):
        span=.74+.355*n
        b=y-.63+.195*n
        box(x,b,z,span,.133,.187,(jade,brass,blue)[n])
        box(x,b+.048,z,.181,.152,span,(blue,red,jade)[n])
        if detailed:
            for i in pair:
                box(x+i*(span/2-.109),b+.069,z,.236,.179,.225,red)


def courtier(x,y,z,h,c,flag=False):
    # Long waist-belted court gown and twin-winged cap.
    for i in pair:
        box(x+i*.11*h,y,z,.127*h,.142*h,.31*h,0x272535)
        beam((x+i*.15*h,y+1.2*h,z),(x+i*.26*h,y+.74*h,z+.124*h),.122*h,c,.193*h,5)
    beam((x,y+.112*h,z),(x,y+1.24*h,z),.345*h,c,.241*h,7)
    beam((x,y+.773*h,z),(x,y+.856*h,z),.312*h,wood,.312*h,7)
    box(x,y+.91*h,z+.268*h,.237*h,.215*h,.027*h,0xb7904e)
    bulb(x,y+1.376*h,z,.138*h,.186*h,0xc7865d,6)
    bulb(x,y+1.545*h,z,.164*h,.153*h,0x22232a,6)
    box(x,y+1.492*h,z-.04,.797*h,.069,.087,0x25232b)
    if flag:
        u=x+.297
        beam((u,y,z+.27),(u,y+4.48,z+.27),.042,brass)
        bulb(u,y+4.49,z+.27,.091,.203,brass,6)
        for i in range(6):
            def p(j,t):return (u+.205*j,y+4.263-.05*j-t*(.94-.11*j),z+.27+.19*sin(j*1.21))
            q(p(i,0),p(i+1,0),p(i+1,1),p(i,1),red)
            beam(p(i,.91),p(i+1,.91),.032,brass)


def terrace(wd,dp,y,large):
    a,d=wd*.5,dp*.5
    box(0,0,0,wd-.25,y-.136,dp-.25,basecol)
    box(0,y-.14,0,wd,.145,dp,stone)
    if large:
        gap=3.67
        m=int(y/.15)
        for i in range(m):
            box(0,y*(m-i-1)/m,d+.16+.32*i,2*gap,.007+y/m,.332,ivory)
        for s in pair:
            railing(a*s,-d,a*s,d,y)
            railing(.96*s,d,.96*s,d+m*.32,y,0)
            railing(gap*s,d,gap*s,d+m*.32,y,0)
            railing(gap*s,d,a*s,d,y,first=False,last=False)
        railing(-a,-d,a,-d,y,first=False,last=False)
        def ramp(k,t):return (k,y+.13-y*t,d+.32*m*t)
        q(ramp(-.91,0),ramp(.91,0),ramp(.91,1),ramp(-.91,1),basecol)
        for i in range(36):
            beam(ramp(.39*sin(i*.56),i/36),ramp(.39*sin((i+1)*.56),(i+1)/36),.076,ivory)


def rosette(x,y,z,r):
    # Alternating jade and ochre petals, relief on the coloured beams.
    def dot(k,l,offs=0):
        return x+r*l*cos(k*pi*.125),y+r*l*sin(k*pi*.125),z+offs*(1 if z>0 else -1)
    for j in range(8):
        k=j*2
        q(dot(k,0,.025),dot(k-1,.504),dot(k,1),dot(k+1,.504),brass if j%2 else 0x7ab697)
        q(dot(k-.6,1.03),dot(k-.6,1.17),dot(k+.6,1.17),dot(k+.6,1.03),0xc88736)
    bulb(x,y,z,.26*r,.26*r,0xf2cd76,6)


def hall(x,z,angle,wd,dp,bays,tilecol,level=1,double=False):
    space(x,z,angle)
    hero=level==0
    h=6.4 if hero else (4.78 if level==1 else 3.57)
    y=1.72 if hero else .57
    a,d=wd*.5,dp*.5
    e=y+h
    terrace(wd+3,dp+3,y,hero)
    box(0,y,0,wd-1,h-.25,dp-1,red)
    for s in pair:
        for i in range(bays+1):
            px=(i/bays-.5)*wd
            beam((px,y,d*s),(px,e,d*s),.253,red,.199,8)
            box(px,y,d*s,.588,.26,.588,0xb2a18b)
            bracket(px,e,d*s,hero)
            if i<bays:
                u=px+wd/(2*bays)
                w0=wd/bays-.66
                v=(d-.464)*s
                box(u,y+.11,v,w0,h-1.18,.116,ox)
                face=v+.084*s
                if abs(u)<.02:
                    for side in pair:
                        pos=u+side*w0*.244
                        box(pos,y+.12,face,w0*.47,h-1.37,.119,0x94251d)
                        if level<2:
                            for l in range(4):
                                for k in range(6):
                                    bulb(pos+(l-1.5)*w0*.096,y+.46+(h-2.12)*k*.19,face+.058*s,.051,.055,brass,4)
                            bulb(pos-side*.105*w0,y+h*.41,face+s*.079,.124,.14,brass,6)
                else:
                    box(u,y+.97,face,w0*.938,h-2.2,.079,0x43362b)
                    if level<2:
                        for n in range(3):
                            rosette(u+(n-1)*w0*.268,y+.493,v+.082*s,min(.227,w0*.097))
                    m=8 if hero else 5
                    for j in range(1,m):
                        box(u+(j/m-.5)*w0,y+.87,face+.069*s,.062,h-2.1,.05,red if j%2 else 0xbd7a39)
                    for t in ((0,.18,.25,.75,.82,1) if hero else (0,.5,1)):
                        box(u,y+.98+t*(h-2.21),face+.072*s,w0,.061,.048,0xcc924c)
                if hero or (level==1 and i%2==0):
                    lantern(u,e-.61,s*(d+.59))
                if hero:
                    box(u,e-.99,(d+.11)*s,w0,.42,.167,blue)
                    for j in range(5):
                        b=u+(j-2)*w0*.19
                        a0=(d+.204)*s
                        q((b-.16,e-.78,a0),(b,e-.65,a0),(b+.16,e-.78,a0),(b,e-.91,a0),brass)
        for i in (-1,0,1):
            pos=d*i*.52
            beam((a*s,y,pos),(a*s,e,pos),.22,red,.196,7)
            bracket(a*s,e,pos,hero)
        for dy,c in ((-.42,jade),(-.27,brass),(-.14,red)):
            box(0,e+dy,(d+.32)*s,wd+.82,.142,.22,c)
            box((a+.32)*s,e+dy,0,.21,.141,dp+.82,c)
    rise=dp*.339
    col=tilecol
    if double:
        roof4(wd+4,dp+4,e,rise*.894,0x29857b if hero else blue,level,.615)
        box(0,e,0,wd-3,3.12,dp-3,red)
        for s in pair:
            box(0,e+2.16,s*(d-1.46),wd-2.56,.68,.124,blue)
            for i in range(bays+1):
                u=(i/bays-.5)*(wd-3)
                box(u,e+1.13,s*(d-1.46),.282,1.83,.312,ox)
                bracket(u,e+3,s*(d-1.46),False)
                if i<bays:
                    w0=(wd-3)/bays
                    for n in range(3):
                        rosette(u+(n+1)*w0/4,e+2.497,s*(d-1.374),min(.233,w0*.084))
        e+=3;wd-=3;dp-=3
    roof4(wd+4,dp+4,e,rise,col,level)
    if hero:
        for i in range(7):
            courtier((i-3)*2.141,y+.005,d+1.017,un(.97,1.12),pick((0x1e535a,0x313e51,0xb23e29)),i in (0,6))
    space()


def pavilion(x,z,r,col,tall=False):
    space(x,z)
    h=7.47 if not tall else 8.6
    b=1.24
    n=8
    def p(i,v,y):
        a=2*pi*(i+.5)/n
        return (r*v*sin(a),y,r*v*cos(a))
    for i in range(n):
        for u,l,k,c in ((1.24,0,b,basecol),(1.29,b-.13,b,stone),(.867,b,h-.1,ox)):
            q(p(i,u,l),p(i,u,k),p(i+1,u,k),p(i+1,u,l),c)
        tri((0,b,0),p(i,1.29,b),p(i+1,1.29,b),stone)
        tri((0,h,0),p(i,1.34,h),p(i+1,1.34,h),ox)
        beam(p(i,1,b),p(i,1,h),.23,red,.183,7)
        if not tall:
            beam(p(i,1.231,b),p(i,1.231,b+1),.123,stone)
            bulb(*p(i,1.231,b+1),.128,.146,ivory,6)
            for dy in (.18,.79):beam(p(i,1.231,b+dy),p(i+1,1.231,b+dy),.13,stone)
        x1,_,z1=p(i,1,h)
        bracket(x1,h,z1,not tall)
        def a(t,g,d=.872):
            l=p(i,d,g);o=p(i+1,d,g)
            return tuple(r0+(r1-r0)*t for r0,r1 in zip(l,o))
        q(a(.12,b+.94),a(.12,h-1.22),a(.88,h-1.22),a(.88,b+.94),0x43362b)
        for j in range(7):
            t=.12+.76*j/6
            beam(a(t,b+.93,.89),a(t,h-1.21,.89),.058,red)
        for dy in (b+.94,h-1.19,h-1.65):beam(a(.11,dy,.89),a(.89,dy,.89),.06,brass)
        for dy,c in ((-.46,blue),(-.32,brass),(-.18,red)):beam(p(i,1,h+dy),p(i+1,1,h+dy),.151,c)
        xx,yy,zz=a(.5,h-.25,1.1);lantern(xx,yy,zz)
        rise=4.457 if not tall else 8.14
        def dot(t,v,g=0):
            u=h+rise*v**(1.73 if not tall else 2.46)+.841*abs(2*t-1)**4*(1-v)+g
            return a(t,u,1.38*(1-v)+.036)
        for j in range(14):
            t=j/14;u=(j+1)/14
            for k in range(6):
                v=k/6;f=(k+1)/6
                q(dot(t,v),dot(t,f),dot(u,f),dot(u,v),tint(col,1+.083*(j%2)))
                q(dot(t,v),dot(t,f),dot(t+.025,f,.043),dot(t+.025,v,.043),tint(col,1.35))
                if j==0:beam(dot(t,v,.068),dot(t,f,.068),.12,brass)
            for dy,cr in ((-.15,red),(-.04,brass)):
                beam(dot(t,0,dy),dot(u,0,dy),.094,cr)
        beam(dot(0,0,.06),p(i,1.474,h+1.29),.168,brass,.039)
        beam(dot(0,0,-.131),p(i,1.414,h+.17),.023,wood,.027)
        bulb(*p(i,1.414,h+.15),.128,.152,brass,5)
    crown(0,h+rise,0,1.466)
    space()


def rampart(nodes,height,width=2.88,crenels=True,hue=0x81786a):
    """Continuous offset strips with mitered bends."""
    dirs=[]
    for (x,z),(u,v) in zip(nodes,nodes[1:]):
        d=math.hypot(u-x,v-z)
        dirs.append(((z-v)/d,(u-x)/d))
    def pt(i,s,h):
        a,b=dirs[min(i,len(dirs)-1)]
        c,d=dirs[max(i-1,0)]
        j=s*width*.5/max(.5,(1+a*c+b*d))
        x,z=nodes[i]
        return (x+j*(a+c),h,z+j*(b+d))
    for i,(x,z) in enumerate(nodes[:-1]):
        a,b=nodes[i+1]
        n=math.ceil(math.hypot(a-x,b-z)/1.82)
        for s in pair:
            q(pt(i,1.21*s,.0),pt(i,s,height),pt(i+1,s,height),pt(i+1,1.21*s,0),hue)
            beam(pt(i,s,height),pt(i+1,s,height),.19,basecol)
            beam(pt(i,s*1.172,.386),pt(i+1,s*1.172,.386),.26,tint(hue,.874))
            if not crenels:continue
            for k in range(n):
                def p(t,h,u=0):
                    return tuple(l+(r-l)*(k+t)/n for l,r in zip(pt(i,s*(.92-u),h),pt(i+1,s*(.92-u),h)))
                for v,top in ((.632,height+.879),(1,height+.32)):
                    lo=0 if v<1 else .632
                    q(p(lo,height),p(v,height),p(v,top),p(lo,top),hue)
                    q(p(lo,height,.268),p(v,height,.268),p(v,top,.268),p(lo,top,.268),hue)
                    q(p(lo,top),p(v,top),p(v,top,.268),p(lo,top,.268),basecol)
                    q(p(lo,height),p(lo,top),p(lo,top,.268),p(lo,height,.268),hue)
                    q(p(v,height),p(v,top),p(v,top,.268),p(v,height,.268),hue)
        q(pt(i,-1,height),pt(i+1,-1,height),pt(i+1,1,height),pt(i,1,height),basecol)


def triumph(x,z,angle,base,three=False):
    """Arched brick passage and small pavilion halfway along the outer wall."""
    space(x,z,angle)
    positions=(-5.34,0,5.34) if three else (0,)
    span=9.7 if three else 4.31
    left=-span
    for o in positions:
        r=1.831 if o else 2.18
        spring=1.77 if o else 2.14
        stop=o-r
        box((left+stop)*.5,0,0,stop-left,base,4.9,0x8e4030)
        left=o+r
        for j in range(20):
            def p(k,offset=0):
                return o-(r+offset)*cos(k*pi/20),spring+(r+offset)*sin(k*pi/20)
            u,h=p(j);v,g=p(j+1)
            q((u,h,-2.45),(u,h,2.45),(v,g,2.45),(v,g,-2.45),0x604039)
            for side in pair:
                t=2.45*side
                q((u,h,t),(v,g,t),(v,base,t),(u,base,t),0x944531)
                c,f=p(j,.345);e,m=p(j+1,.345)
                t+=side*.021
                q((u,h,t),(v,g,t),(e,m,t),(c,f,t),tint(0xbaa98b,un(.8,1.1)))
        for side in pair:
            for s in pair:
                box(o+s*(r+.173),0,side*2.458,.345,spring,.071,0xa69980)
    box((left+span)*.5,0,0,span-left,base,4.9,0x8e4030)
    box(0,base,0,2*span+.25,.261,5.02,stone)
    hw=span*.64
    box(0,base+.261,0,2*hw,2.599,3.42,red)
    for s in pair:
        for k in range(7):
            x=hw*(k/3-1)
            beam((x,base+.26,2*s),(x,base+2.97,2*s),.151,ox)
            if k!=6:
                x+=hw/6
                box(x,base+.66,s*1.724,hw*.234,1.926,.109,0x43362b)
                box(x,base+.654,s*1.807,.069,1.945,.035,brass)
        for k in pair:lantern(hw*k,base+2.975,2.431*s)
    roof4(2*hw+3.2,6.5,base+2.97,2.24,0x357574,1)
    space()


def path(nodes,width,color,h):
    # One continuous ribbon, flat with clean inside corners.
    last=None
    for i,(x,z) in enumerate(nodes):
        a,b=nodes[max(i-1,0)];u,v=nodes[min(i+1,len(nodes)-1)]
        dt=atan2(v-b,u-a)
        def p(s):return x+s*sin(dt)*width*.5,h,z-s*cos(dt)*width*.5
        if last:
            q(last[0],last[1],p(1),p(-1),color)
            for k,s in enumerate(pair):
                if width>1:
                    a=list(last[k])
                    if a[0]==137:a[0]-=.015
                    beam(a,p(s),.089,tint(color,.814))
        last=p(-1),p(1)


def pine(x,z,r,flower=False):
    """Broad ink pine or flowering plum with forked branches."""
    c=pick((0xd59285,0xe8beb2,0xc58373)) if flower else pick((0x354d3e,0x495f4d,0x3d5749,0x254a43))
    branch=0x57382c if flower else 0x49382c
    m=un(-.66,.66)
    beam((x,0,z),(x+r*m,3.13*r,z+.19*r),r*.238,branch,r*.146,6)
    beam((x+r*m,3.13*r,z+.19*r),(x+r*m*.55,5.21*r,z+.37*r),r*.17,branch,r*.071)
    for i in range(8):
        phi=i*2.39996+.7
        tap=r*(2.39-.241*i)
        u=x+m*.8*r+cos(phi)*tap
        v=z+sin(phi)*tap
        h=r*(2.71+i*.352+un(-.243,.12))
        beam((x+m*r*(1 if i<4 else .78),h-r*.847,z+.22*r),(u,h-.22*r,v),r*.14,branch,.045*r)
        for j in range(4):
            a=phi+j*1.571
            l=r*un(.26,.836)
            X=u+l*cos(a);Z=v+l*sin(a);Y=h+r*un(-.24,.25)
            if j%2==0:beam((u,h-.22*r,v),(X,Y,Z),.055*r,branch,.023*r)
            bulb(X,Y,Z,r*un(.52,.976),r*un(.315,.624),tint(c,un(.77,1.256)),5,4)
            if flower:
                for k in range(3):
                    f=a+2.09*k
                    bulb(X+.549*r*cos(f),Y+.11*r,Z+.549*r*sin(f),.206*r,.169*r,pick((0xe6b7a7,0xf3dcca,0xd58878)),4,4)


def garden(x,z,s):
    # Broken rock silhouettes with low juniper and iris leaves under the pines.
    stone=pick((0x837661,0x657066,0x5e665e,0x8f896e))
    leaf=pick((0x656833,0x777f46,0x597052,0x698451))
    for j in range(7):
        t=j*2.39996
        a=x+cos(t)*s*j*.424
        b=z+sin(t)*s*j*.362
        width=un(.5,1.2)*s
        top=(1.7-.19*j)*s*un(.68,1.43)
        if j%3==0:
            amp=un(-.23,.53)
            def rock(i,v):
                phi=i*2*pi/7+.13*v
                r=width*(1-.35*v)
                return a+r*cos(phi)+amp*v,v*top-.04,b+r*.74*sin(phi)
            for k in range(7):
                q(rock(k,0),rock(k+1,0),rock(k+1,.67),rock(k,.67),tint(stone,un(.81,1.096)))
                tri(rock(k,.67),rock(k+1,.67),(a+amp,top,b-.08),tint(stone,un(.87,1.181)))
        else:
            bulb(a,top*.34,b,width,top*.64,tint(leaf,un(.76,1.13)),6,4)
            for k in range(11):
                phi=k*.571+un(-.067,.067)
                u=a+cos(phi)*width;v=b+sin(phi)*width
                r=.124*s;f=un(.25,.72)*s
                tri((u-r,.005,v-.4*r),(u+r,.005,v+.4*r),(u+cos(phi)*r*2,f,v+sin(phi)*r*2),
                    tint(leaf,un(.85,1.47)),4)


def build():
    state=R.getstate()
    R.seed(136812)
    space()
    # Red axial court, three outer gates and lateral approach to the city street.
    path([(137,44),(130,44),(125,42),(122,38),(121,32),(120,28),(117,23),(111,20),(104,19),(95,19)],14,0xdac09a,.035)
    path([(94,-16),(94,15),(94,37),(94,73)],8.66,0xd6c3a3,.042)
    path([(67,10),(70,17),(78,19),(94,19)],5.38,0xd2bb98,.039)
    path([(54,8),(54,19),(55,27),(58,30),(63,31),(84,31),(94,31)],4.32,0xd6bd98,.024)
    path([(26,-51),(26,-32),(30,-23),(37,-21),(59,-21),(70,-17),(74,-16),(95,-16)],4.65,0xc8b18f,.024)
    path([(95,-16),(108,-16),(114,-9),(116,9),(118,22)],4.28,0xcab48d,.026)
    path([(76,44),(94,44),(111,44)],4.38,0xd2b997,.026)
    for x,z,sx,sz in ((94,1,33,26),(94,-26,26,19),(71,-1,16,19),(54,0,20,15),(94,44,23,14)):
        box(x,.032,z,sx,.03,sz,0xcfbea1)
    for i in range(12):
        z=13.25+2.27*i
        box(94,.045,z,2.31,.023,2.184,0xe4d4b8)
    for s in pair:
        box(94+10*s,.053,14,10,.013,6,0xdfcaac)
        for i in range(6):
            z=18.2+3.471*i
            x=94+s*6.69
            box(x,.03,z,.54,.362,.54,basecol)
            beam((x,.392,z),(x,1.93,z),.129,stone,.106,6)
            bulb(x,1.983,z,.242,.224,ivory,6)
            box(x,1.49,z,.526,.164,.526,basecol)
    # The two rut pairs continue on the broad bend to the street.
    for s in pair:
        for delta in (1.43,1.69):
            path([(137,44+s*delta),(130,44+s*delta),(125+.37*s*delta,42+.85*s*delta),(122+.81*s*delta,38+.45*s*delta),(121+.99*s*delta,32+.14*s*delta)],.072,0xb49a7a,.044)
    # Western cloud-shrouded halls and roof peaks.
    hall(94,-3,0,22.2,12,7,0x136f88,0,True)
    hall(95,-26,0,17,10,5,0x1d7984,1,True)
    pavilion(71.4,-3,5.96,0x225969)
    hall(53.9,-2,-.041,12.7,8,5,0x417d6e,1)
    hall(37.3,3.6,-.52,12,6,5,peacock,1)
    hall(45.4,16.4,-.443,11.7,5,3,0x397a68,1)
    hall(27.2,-9.6,.105,11.6,5.1,3,jade,2)
    hall(17.7,-33,-.044,14.8,6.3,5,0x17777f,2)
    hall(45.1,-37,.05,12.8,7,5,0x24616a,1)
    pavilion(28.4,-53.8,4.17,0x404962,True)
    pavilion(53.9,-17.3,3.404,0x566664,True)
    hall(76,-28,.194,9,7,3,0x465666,2)
    hall(70,36.9,.024,10.72,6,3,jade,1,True)
    hall(108,35,-.277,8.6,5.4,3,peacock,1)
    hall(129.1,23,.398,7.1,4.2,3,0x346667,2)
    hall(114.6,55,.076,10,5,3,jade,2)
    triumph(94,44,0,5.02,True)
    triumph(94,63,0,5.46,True)
    rampart([(39,68),(46,66.8),(57,67),(65,65),(73,60.6),(78,62),(84.3,63)],5.4)
    rampart([(103.7,63),(116,63),(122,64.7),(130,62),(137,62)],4.9)
    rampart([(133,35.68),(133,30.6),(135.6,25.4),(135.5,12),(131,6),(126,-4),(123,-14),(123,-27)],4.43,2.01)
    rampart([(50,48),(58,49),(65,47.3),(76,44),(84.3,44)],3.4,1.082,False,0xa34331)
    rampart([(103.7,44),(111.4,44),(114.8,46.3)],3.4,1.08,False,0xa34331)
    rampart([(22,11),(24,3),(23,-3),(18,-10),(12,-15),(9,-31)],2.73,1.092,False,0x9d4b35)
    rampart([(31,-61),(41,-62.2),(62,-60),(75,-60),(87,-54),(104,-52),(117,-46),(123,-39),(123,-27)],3.623,1.83,False,0xa64a38)
    # Courtiers in procession at the front stairs.
    for s in pair:
        for j in range(8):
            x=94+s*(3.52+un(-.3,.32))
            z=11+j*1.47
            courtier(x,.069,z,un(.95,1.077),pick((0x304c5a,0x3c5252,0xad3226)),j%4==0)
        for j in range(4):
            courtier(94+s*2.46,.036,52+j*1.771,un(.96,1.1),0x2c4a57,j==0)
        # Paired bronze censers upon carved stone stands.
        u=94+8.93*s
        box(u,.06,9,.96,.28,.96,basecol)
        for i in range(3):
            v=i*2*pi/3
            beam((u+.41*cos(v),.34,9+.41*sin(v)),(u+.269*cos(v),.77,9+.269*sin(v)),.072,0x5a5848)
        bulb(u,.952,9,.466,.364,0x415451,8)
        beam((u,1.05,9),(u,1.171,9),.473,brass,.49,8)
        for t in pair:
            beam((u+t*.47,1.08,9),(u+t*.581,1.49,9),.055,0x415451)
        crown(u,1.19,9,.41)
    for j in range(7):
        person(128.6+un(-2,3),.026,40.1+j*1.364,un(.91,1.12),pick((0x9c4334,0x365968,0x445656)))
    # Scattered pinks on the high ground and heavy pine boughs around the courts.
    groups=[
        (13,-46,6,5,7,True),(28,-35,2,4,4,False),(37,-21,4,3,4,False),
        (19,-3,8,5,8,False),(12,8,7,7,7,False),(8,25,5,5,5,False),
        (36,25,7,3,6,True),(23,42,9,7,6,False),(41,50,8,5,7,False),
        (68,-43,10,6,8,False),(97,-43,9,4,5,True),(114,-28,5,10,10,False),
        (107,-9,1.05,4,3,False),(111,3,1.33,7,5,False),(125,-1,6,9,9,False),
        (127,-23,5,9,10,False),(84,29,2,5,4,True),(80,39,1.24,2,3,False),
        (55,48,3,4,4,False),(65,55,3,4,4,True),(73,54,4,3,6,False),
        (124,54,2,3,4,False),(109,68,5,3,4,False),(48,63,7,2,4,False),
        (57,-49,6,3,5,False),(48,-26,5,2,4,True),(29,3,1,1,2,False),
        (124,17,1.5,3,3,False),(32,60,8,4,4,False)]
    for x,z,d,e,n,bloom in groups:
        phi=un(0,2*pi)
        for j in range(n):
            v=phi+2.39996*j
            a=x+d*sqrt((j+.5)/n)*cos(v)
            b=z+e*sqrt((j+.5)/n)*sin(v)
            pine(a,b,un(.77,1.41) if bloom else un(1.052,1.956),bloom)
    for x,z in [(60,11),(127,13),(111,5),(105,28),(81,27),(71,48),(53,39),(64,38),
                (85,55),(112,50),(111,67),(66,-16),(51,-25),(38,-31),(108,-38),(42,44),
                (27,29),(15,12),(41,58),(35,39),(51,55),(15,-12),(19,4),(60,26),
                (76,55),(32,-12),(32,-42),(116,-28),(42,-54),(72,-47),(91,-48),(116,60)]:
        garden(x,z,un(.577,1.51))
    R.setstate(state)
    space()
