from PIL import Image,ImageDraw,ImageFont
G='/tmp/claude-0/s/354127616315/scratchpad/g'
F='/home/user/ruido-tv/assets/fuentes/'
LIME=(215,255,31);BLK=(10,10,10);PAT=(196,236,20)
AB=lambda s: ImageFont.truetype(F+'ArchivoBlack-Regular.ttf',s)
IX=lambda s: ImageFont.truetype(F+'Inter-ExtraBold.ttf',s)
IS=lambda s: ImageFont.truetype(F+'Inter-SemiBold.ttf',s)
# --- fondo con patrón "• HACEMOS RUIDO" (franja el doble de ancha para que se desplace) ---
unit='•  HACEMOS RUIDO  '; f=AB(150)
uw=int(ImageDraw.Draw(Image.new('RGB',(1,1))).textlength(unit,font=f))
W=1080+uw*2
bg=Image.new('RGB',(W,1920),LIME); d=ImageDraw.Draw(bg)
for r,y in enumerate(range(-60,1920,300)):
    x=-(r%2)*uw//2
    while x<W: d.text((x,y),unit,font=f,fill=PAT); x+=uw
bg.save(f'{G}/fondo.png'); open(f'{G}/unit.txt','w').write(str(uw))
def pill(d,cx,cy,text,font,fg,bgc,outline=None,padx=26,pady=14,r=None):
    w=d.textlength(text,font=font); a,b=font.getmetrics(); h=a+b
    box=[cx-w/2-padx,cy-h/2-pady,cx+w/2+padx,cy+h/2+pady]
    d.rounded_rectangle(box,radius=r or (h/2+pady),fill=bgc,outline=outline,width=4 if outline else 0)
    d.text((cx,cy),text,font=font,fill=fg,anchor='mm')
def center(d,cy,text,font,fill): d.text((540,cy),text,font=font,fill=fill,anchor='mm')
# --- capa fija: logo, cartel, título, marco de cámara ---
CAM=(40,600,1040,1218)  # x0,y0,x1,y1 de la cámara (1000x618)
st=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(st)
logo=Image.open('/home/user/ruido-tv/marca/02-logos/v1/logo-principal-transparente-para-fondo-claro.png').convert('RGBA')
logo=logo.resize((380,int(380*logo.height/logo.width)),Image.LANCZOS); st.alpha_composite(logo,(350,70))
pill(d,540,225,'SÁBADO DE GLORIAS · LV7 RADIO TUCUMÁN',IX(34),LIME,BLK)
pill(d,540,325,'TE INVITA CHARLY MORENO',IX(32),BLK,(255,255,255),outline=BLK,padx=22,pady=8)
center(d,420,'EL PASADO VUELVE',AB(72),BLK); center(d,505,'CADA SÁBADO',AB(72),BLK)
x0,y0,x1,y1=CAM
d.rounded_rectangle([x0+14,y0+16,x1+16,y1+18],radius=34,fill=BLK)       # sombra
d.rounded_rectangle([x0-8,y0-8,x1+8,y1+8],radius=34,fill=BLK)            # borde
st.save(f'{G}/fija.png')
m=Image.new('L',(1000,618),0); ImageDraw.Draw(m).rounded_rectangle([0,0,999,617],radius=26,fill=255); m.save(f'{G}/mascara.png')
# --- placa final ---
c=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(c)
c.alpha_composite(logo,(350,150))
pill(d,540,420,'TE ESPERAMOS EL PRÓXIMO SÁBADO',IX(36),BLK,(255,255,255),outline=BLK,padx=24,pady=10)
center(d,560,'SÁBADO',AB(130),BLK); center(d,700,'DE GLORIAS',AB(130),BLK)
center(d,810,'Música del recuerdo con Charly Moreno',IS(40),BLK)
pill(d,540,930,'SÁBADOS DE 14 A 18 H',AB(58),LIME,BLK,padx=34,pady=18)
d.rounded_rectangle([110,1050,970,1560],radius=36,fill=BLK)
center(d,1120,'RADIO',IX(36),(200,200,200)); center(d,1185,'LV7 RADIO TUCUMÁN',AB(60),(255,255,255)); center(d,1250,'FM 102.7 · AM 930',IX(42),LIME)
d.line([220,1315,860,1315],fill=(70,70,70),width=3)
center(d,1380,'EN VIVO POR KICK',IX(36),(200,200,200)); center(d,1460,'RadioTV_ok',AB(78),LIME)
c.save(f'{G}/placa.png')
print('ok',uw)
