"""Looping tracking shots for the project cover. No external assets."""
from show import *
def camera(i,u,t):
    a,b=math.sin(math.tau*u),math.cos(math.tau*u)
    if i==0:return [356+b*3.7,4.43,24+1.4*a,84+5*b,.497+.255*a,.435+.046*b,t+7,.09,.51,.095,1.302]
    return [92+3*b,8.2,.2+1.7*a,73+6*b,.183+.246*a,.159+.031*b,t+21,.931,-.113,.083,1.307]
def loops():
    draw=open_city(1280,544)
    for i,name in enumerate(['Market','Palace']):
        count,fps,pre=75,15,9
        lead=[];frames=[]
        for j in range(-pre,count):
            cam=camera(i,(j%count)/count,j/fps)
            img=Image.fromarray(draw(cam)).resize((960,408),Image.Resampling.LANCZOS)
            if j<0:lead.append(img);continue
            if j>=count-pre:
                k=j-count+pre
                img=Image.blend(img,lead[k],.5-.5*math.cos(math.pi*(k+1)/pre))
            frames.append(img)
            if j%25==0:print(name,j,flush=True)
        dt=[round(1000*(j+1)/fps)-round(1000*j/fps) for j in range(count)]
        frames[0].save(OUT/(name+'.webp'),save_all=True,append_images=frames[1:],quality=82,kmin=1,kmax=1,duration=dt,method=4,loop=0)
if __name__=='__main__':loops()
