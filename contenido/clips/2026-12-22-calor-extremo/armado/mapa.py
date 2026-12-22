import json,math,glob,re,numpy as np
from PIL import Image,ImageFilter
Z=10
fs=[tuple(map(int,re.findall(r't_(\d+)_(\d+)',f)[0])) for f in glob.glob('geo/t_*.png')]
x0,y0=min(a for a,_ in fs),min(b for _,b in fs);x1,y1=max(a for a,_ in fs),max(b for _,b in fs)
E=np.zeros(((y1-y0+1)*256,(x1-x0+1)*256),np.float32)
for x,y in fs:
    a=np.asarray(Image.open(f'geo/t_{x}_{y}.png').convert('RGB')).astype(np.float32)
    E[(y-y0)*256:(y-y0+1)*256,(x-x0)*256:(x-x0+1)*256]=a[...,0]*256+a[...,1]+a[...,2]/256-32768
def px(lon,lat):
    n=2**Z*256;r=math.radians(lat)
    return (lon+180)/360*n-x0*256,(1-math.log(math.tan(r)+1/math.cos(r))/math.pi)/2*n-y0*256
print(E.shape,E.min(),E.max())
gy,gx=np.gradient(E,136);k=2.2
sl=np.arctan(k*np.hypot(gx,gy));asp=np.arctan2(-gx,gy);az,al=math.radians(315),math.radians(42)
hs=np.clip(np.sin(al)*np.cos(sl)+np.cos(al)*np.sin(sl)*np.cos(az-asp),0,1)
st=np.array([200,450,900,1800,3000,4300,5500]);c=np.array([[74,62,44],[86,74,46],[62,78,50],[96,84,62],[132,112,88],[170,155,138],[230,225,220]])
col=np.stack([np.interp(E,st,c[:,i]) for i in range(3)],-1)
im=np.clip(col*(0.35+1.0*hs[...,None]),0,255).astype(np.uint8)
Image.fromarray(im).save('site/mapa.jpg',quality=90)
g=json.load(open('geo/dep.geojson'));deps=[]
from shapely.geometry import shape
from shapely.ops import unary_union
S=[]
def path(geom):
    o=''
    for p in (geom.geoms if geom.geom_type=='MultiPolygon' else [geom]):
        for r in [p.exterior,*p.interiors]: o+='M'+'L'.join('%.1f %.1f'%px(*q[:2]) for q in r.coords)+'Z'
    return o
for f in g['features']:
    p=f['properties']
    if 'Tucum' in json.dumps(p.get('provincia'),ensure_ascii=False):
        s=shape(f['geometry']).buffer(0);S.append(s);c=s.representative_point();deps.append(dict(n=p['nombre'],d=path(s),c=px(c.x,c.y)))
U=unary_union([s.buffer(.002) for s in S]).buffer(-.002)
est=[]
for s in json.load(open('data/est.json')):
    if not str(s.get('fecha_I')).startswith('2026-12-22 12:') or not s.get('temp_af'): continue
    from shapely.geometry import Point
    if U.contains(Point(float(s['lon']),float(s['lat']))): est.append(dict(n=s['nombre'],dep=s['departamento'],t=float(s['temp_af']),h=s['fecha_I'][11:16],p=px(float(s['lon']),float(s['lat']))))
b=[*px(U.bounds[0],U.bounds[3]),*px(U.bounds[2],U.bounds[1])]
json.dump(dict(w=E.shape[1],h=E.shape[0],deps=deps,prov=path(U),est=est,b=b),open('site/mapa.json','w'),ensure_ascii=False)
print([d['n'] for d in deps],len(est),b)
