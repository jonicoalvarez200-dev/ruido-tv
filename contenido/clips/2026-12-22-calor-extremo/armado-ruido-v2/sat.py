import math,urllib.request,concurrent.futures as cf,io
from PIL import Image
def xy(lo,la,z):
    n=2**z;r=math.radians(la);return (lo+180)/360*n,(1-math.log(math.tan(r)+1/math.cos(r))/math.pi)/2*n
def get(a):
    z,x,y=a
    for k in range(3):
        try:
            u=f'https://tiles.maps.eox.at/wmts/1.0.0/s2cloudless_3857/default/g/{z}/{y}/{x}.jpg'
            return a,Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=20).read())).convert('RGB')
        except Exception as e: er=e
    print(a,er);return a,None
def mos(n,z,x0,y0,w,h):
    im=Image.new('RGB',(w*256,h*256))
    with cf.ThreadPoolExecutor(8) as ex:
        for (z,x,y),t in ex.map(get,[(z,x,y) for x in range(x0,x0+w) for y in range(y0,y0+h)]):
            if t: im.paste(t,((x-x0)*256,(y-y0)*256))
    im.save(f'sat/{n}.jpg',quality=92);print(n,z,x0,y0,im.size)
c=(-65.3,-26.95)
for n,z,s in [('a',5,8),('b',8,8),('c',11,16)]:
    x,y=xy(*c,z);mos(n,z,round(x)-s//2,round(y)-s//2,s,s)
x,y=xy(-65.21,-26.83,14);mos('d',14,round(x)-5,round(y)-5,10,10)
