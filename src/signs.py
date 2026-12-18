"""Build shop names as small ink polygons, with no texture or font required in the viewer."""
from watercity import *
from PIL import ImageFont
font=ImageFont.truetype(os.environ.get("NANDU_FONT","/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"),19,index=2)
records=[]
@lru_cache(None)
def ink(c):
    a=font.getmask(c,mode="L")
    cols,rows=a.size
    mask=np.asarray(a).reshape(rows,cols)>104
    bars=[]
    for j,row in enumerate(mask):
        spans=np.flatnonzero(np.diff(np.r_[False,row,False])).reshape(-1,2)
        for l,r in spans:
            bars.append(((l-cols*.5)/19,(r-cols*.5)/19,(rows*.5-j)/19))
    return bars
def sign(x,y,z,text,h=4.8,w=.85):
    records.append(text)
    box(x,y,z,w,h,.095,0xffedca)
    for i in (-1,1):
        box(x+i*w*.48,y,z,.045,h,.13,0x9d3c29)
        box(x,y+h*(.499+i*.483),z,w,.074,.14,0x9d3c29)
    step=h*.9/len(text)
    scale=min(step*.91,w*.88)
    color=pick([0x311f19,0x251e1b,0x982d20,0x25292c])
    for j,c in enumerate(text):
        for l,r,v in ink(c):
            a=x+l*scale;b=x+r*scale
            t=y+.952*h-(j+.5)*step+v*scale; d=t-scale/18.95
            u=z+.052
            q((a,d,u),(b,d,u),(b,t,u),(a,t,u),color)
