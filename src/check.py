"""Validate the river and the moving hulls at 32 phases of one period."""
from world import read, np, banks, water, math
from scipy.spatial import ConvexHull
from scipy.spatial import cKDTree

def hulls(fs):
    moving=fs[fs['g']==1]
    obs=fs[(fs['g']!=1)&(fs['id']!=2)]['p'].reshape(-1,3)
    obs=obs[(obs[:,1]<.65)&(obs[:,1]>-1.58)][:,[0,2]]
    from ground import NORTH,SOUTH
    obs=obs[(obs[:,1]>np.interp(obs[:,0],*zip(*NORTH))+.2)&(obs[:,1]<np.interp(obs[:,0],*zip(*SOUTH))-.2)]

    tree=cKDTree(obs)
    N=int(moving['uv'][:,0].max()+1)
    out=[]
    for j in range(N):
        part=moving[moving['uv'][:,0]==j]
        x,z,angle=part['uv'][0,1:4].astype('f8')/[10.,100.,1000.]
        points=part['p'].reshape(-1,3)
        h=points[(points[:,1]>=-1.7)&(points[:,1]<-.148)][:,[0,2]]
        p=h[ConvexHull(h).vertices]-[x,z]
        out.append((p,x,z,angle,obs[tree.query_ball_point([x,z],11)]))
    return out

def verify():
    fs=read()
    assert np.isfinite(fs['p']).all()
    obj=hulls(fs)
    violations=set()
    for t in np.arange(32)/32:
        polys=[]
        for j,(p,x,z,a,obs) in enumerate(obj):
            ph=math.tau*t+j*2.386
            yaw=.036*math.cos(ph)
            shift=[x+.52*math.cos(a)*math.sin(ph),z+.35*math.sin(a)*math.sin(ph)+.1*math.cos(ph)]
            c,s=math.cos(yaw),math.sin(yaw)
            poly=p@np.array([[c,s],[-s,c]])+shift
            for u,v in poly:
                l,r=banks(u)
                if v<l or v>r:violations.add(('bank',j,round(x,2),round(z,2)))
            edges=poly-np.roll(poly,1,axis=0)
            n=edges[:,::-1]*[1.,-1.]
            b=(poly*n).sum(axis=1)
            if len(obs) and np.any(np.all(obs@n.T<b-.035,axis=1)):violations.add(('quay',j,round(x,2),round(z,2)))
            polys.append((poly,n,b))
        for i,(poly,n,b) in enumerate(polys):
            for j in range(i):
                if abs(obj[i][1]-obj[j][1])>19 or abs(obj[i][2]-obj[j][2])>12:continue
                other,m,v=polys[j]
                if np.any(np.all(other@n.T>=b,axis=0)) or np.any(np.all(poly@m.T>=v,axis=0)):continue
                violations.add(('hulls',j,i,round(obj[j][1],1),round(obj[i][1],1)))
    print('32 samples for',len(obj),'vessels')
    print(sorted(violations))
    assert not violations
if __name__=='__main__':verify()
