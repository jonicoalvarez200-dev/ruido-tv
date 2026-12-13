import json, sys, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R='/home/user/ruido-tv/'
F=lambda n,s: ImageFont.truetype(R+'assets/fuentes/'+n,s)
AB=lambda s:F('ArchivoBlack-Regular.ttf',s); IX=lambda s:F('Inter-ExtraBold.ttf',s); IS=lambda s:F('Inter-SemiBold.ttf',s)
W,H=1080,1920; FPS=30
LIME=(215,255,31,255); WHITE=(255,255,255,255); BLACK=(10,10,10,255); GRAY=(42,42,42,255); MAG=(255,59,139,255)
keep=json.load(open('keep.json'))
CAMDUR=sum(b-a for a,b in keep); END=3.6; TOTAL=CAMDUR+END
def m(t):
    c=0
    for a,b in keep:
        if t<a: return c
        if t<=b: return c+t-a
        c+=b-a
    return c
tr=json.load(open('../trans.json'))
words=[(m(w[0]),m(w[1]),w[2].strip()) for s in tr for w in s['words'] if 162.7<=w[0]<199.3]
# fixes de texto
fix={'que':'que','bélico':'BÉLICO'}
txt=[w[2].upper().strip('.,') for w in words]
for i in range(len(txt)-3):
    if txt[i:i+4]==['DE','QUE','ESTOY','HABLANDO']: txt[i]='¿DE'; txt[i+1]='QUÉ'; txt[i+3]='HABLANDO?'
words=[(a,b,t) for (a,b,_),t in zip(words,txt)]
# agrupar en bloques de hasta 3 palabras (o 2 si son largas)
chunks=[];cur=[]
for w in words:
    cur.append(w)
    L=sum(len(x[2]) for x in cur)
    if len(cur)>=3 or L>=13: chunks.append(cur);cur=[]
if cur: chunks.append(cur)
# texto gancho de arriba (tiempo de salida en que arranca)
def tsrc(word,n=1):
    k=[w for w in words if w[2]==word]; return k[n-1][0]
hooks=[(0,[('UNA CANCIÓN',WHITE),('SOBRE UNA',WHITE),('GUERRA',LIME)]),
       (m(172.26),[('PERO NO ES',WHITE),('LA GUERRA QUE',WHITE),('ESTÁS PENSANDO',LIME)]),
       (m(180.9),[('ES UNA',WHITE),('GUERRA DE',WHITE),('AMORES',LIME)]),
       (m(190.28),[('CUMBIA DE LOS 90',WHITE),('GRUPO',WHITE),('SOMBRAS',LIME)])]
def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
def ctext(d,y,s,font,fill,cx=W//2,stroke=0,sf=None):
    bb=d.textbbox((0,0),s,font=font); w=bb[2]-bb[0]
    d.text((cx-w//2-bb[0],y),s,font=font,fill=fill,stroke_width=stroke,stroke_fill=sf)
    return bb[3]-bb[1]
# capa fija
base=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(base)
logo=Image.open(R+'marca/02-logos/v1/logo-principal-transparente-para-fondo-oscuro.png').convert('RGBA')
lw=230; logo_s=logo.resize((lw,int(logo.height*lw/logo.width)),Image.LANCZOS)
# marco cámara
CX,CY,CW,CH=40,560,1000,708
d.rounded_rectangle((CX-6,CY-6,CX+CW+6,CY+CH+6),radius=22,outline=LIME,width=6)
# placa EN VIVO tipo etiqueta dentro de la cámara
# zócalo nombre
d.rounded_rectangle((CX+24,CY+CH-96,CX+24+470,CY+CH-22),radius=14,fill=(10,10,10,235))
d.rounded_rectangle((CX+38,CY+CH-84,CX+38+50,CY+CH-34),radius=10,fill=LIME)
ctext(d,CY+CH-87,'R',AB(36),BLACK,cx=CX+63)
d.text((CX+104,CY+CH-90),'CHARLY MORENO',font=AB(34),fill=WHITE)
d.text((CX+105,CY+CH-50),'Sábado de Glorias',font=IS(22),fill=LIME)
# franja inferior de marca
by=1350
base.alpha_composite(logo_s,(W//2-lw//2,1530+30))
ctext(d,1530-62,'SÁBADO DE GLORIAS · SÁBADOS DE 14 A 18 HS',IX(30),WHITE)
ctext(d,1530-20,'LV7 Radio Tucumán + RUIDO TV',IS(26),(200,200,200,255))
# placa final
def endcard(p):
    im=Image.new('RGBA',(W,H),BLACK); dd=ImageDraw.Draw(im)
    # barras de onda decorativas
    for i in range(0,W,24):
        hgt=int(40+90*abs(math.sin(i*0.07+p*6)))
        dd.rectangle((i,H-330-hgt//2,i+10,H-330+hgt//2),fill=(215,255,31,70))
    e=ease(p/0.35)
    y0=int(330+(1-e)*60)
    for i,(s,c) in enumerate([('¿YA SABÉS',WHITE),('QUÉ TEMA',WHITE),('ES?',LIME)]):
        ctext(dd,y0+i*150,s,AB(130),c)
    e2=ease((p-0.25)/0.35)
    if e2>0:
        a=int(255*e2)
        ctext(dd,850,'Dejalo en los comentarios',IX(52),(255,255,255,a))
        # flecha
        ax,ay=W//2,950
        dd.polygon([(ax-34,ay),(ax+34,ay),(ax,ay+40)],fill=(215,255,31,a))
    e3=ease((p-0.45)/0.35)
    if e3>0:
        a=int(255*e3)
        dd.rounded_rectangle((120,1090,960,1370),radius=26,outline=(215,255,31,a),width=5)
        ctext(dd,1120,'SÁBADO DE GLORIAS',AB(62),(255,255,255,a))
        ctext(dd,1210,'Sábados de 14 a 18 HS',IX(48),(215,255,31,a))
        ctext(dd,1285,'LV7 Radio Tucumán + RUIDO TV',IS(36),(220,220,220,a))
        lg=logo_s.copy(); lg.putalpha(lg.getchannel('A').point(lambda v:v*a//255))
        im.alpha_composite(lg,(W//2-lw//2,1430))
    # fundido de entrada
    if p<0.12: im.putalpha(int(255*p/0.12))
    return im
out=sys.stdout.buffer
n=int(round(TOTAL*FPS))
for f in range(n):
    t=f/FPS
    if t>=CAMDUR:
        out.write(endcard((t-CAMDUR)/END).tobytes()); continue
    im=base.copy(); d=ImageDraw.Draw(im)
    # gancho
    hk=[h for h in hooks if h[0]<=t][-1]; ht=t-hk[0]
    for i,(s,c) in enumerate(hk[1]):
        e=ease((ht-i*0.08)/0.25)
        if e<=0: continue
        sz=88 if i<2 else 112
        while d.textbbox((0,0),s,font=AB(sz))[2]>1000: sz-=4
        y=200+i*104+(18 if i==2 else 0)+int((1-e)*30)
        col=c[:3]+(int(255*e),)
        ctext(d,y,s,AB(sz),col)
    # subtítulos
    ch=[c for c in chunks if c[0][0]-0.05<=t] 
    if ch:
        c=ch[-1]
        if t<=c[-1][1]+0.6:
            fnt=AB(78); sp=22
            ws=[(w,d.textbbox((0,0),w[2],font=fnt)) for w in c]
            tot=sum(bb[2]-bb[0] for _,bb in ws)+sp*(len(ws)-1)
            x=W//2-tot//2; y=1300
            for w,bb in ws:
                active=w[0]-0.05<=t
                col=LIME if (w[0]-0.05<=t<w[1]+0.05) else (WHITE if active else (255,255,255,110))
                pop=ease((t-c[0][0]+0.05)/0.12)
                d.text((x-bb[0],y+int((1-pop)*14)),w[2],font=fnt,fill=col,stroke_width=8,stroke_fill=BLACK)
                x+=bb[2]-bb[0]+sp
    out.write(im.tobytes())
