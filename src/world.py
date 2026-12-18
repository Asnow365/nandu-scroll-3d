"""Compose the entire scroll on one river bed in a single coordinate system."""
import importlib
import json
from ground import road,banks
from watercity import *
DT=np.dtype([('p','<f4',(3,3)),('color','u1',3),('id','u1'),('uv','<i2',6),('g','<f4')])
names='flotilla hills country bazaar parade palace'.split()
def substrate():
    # The ground and the river share every vertex at the water's edge.
    for x in range(640):
        q((x,0,80),(x,0,84),(x+1,0,84),(x+1,0,80),0xcab38f,1)
        a,b=banks(x);c,d=banks(x+1)
        wet=(a!=b or c!=d)
        if wet:
            def at(k,i):
                u,v=(a,b) if k==0 else (c,d)
                return x+k,water,u+(v-u)*i/6
            for i in range(6):
                q(at(0,i),at(0,i+1),at(1,i+1),at(1,i),0x658381,2)
        for side,u,v in [(-1,a,c),(1,b,d)]:
            natural=x>554 or x<132 or (side<0 and not (414<x<474 or 522<x<552))
            soil=0xbeb17c if natural else 0xcab38f
            for j in range(9):
                def loc(k,i):
                    z=v if k else u
                    return x+k,0,z+(side*80-z)*i/9
                q(loc(0,j),loc(0,j+1),loc(1,j+1),loc(1,j),soil,1)
            if not wet:continue
            q((x,.036,u),(x+1,.036,v),(x+1,-2.35,v),(x,-2.35,u),pick([0x948566,0x9f8d6b,0xa09978]) if natural else pick([0xa49c87,0xaaa18b,0xb4ac94]))
            if natural:
                if R.random()<.64:
                    bulb(x+.5,-.56,(u+v)*.5,.71,.69,pick([0x8f8969,0x8b9466,0x878073]),5)
                if R.random()<.72:
                    for k in range(7):
                        h=un(.19,1.22);x1=x+k*.142;z=u+(v-u)*k*.142
                        tri((x1,0,z+side*.27),(x1+.11,0,z+side*.27),(x1+un(.05,.37),h,z+side*.09),pick([0x6c703f,0x7e844d,0xa0984e]),4)
            else:
                q((x,.036,u),(x+1,.036,v),(x+1,.036,v+side*.46),(x,.036,u+side*.46),pick([0xc6b696,0xb7af98,0xc8c2a8]))
                if x%4==0:beam((x,water,u-side*.116),(x,.39,u-side*.116),.147,wood)
        if x>=137:
            r,s=road(x),road(x+1)
            # The painted lane is narrower in the country, with two wheel ruts.
            def band(a,b,col,h=.035,dx=1):
                q((x,h,r+a),(x,h,r+b),(x+dx,h,r+(s-r)*dx+b),(x+dx,h,r+(s-r)*dx+a),col)
            band(-7,7,0xdac09a if x<524 else 0xc9aa78)
            for side in [-1,1]:
                band(side*6.58,side*7.04,pick([0xb49970,0xc4ac82,0xcbac85]),.048,.989)
                for i in range(2):band(side*(1.4+i*.26),side*(1.46+i*.27),pick([0xc6a679,0xc7ad86,0xd4b892]),.045,un(.58,1))
                for _ in range(5):
                    u=x+un(.04,.93);z=r+side*un(1.9,6.31);k=un(.03,.14)
                    tri((u,.05,z),(u+k,.05,z+.03),(u+k*.36,.05,z+k*.39),pick([0xaa8f6a,0xedcfa1,0xd1aa74]))

def make_fs(first,cast=None):
    fs=np.zeros(len(allFaces),dtype=DT)
    fs['p']=np.array([f[:3] for f in allFaces],dtype='f4')
    keys=np.array([f[3] for f in allFaces],dtype='u4')
    fs['color']=((keys[:,None]>>[16,8,0])&255).astype('u1')
    fs['id']=[f[4] for f in allFaces];allFaces.clear()
    for i,(a,b,x,z,angle) in enumerate(vessels):
        fs['g'][a:b]=1
        fs['uv'][a:b,:4]=[i+first,round(10*x),round(100*z),round(1000*angle)]
    if cast is not None:
        for a,b,origin in poses:
            if fs['g'][a]:continue
            assert len(cast)<4093
            fs['g'][a:b]=3+len(cast)
            cast.append((*origin,0.))
    v=fs['p']
    mask=np.linalg.norm(np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]),axis=1)>1e-7
    assert np.isfinite(v).all()
    return fs[mask]
cache=Path('demo/cache')
def assemble(only=None):
    cache.mkdir(parents=True,exist_ok=True)
    cast=[]
    count=0;first=0
    summary={}
    with (cache/'land.bin').open('wb') as f:
        for j,name in enumerate(['substrate']+names):
            if j and only and name not in only:continue
            R.seed(1597+307*j)
            vessels.clear();poses.clear();space()
            if j:importlib.import_module(name).build()
            else:substrate()
            fs=make_fs(first,cast)
            fs.tofile(f)
            summary[name]=[len(fs),len(vessels)]
            count+=len(fs)
            first+=len(vessels)
            print(name,len(fs),len(vessels),flush=True)
    np.asarray(cast,dtype='<f4').tofile(cache/'actors.bin')
    print('breathing',len(cast),flush=True)
    from signs import records
    (cache/'inscriptions.json').write_text(json.dumps(records,ensure_ascii=False))
    print('total' ,count,first,flush=True)
    (cache/'summary.json').write_text(json.dumps(summary))
def read():
    return np.memmap(cache/'land.bin',mode='r',dtype=DT)
if __name__=='__main__':assemble(sys.argv[1:])
