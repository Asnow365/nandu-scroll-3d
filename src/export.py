"""Write a single animated glTF scene with one root and a single right-to-left camera move."""
import numpy as np
import math, json, struct
from pathlib import Path
from world import read,water,cache
from ground import road
def travel(t):
    u=t/100
    x=608-545*(u-.015*math.sin(2*math.pi*u)-.006*math.sin(4*math.pi*u))
    bump=lambda center,w:math.exp(-((x-center)/w)**2)
    river=bump(366,36);palace=bump(90,60)
    z=(sum(road(x+j) for j in range(-17,18))/35-4)*(1-palace)-79*river
    yaw=.27*math.sin(7*math.pi*u)-.26*palace
    dist=54+15*river+27*palace+10*math.sin(9*math.pi*u)
    pitch=.449+.09*math.sin(13*math.pi*u)-.09*palace+.045*river
    return x,3.1+5*palace,z,dist,yaw,pitch,1.32

def export(dest):
    fs=read()
    vessels=range(sum(n for _,n in json.loads((cache/'summary.json').read_text()).values()))
    data=bytearray()
    def mat(name,rough):
        return dict(name=name,pbrMetallicRoughness=dict(roughnessFactor=rough,metallicFactor=0.0),doubleSided=True)
    loop=dict(name='金陵入画 · 游舫',channels=[],samplers=[])
    root=dict(name='南都繁会图 · 三维长卷',children=[])
    gl=dict(asset=dict(version="2.0",generator="Nandu Scroll 3D"),scene=0,
        scenes=[dict(name='南都繁会图',nodes=[0])],nodes=[root],meshes=[],animations=[loop],
        materials=[mat('金陵城郭与舟楫',.89),mat('河面',.23)],bufferViews=[],accessors=[],buffers=[])
    def item(ls,obj):
        i=len(ls);ls.append(obj);return i
    def view(block,**kwargs):
        i=item(gl['bufferViews'],dict(buffer=0,byteOffset=len(data),byteLength=len(block),**kwargs))
        data.extend(block);data.extend(b'\0'*(-len(data)%4))
        return i
    def access(vi,n,kind,c=5126,**kwargs):
        return item(gl['accessors'],dict(bufferView=vi,componentType=c,type=kind,count=n,**kwargs))
    def node(obj):
        key=item(gl['nodes'],obj);root['children'].append(key);return key
    def track(i,prop,arr):
        block=np.array(arr,dtype='<f4')
        assert np.isfinite(block).all()
        ac=access(view(block.tobytes()),len(arr),'VEC'+str(block.shape[1]))
        s=item(loop['samplers'],dict(input=clock,output=ac,interpolation="LINEAR"))
        loop['channels'].append(dict(sampler=s,target=dict(node=i,path=prop)))
        gl['nodes'][i][prop]=block[0].tolist()
    def mesh(base,part,material=0):
        pts=(part['p'].reshape(-1,3)-np.array(base,'<f4')).astype('<f4')
        color=part['color'].astype('f4')/255.
        lin=np.where(color<=.04045,color/12.92,((color+.055)/1.055)**2.4)
        raw=np.empty((len(pts),20),'u1')
        raw[:,:12]=pts.view('u1').reshape(-1,12)
        raw[:,12:18]=np.repeat(np.rint(65535*lin).astype('<u2').view('u1').reshape(-1,6),3,axis=0)
        raw[:,18:20]=255
        verts,inv=np.unique(raw.view('V20').ravel(),return_inverse=True)
        n=len(verts)
        vi=view(verts.tobytes(),target=34962,byteStride=20)
        xyz=access(vi,n,'VEC3',min=pts.min(axis=0).tolist(),max=pts.max(axis=0).tolist())
        rgb=access(vi,n,'VEC4',5123,normalized=True,byteOffset=12)
        # Two-sided materials already supply the reverse faces. Remove exact
        # duplicates with either winding before writing the index stream.
        inv=inv.astype('<u4').reshape(-1,3)
        key=np.sort(inv,axis=1).view('V12').ravel()
        inv=inv[np.sort(np.unique(key,return_index=True)[1])]
        use32=n>65535
        face=view(inv.astype('<u4' if use32 else '<u2').tobytes(),target=34963)
        idx=access(face,inv.size,'SCALAR',5125 if use32 else 5123)
        return dict(attributes=dict(POSITION=xyz,COLOR_0=rgb),indices=idx,material=material)
    def quat(y,x):
        sy,cy=math.sin(y/2),math.cos(y/2);sx,cx=math.sin(x/2),math.cos(x/2)
        return [cy*sx,sy*cx,-sy*sx,cy*cx]
    times=np.linspace(0,100,1001,dtype='<f4')
    clock=access(view(times.tobytes()),len(times),'SCALAR',min=[0],max=[100])
    fixed=fs[fs['g']!=1]
    geom=[mesh([0]*3,fixed[fixed['id']!=2]),mesh([0]*3,fixed[fixed['id']==2],1)]
    node(dict(name='山川城郭与水陆街市',mesh=item(gl['meshes'],dict(primitives=geom))))
    moving=fs[fs['g']==1]
    for j in vessels:
        part=moving[moving['uv'][:,0]==j]
        x,z,angle=part['uv'][0,1:4].astype('f8')/[10.,100.,1000.]
        geom=[mesh([x,water,z],part)]
        name=f'河船 {j+1:02d}'
        i=node(dict(name=name,mesh=item(gl['meshes'],dict(name=name,primitives=geom))))
        pos=[];rot=[]
        for t in times.tolist():
            ph=math.tau*(t+7)/5+j*2.386
            h=.057*math.sin(2*ph+.3);ax=.52*math.cos(angle)*math.sin(ph)
            az=.35*math.sin(angle)*math.sin(ph)+.1*math.cos(ph)
            pos.append([x+ax,water+h,z+az])
            rot.append(quat(-.036*math.cos(ph),-.021*math.sin(ph-.8)))
        track(i,'translation',pos)
        track(i,'rotation',rot)
    pos=[];rot=[]
    for t in times.tolist():
        x,y,z,d,a,b,f=travel(t)
        pos.append([x+d*math.sin(a)*math.cos(b),y+d*math.sin(b),z+d*math.cos(a)*math.cos(b)])
        rot.append(quat(a,-b))
    gl['cameras']=[dict(type='perspective',name='由郊市至宫阙',perspective=dict(yfov=2*math.atan(.5/f),znear=.1,zfar=480.0,aspectRatio=13/6))]
    i=node(dict(name='由郊市至宫阙',camera=0))
    track(i,'translation',pos)
    track(i,'rotation',rot)
    gl['buffers'].append(dict(byteLength=len(data)))
    js=json.dumps(gl,ensure_ascii=False,separators=(',',':')).encode()
    js+=b' '*(-len(js)%4)
    with open(dest,'wb') as f:
        f.write(struct.pack('<4sII',b'glTF',2,28+len(js)+len(data)))
        f.write(struct.pack('<I4s',len(js),b'JSON'));f.write(js)
        f.write(struct.pack('<I4s',len(data),b'BIN\0'));f.write(data)
    print('vessels',len(vessels),'triangles',sum(gl['accessors'][p['indices']]['count']//3 for m in gl['meshes'] for p in m['primitives']),'bytes',Path(dest).stat().st_size,flush=True)
if __name__=='__main__':export('model/Nandu.glb')
