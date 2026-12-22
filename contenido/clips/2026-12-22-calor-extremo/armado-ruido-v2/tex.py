# recorta satélite z11 al recuadro de Tucumán, arma alturas y calor (interpolado de estaciones)
import json,math,glob,re,numpy as np
from PIL import Image,ImageDraw,ImageFilter
def xy(lo,la,z):
    n=2**z*256;r=math.radians(la);return (lo+180)/360*n,(1-math.log(math.tan(r)+1/math.cos(r))/math.pi)/2*n
fs=[tuple(map(int,re.findall(r't_(\d+)_(\d+)',f)[0])) for f in glob.glob('geo/t_*.png')]
x0,y0=min(a for a,_ in fs),min(b for _,b in fs);x1,y1=max(a for a,_ in fs)+1,max(b for _,b in fs)+1
E=np.zeros(((y1-y0)*256,(x1-x0)*256),np.float32)
for x,y in fs:
    a=np.asarray(Image.open(f'geo/t_{x}_{y}.png').convert('RGB')).astype(np.float32);E[(y-y0)*256:(y-y0+1)*256,(x-x0)*256:(x-x0+1)*256]=a[...,0]*256+a[...,1]+a[...,2]/256-32768
print('dem',x0,x1,y0,y1,E.shape)
# satélite: c.jpg z11 origen 645,1175 (4096)
cx,cy=645*256/2,1175*256/2 # en px z10
S=Image.open('sat/c.jpg');side=2048
X0,Y0=x0*256,y0*256
a=int(max(cx,X0));b=int(max(cy,Y0));w=int(min(cx+side,x1*256)-a);h=int(min(cy+side,y1*256)-b)
S=S.crop((int((a-cx)*2),int((b-cy)*2),int((a-cx+w)*2),int((b-cy+h)*2)))
D=E[b-Y0:b-Y0+h,a-X0:a-X0+w]
s=np.asarray(S).astype(np.float32);s=255*(s/255)**.78*1.12;S=Image.fromarray(np.clip(s,0,255).astype(np.uint8))
S.save('site/sat3d.jpg',quality=93)
G=np.asarray(Image.fromarray(D).resize((w//4,h//4),Image.BOX));json.dump(dict(w=w,h=h,gw=w//4,gh=h//4,e=[int(v) for v in G.ravel()]),open('site/dem.json','w'))
e=[]
for q in json.load(open('data/est2.json')):
    if q['provincia']!='Tucumán' or not str(q.get('fecha_I')).startswith('2026-12-22 1') or not q.get('temp_af') or q['fecha_I'][11:13] not in('16','17'): continue
    px,py=xy(float(q['lon']),float(q['lat']),10);e.append(dict(n=q['nombre'],dep=q['departamento'],h=q['fecha_I'][11:16],t=float(q['temp_af']),x=px-a,y=py-b,alt=float(q['alt'])))
print(w,h,len(e),max(e,key=lambda k:k['t']))
from shapely.geometry import shape
from shapely.ops import unary_union
P=[];
for f in json.load(open('geo/dep.geojson'))['features']:
    if 'Tucum' in json.dumps(f['properties'].get('provincia'),ensure_ascii=False): P.append(shape(f['geometry']).buffer(0))
U=unary_union([p.buffer(.002) for p in P]).buffer(-.002);U=max(U.geoms,key=lambda g:g.area) if U.geom_type=='MultiPolygon' else U
line=[(lambda p:[round(p[0]-a,1),round(p[1]-b,1)])(xy(*q[:2],10)) for q in U.simplify(.003).exterior.coords]
m=Image.new('L',(w,h));ImageDraw.Draw(m).polygon([tuple(p) for p in line],fill=255);m=m.filter(ImageFilter.GaussianBlur(3))
# calor: temp corregida por altura (6,5°/km) e interpolada por distancia
yy,xx=np.mgrid[0:h:4,0:w:4];num=den=0
for q in e:
    wt=1/(((xx-q['x'])**2+(yy-q['y'])**2)/900+1)**1.3;num=num+wt*(q['t']+q['alt']*.0065);den=den+wt
T=num/den-G[:yy.shape[0],:xx.shape[1]]*.0065
st=[18,28,33,36,38,40,41.5];c=np.array([[40,90,170],[70,150,150],[230,200,70],[255,150,30],[250,80,20],[225,20,20],[150,0,40]])
R=np.stack([np.interp(T,st,c[:,i]) for i in range(3)],-1).astype(np.uint8);R=Image.fromarray(R).resize((w,h),Image.BICUBIC);R.putalpha(m.point(lambda v:int(v*.62)));R.save('site/heat.png')
mm=m.point(lambda v:int((255-v)*.62));k=Image.new('RGBA',(w,h),(0,0,0,0));k.putalpha(mm);k.save('site/out.png')
json.dump(dict(e=e,line=line),open('site/geo3.json','w'))
