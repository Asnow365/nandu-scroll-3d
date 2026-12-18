"""Painted regatta, quays and the three small stone crossings."""
from watercity import *
from ground import banks
def crossing(far,near,size):
    a=banks(far)[0]-.97;b=banks(near)[1]+.97
    space((far+near)*.5,(a+b)*.5,atan2(b-a,near-far))
    span=math.hypot(b-a,near-far)*.5
    rise=min(3.8,span*.28)
    W=size*.5
    def lvl(t):return .068+rise*(1-t*t)
    def loc(t,s,h):return (t*span,W*s,h)
    for j in range(-22,22):
        t=j/22;u=(j+1)/22
        h=lvl(t);k=lvl(u)
        f=lambda v:-1.68+(rise+1.05)*sqrt(max(0,1-(v/.65)**2))
        m=f(t);n=f(u)
        x=t*span;r=u*span
        q((x,h,-W),(x,h,W),(r,k,W),(r,k,-W),tint(0xd6c4a4,un(.92,1.05)))
        q((x,m,-W),(x,m,W),(r,n,W),(r,n,-W),0x75664e)
        for s in (-1,1):
            z=s*W
            q((x,h,z),(x,m,z),(r,n,z),(r,k,z),0xb0a089)
            if m>-1.68 or n>-1.68:
                z+=s*.014
                q((x,m,z),(x,m+.29,z),(r,n+.29,z),(r,n,z),tint(0xd5c9aa,un(.86,1.04)))
            for y,rad in [(.068,.12),(.67,.082)]:
                beam((x,h+y,z),(r,k+y,z),rad,0xd9c8ac)
            if j%3==0:
                box(x,h,z,.153,.839,.153,0xbfae8e)
                bulb(x,h+.855,z,.111,.157,0xe1d4bc,5)
    for _ in range(4):
        t=un(-.89,.89); person(span*t,lvl(t),un(-.6,.7),un(.8,1.05))
    space()
def ornate(x,z,a,dragon,hue):
    begin=len(allFaces);space(x,z,a)
    r=6.05 if dragon else 6.74
    b=1.06 if dragon else 1.47
    H=water+.683
    def p(t,s,v=0):
        return (t*r,H+.639*t**4+v,s*b*(1-.96*t**4))
    for j in range(-15,15):
        t=j/15;u=t+1/15
        q(p(t,-1),p(t,1),p(u,1),p(u,-1),0xb7895a)
        for s in (-1,1):
            for k,col in enumerate([hue,0xb07138,0x64402d]):
                q(p(t,s*(1-k*.18),-k*.4),p(t,s*(.82-k*.18),-.4-k*.4),p(u,s*(.82-k*.18),-.4-k*.4),p(u,s*(1-k*.18),-k*.4),col)
            beam(p(t,s),p(u,s),.068,gold)
            if j%2==0:bulb(*p(t,s,-.195),.088,.095,0xdfb45e,6)
    for s in [-1,1]:
        for u in (-3.86,0,3.86):
            beam((u,H,.83*b*s),(u,H+2.33,b*.83*s),.091,0x9d2a15)
        beam((-4.1,H+2.27,.83*b*s),(4.1,H+2.27,b*.83*s),.123,0xb44b25)
    roof(0,H+2.4,0,8.32,b*2.09,.57,True)
    for side in (-1,1):
        for u in (-3.78,3.78):
            bulb(u,H+1.816,side*b*.9,.209,.317,0xcb3921,7)
            beam((u,H+1.28,side*b*.9),(u,H+1.603,side*b*.9),.039,gold)
    if dragon:
        # Blue and green boats face one another, with curling tails, gilt whiskers and paired oars.
        for s in (-1,1):
            for i in range(6):
                u=i*1.15-2.98
                person(u,H,s*.47,.89,pick([0x3b6471,0xb45334,0xdfbb86,0x3a5274]))
                beam((u-.43,H+1.034,s*.42),(u+.84,water-.31,s*2.56),.044,wood)
                beam((u+.57,water+.187,s*1.974),(u+.84,water-.31,s*2.56),.103,0xab392b,.149)
        for i in range(12):
            def curl(j):return (-r-j*.19,H+.61+.79*sin(pi*j/9)+j*.082,.21*sin(.5*j))
            beam(curl(i),curl(i+1),.189-i*.012,hue,.19-(i+1)*.012,6)
        beam((5.64,H+.42,0),(6.4,H+1.67,0),.315,hue,.27,7)
        for i in range(5):
            bulb(5.76+i*.13,H+.87+.20*i,0,.207,.229,gold,5)
        bulb(6.53,H+1.8,0,.58,.467,hue,8)
        bulb(7.08,H+1.71,0,.414,.249,hue,8)
        beam((6.45,H+1.58,0),(7.35,H+1.31,0),.176,0xaa3426,.106)
        for s in [-1,1]:
            bulb(6.74,H+1.95,s*.436,.12,.12,ivory)
            bulb(6.77,H+1.96,s*.511,.068,.075,0x211716)
            beam((6.56,H+2.06,s*.177),(5.95,H+2.72,s*.47),.123,gold,.024)
            beam((7.27,H+1.69,s*.23),(7.81,H+1.99,s*.491),.043,gold,.016)
        roof(-2.05,H+3.84,0,2.46,2.09,.61,False)
        for s in [-1,1]:
            box(-2.05,H+2.82,s*.527,1.56,1.15,.15,0xb33e26)
        for u in (.48,1.37,2.26):
            beam((u,H+2.76,0),(u-.48,H+4.63,0),.042,wood)
            q((u-.4,H+4.51,0),(u+.093,H+4.38,0),(u+.445,H+3.24,0),(u-.17,H+3.29,0),ivory)
    else:
        for s in (-1,1):
            for i in range(-5,6):
                box(i*.71,H,b*s*.852,.069,.643,.071,0xb64628)
                beam((i*.71-.367,H+.61,b*s*.852),(i*.71+.369,H+.61,b*s*.852),.076,gold)
                if i%2==0:person(i*.665,H,b*s*.513,.962)
        person(5,H+.263,0,1.033)
        beam((4.78,H+1.72,0),(6.74,water-.21,-2.13),.054,wood)
    beam((-3.2,H,0),(-3.2,H+6.39,0),.085,wood,.043)
    for j in range(8):
        def flag(k,s):return (-3.2-k*.345,H+5.42+.19*sin(k*.7)+s*.816*(1-k*.074),.15*sin(k))
        for s,col in [(-1,hue),(0,0xbf3427)]:
            q(flag(j,s),flag(j+1,s),flag(j+1,s+1),flag(j,s+1),col)
    vessels.append((begin,len(allFaces),x,z,a));space()
def build():
    crossing(471,471,3.9);crossing(507,516,3.6);crossing(585,585,2.74)
    ornate(352,-44,.099,True,0x388e6d)
    ornate(369,-29,pi-.096,True,0x2e7c9e)
    ornate(540,-18,-.105,False,0xb63720)
    ornate(402,-21,.124,False,0x29716c)
    # Reed cabins beneath the willow grove and grain boats with battened sails.
    for x,z,a,l,s,k in [(324,-45,-.56,8,1,0),(334,-50,-.09,10,1,0),(343,-56,.22,9,1,1),
        (333,-41,.174,8,1,3),(345,-50,.26,8,1,1),(359,-51,-.156,7,0,3),
        (381,-39,.07,12,1,3),(392,-45,-.34,7,0,2),(379,-19,-.22,8,0,2),
        (391,-24,.06,6,0,2),(419,-18,.02,7,0,2),(438,-22,-.16,8,0,1),
        (462,-24,.06,7,0,3),(491,-31,.17,6,0,2),(558,-13,-.21,7,0,0)]:
        boat(x,z,a,l,s,k)
    space()
