"""Gallery, movie and orthographic image share the same scene as the GLB."""
from views import *
import math
OUT=Path('media')
OUT.mkdir(exist_ok=True)
# Aim x,y,z, distance, yaw, depression, water phase, daylight, solar yaw and altitude, focal length.
TAKES=[
('Spring',[574,2.05,40,43,.028,.202,6,.151,.06,.087,1.36],.187,5.3,-.036),
('Inns',[493,2.6,48,37,-.231,.282,9,.078,-.34,.14,1.34],.235,4.3,-.032),
('Fair',[411,3.55,34,63,.465,.381,12,.084,.109,.138,1.35],.218,6.2,-.038),
('Regatta',[364,1.17,-36.4,32,.062,.236,15,.103,-.531,.107,1.31],.136,1.74,-.009),
('Lions',[348,3.08,42,39,.219,.313,18,.146,.514,.118,1.34],-.236,4.51,.032),
('Procession',[270,2.63,41,36,.438,.327,21,.215,.249,.112,1.39],-.131,2.49,-.024),
('Archway',[192,3.57,26,47,-.443,.172,24,.426,-.132,.078,1.34],.192,4.34,-.042),
('Court',[92,7.2,1,63,-.266,.342,27,.523,.022,.085,1.32],.228,3.3,-.056),
('Lanterns',[352,4.41,36,68,-.506,.157,30,.844,-.207,.075,1.343],.202,4.6,-.038),
('Moon',[91,8.1,3,71,.249,.154,33,.976,-.096,.102,1.269],-.187,-4.7,.033)]
def frame_cam(shot,u,t):
    name,p,sw,track,tilt=shot
    v=p.copy();a=2*(u-.5)
    v[0]-=track*a;v[3]-=(6 if name!='Moon' else -9)*a;v[4]+=sw*a;v[5]+=tilt*a;v[6]+=t
    return v
def test():
    d=open_city(816,354)
    sheet=Image.new('RGB',(3*442,len(TAKES)*195))
    for j,shot in enumerate(TAKES):
        for i,u in enumerate([0,.5,1]):
            cam=frame_cam(shot,u,u*3)
            im=Image.fromarray(d(cam))
            sheet.paste(im.resize((438,190),Image.Resampling.LANCZOS),(442*i,195*j))
    sheet.save('checks/lens.jpg',quality=91)
def gallery():
    d=open_city(3328,1440)
    for name,p,*etc in TAKES:
        im=Image.fromarray(d(p))
        im.resize((2496,1080),Image.Resampling.LANCZOS).save(OUT/(name+'.jpg'),quality=94,subsampling=0)
        print('still',name,flush=True)
def panorama(preview=False):
    # Match the aspect ratio of the painted silk, with a common lens, sun and time.
    step,extra,h=(400,64,606) if preview else (2000,144,3030)
    d=open_city(step+2*extra,h)
    plate=Image.new('RGB',(step*12,h))
    for j in range(12):
        v=[(j+.5)*640/12,6.4,0,235,0,.419,9,.082,.13,.123,235*step*12/(640*h),1]
        im=Image.fromarray(d(v))
        plate.paste(im.crop((extra,0,extra+step,h)),(step*j,0))
    if preview:
        for j in range(3):
            plate.crop((1600*j,0,(j+1)*1600,h)).save('checks/section%d.jpg'%j,quality=94)
        plate.thumbnail((1856,400));plate.save('checks/trace.jpg',quality=96)
    else:
        plate.save(OUT/'Nandu-24K.jpg',quality=93,subsampling=0)
        plate.thumbnail((3840,800),Image.Resampling.LANCZOS)
        plate.save(OUT/'Scroll.jpg',quality=95,subsampling=0)
    print('scroll',plate.size,flush=True)
if __name__=='__main__':
    Path('checks').mkdir(exist_ok=True)
    test()
    panorama(True)
