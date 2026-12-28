"""Arma el video vertical de la motobomba.
Uso: python3 armar_video.py CARPETA_DE_TRABAJO [segundo_de_prueba ...]
La carpeta tiene: escudo.jpg, motor.jpg, palancas.jpg, llaves.jpg, bomba.png, agua/, manos/, agua.wav
y lo que genera locucion.py."""
import json, math, pathlib, subprocess, sys
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter
A = pathlib.Path(__file__).resolve().parent; W = pathlib.Path(sys.argv[1])
FU = A.parents[2] / "assets/fuentes"; VW, VH, FPS = 1080, 1920, 30
ROJO, AMAR, CEL, NEG, BLA = (214,0,0), (255,238,0), (19,157,255), (12,12,14), (255,255,255)
ANTES, DESPUES = .25, .40
G = json.load(open(A / "guion.json"))
def F(n, s): return ImageFont.truetype(str(FU / {"b":"ArchivoBlack-Regular.ttf","i":"Inter-ExtraBold.ttf"}[n]), s)

# ---------- tiempos
def dur_audio(f): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(f)]))
t0 = 0
for g in G:
    toks = g["voz"].split(); wb = json.load(open(W / f"{g['id']}.json"))
    assert len(toks) == len(wb), (g["id"], len(toks), len(wb))
    g["pal"] = [(ANTES+b[0], ANTES+b[0]+b[1], t) for b, t in zip(wb, toks)]
    fin = g["pal"][-1][1]
    g["n"] = round((fin + DESPUES + (1.6 if g["id"]=="cierre" else 0)) * FPS); g["dur"] = g["n"]/FPS
    g["t0"] = t0; t0 += g["dur"]
TOTAL = t0
def cuando(g, palabra, k=0):
    return [p[0] for p in g["pal"] if palabra in p[2].lower()][k]

# ---------- planos: (desde_palabra, imagen, vista inicial, vista final) ; vista = (cx, cy, alto) en px de la foto a 1500 de lado corto
# marcas: (desde, hasta, x, y, radio, texto, (dx,dy) del cartel en pantalla, flecha 'izq'/'der'/None, color)
P = {
 "gancho": dict(planos=[(None,"agua")]),
 "vacio": dict(planos=[(None,"manos")]),
 "ubicar": dict(planos=[(None,"motor",(800,900,1950),(840,850,1700))],
   marcas=[("nafta",None,1250,95,130,"NAFTA",(-30,190),None,AMAR)]),
 "mangueras": dict(planos=[(None,"llaves",(620,640,1150),(600,640,1080)),("descarga","bomba",(760,1030,1500),(780,1040,1420)),("abrazaderas","llaves",(1210,1170,660),(1210,1175,630))],
   marcas=[("succión","descarga",505,590,110,"SUCCIÓN",(90,-190),None,AMAR),("descarga","abrazaderas",985,1120,130,"DESCARGA",(-150,-260),None,AMAR),("abrazaderas",None,1240,1255,72,"ABRAZADERA",(-150,-320),None,AMAR)]),
 "cebar": dict(planos=[(None,"bomba",(540,960,1920),(500,1000,1150))],
   marcas=[("tapón",None,460,970,85,"TAPÓN DE CARGA DE AGUA",(80,-230),None,AMAR)]),
 "llaves": dict(planos=[(None,"llaves",(950,850,1330),(950,850,1300))],
   marcas=[("cruzada,","línea",750,628,160,"CERRADA",(40,310),None,(255,60,60)),("cruzada,","línea",1165,1050,160,"CERRADA",(-250,-290),None,(255,60,60)),
           ("línea","arrancás",750,628,160,"ABIERTA: EN LÍNEA",(170,310),"giro_h",(60,230,90)),("línea","arrancás",1165,1050,160,"",(0,0),"giro_v",(60,230,90)),
           ("arrancás",None,750,628,160,"LAS DOS CERRADAS = EN VACÍO",(170,310),None,(255,60,60)),("arrancás",None,1165,1050,160,"",(0,0),None,(255,60,60))]),
 "nafta": dict(planos=[(None,"palancas",(660,930,1500),(620,960,1000))],
   marcas=[("palanca",None,685,1010,75,"COMBUSTIBLE: ABIERTO",(-60,250),"der",(60,230,90))]),
 "cebador": dict(planos=[(None,"palancas",(620,930,1050),(600,930,950))],
   marcas=[("palanca",None,655,930,75,"CEBADOR: MOTOR FRÍO",(-60,-250),"izq",AMAR)]),
 "contacto": dict(planos=[(None,"motor",(850,760,1400),(850,750,1300)),("contacto","motor",(1250,800,1150),(1250,800,1050))],
   marcas=[("acelerador","contacto",765,650,90,"ACELERADOR A LA MITAD",(120,-210),None,AMAR),("contacto",None,1440,790,85,"CONTACTO: ON",(-150,220),None,(60,230,90))]),
 "cuerda": dict(planos=[(None,"palancas",(800,1050,1700),(850,1130,1350))],
   marcas=[("cuerda",None,880,1215,175,"CUERDA DE ARRANQUE",(0,-280),None,AMAR)]),
 "regular": dict(planos=[(None,"palancas",(620,930,1050),(640,910,1000)),("acelerá","motor",(800,700,1300),(800,680,1200))],
   marcas=[("cebador","acelerá",655,930,75,"CEBADOR: ABIERTO",(-60,-250),"der",(60,230,90)),("acelerá",None,765,650,90,"ACELERADOR",(60,-210),None,AMAR)]),
 "control": dict(planos=[(None,"agua")]),
 "enfriar": dict(planos=[(None,"motor",(850,850,1600),(850,850,1750))]),
 "apagar": dict(planos=[(None,"motor",(850,760,1400),(850,750,1300)),("contacto","motor",(1250,800,1150),(1250,800,1050)),("cerrá","palancas",(620,960,1050),(620,960,1000)),("vaciá","bomba",(540,1050,1500),(520,1080,1350))],
   marcas=[("acelerador","contacto",765,650,90,"1 · AL MÍNIMO, 1 MINUTO",(130,-210),None,AMAR),("contacto","cerrá",1440,790,85,"2 · CONTACTO: OFF",(-190,220),None,(255,60,60)),
           ("cerrá","vaciá",685,1010,75,"3 · COMBUSTIBLE: CERRADO",(-60,250),"izq",(255,60,60)),("vaciá",None,470,1200,200,"4 · VACIAR LA BOMBA",(80,-330),None,CEL)]),
 "cierre": dict(planos=[(None,"agua")]),
}
_c = {}
def foto(n):
    if n not in _c:
        im = ImageOps.exif_transpose(Image.open(W / (n + (".png" if n=="bomba" else ".jpg")))).convert("RGB")
        base = 1080 if n == "bomba" else 1500
        _c[n] = (im, min(im.size)/base)
    return _c[n]
def escudo(h):
    k = ("esc", h)
    if k not in _c:
        im = Image.open(W/"escudo.jpg").convert("RGB")
        m = im.copy()
        for p in [(0,0),(im.width-1,0),(0,im.height-1),(im.width-1,im.height-1)]: ImageDraw.floodfill(m, p, (255,0,255), thresh=40)
        a = np.array(m); al = np.where((a==[255,0,255]).all(2), 0, 255).astype("uint8")
        im.putalpha(Image.fromarray(al).filter(ImageFilter.MinFilter(3))); im = im.crop(im.getbbox())
        _c[k] = im.resize((round(im.width*h/im.height), h), Image.LANCZOS)
    return _c[k]
def suave(x): x = max(0, min(1, x)); return x*x*(3-2*x)
def encaja(d, txt, n, s, ancho):
    while d.textlength(txt, font=F(n,s)) > ancho: s -= 2
    return F(n,s)

def cuadro(g, i):
    t = i/FPS; c = P[g["id"]]; ini = [0 if p[0] is None else cuando(g,p[0])-.1 for p in c["planos"]]+[g["dur"]]
    k = max(j for j in range(len(c["planos"])) if ini[j] <= t); pl = c["planos"][k]; f = (t-ini[k])/(ini[k+1]-ini[k])
    if pl[1] in ("agua","manos"):
        n = len(list((W/pl[1]).iterdir())); im = Image.open(W/pl[1]/f"{1+min(n-1,int(f*(n-1))):04d}.jpg").convert("RGB"); vista = None
    else:
        src, esc = foto(pl[1]); e = suave(f); cx, cy, h = [a+(b-a)*e for a,b in zip(pl[2],pl[3])]
        iw, ih = src.width/esc, src.height/esc; h = min(h, ih, iw*16/9); w = h*9/16
        x0 = max(0,min(iw-w, cx-w/2)); y0 = max(0,min(ih-h, cy-h/2)); vista = (x0,y0,VH/h)
        im = src.resize((VW,VH), Image.BICUBIC, box=(x0*esc,y0*esc,(x0+w)*esc,(y0+h)*esc))
    if g["id"] == "cierre": return cierre(im, g, t)
    alerta = g["id"] in ("vacio","control","enfriar")
    im = Image.composite(im, Image.new("RGB",(VW,VH),NEG), sombra())
    d = ImageDraw.Draw(im, "RGBA")
    # marcas
    for a,b,x,y,r,txt,(dx,dy),fl,col in c.get("marcas",[]):
        ta = cuando(g,a); tb = cuando(g,b) if b else 99
        if not (ta <= t < tb) or vista is None: continue
        q = suave((t-ta)/.25); sx,sy,rr = (x-vista[0])*vista[2], (y-vista[1])*vista[2], r*vista[2]*(1.5-.5*q)+4*math.sin((t-ta)*6)
        for g2,cc in ((20,(0,0,0,170)),(11,col+(255,))): d.ellipse([sx-rr-g2/2,sy-rr-g2/2,sx+rr+g2/2,sy+rr+g2/2], outline=cc, width=g2)
        if fl in ("izq","der"):
            s = -1 if fl=="izq" else 1; mv = 14*math.sin((t-ta)*7); x1 = sx+s*(rr+30+mv); x2 = x1+s*130
            for e2,cc in ((14,(0,0,0,190)),(0,col+(255,))):
                d.line([x1-s*e2/2,sy,x2,sy], fill=cc, width=26+e2); d.polygon([(x2-s*e2/2,sy-44-e2),(x2-s*e2/2,sy+44+e2),(x2+s*(62+e2),sy)], fill=cc)
        if fl in ("giro_h","giro_v"):   # posición abierta: manija en línea con el caño
            L = rr*.85; seg = [sx-L,sy,sx+L,sy] if fl=="giro_h" else [sx,sy-L,sx,sy+L]
            d.line(seg, fill=(0,0,0,190), width=58); d.line(seg, fill=col+(255,), width=42)
        if txt:
            fo = encaja(d, txt, "b", 46, 900); tw = d.textlength(txt, font=fo); bw = tw+56
            bx = max(30+bw/2, min(VW-30-bw/2, sx+dx)); by = max(470, min(1330, sy+dy))
            borde = by+42 if by < sy else by-42; ang = math.atan2(borde-sy, bx-sx)
            d.line([sx+rr*math.cos(ang), sy+rr*math.sin(ang), bx, borde], fill=col+(255,), width=9)
            d.rounded_rectangle([bx-bw/2,by-42,bx+bw/2,by+42], 20, fill=NEG+(235,), outline=col+(255,), width=6)
            d.text((bx,by), txt, font=fo, fill=BLA, anchor="mm")
    # carteles de alerta
    if g["id"] == "vacio":
        for pal, y, txt in (("recalienta",1080,"SE RECALIENTA"),("rompe",1190,"SE ROMPE EL SELLO")):
            ta = cuando(g,pal)
            if t >= ta:
                q = suave((t-ta)/.2); fo = F("b",60); bw = d.textlength(txt,font=fo)+170; x0 = 60-(1-q)*700
                d.rounded_rectangle([x0,y-48,x0+bw,y+48],18,fill=ROJO+(240,)); d.text((x0+120,y),txt,font=fo,fill=BLA,anchor="lm")
                for z in (1,-1): d.line([x0+38,y-24*z,x0+86,y+24*z],fill=AMAR,width=13)
    # cabecera
    ent = 1 if g["id"]=="gancho" else suave(t/.3); X0 = 40
    es = escudo(250); d.rounded_rectangle([X0+100,165,VW-40,375], 26, fill=(ROJO if alerta or g["id"] in("gancho","cebar") else NEG)+(238,))
    d.rectangle([X0+215,361,VW-66,375], fill=AMAR if alerta or g["id"]=="gancho" else CEL)
    im.paste(es,(X0,145),es); tx = X0+es.width+26-(1-ent)*40; anc = VW-60-(X0+es.width+26)
    if g["paso"]:
        d.text((tx,222), g["paso"], font=encaja(d,g["paso"],"i",38,anc), fill=AMAR+(int(255*ent),), anchor="lm")
        lin = [g["titulo"]] if d.textlength(g["titulo"],font=F("b",50)) <= anc else None; y = 300
    else: lin, y = None, 265
    if lin: d.text((tx,y), lin[0], font=encaja(d,lin[0],"b",64,anc), fill=BLA+(int(255*ent),), anchor="lm")
    else:
        ws = g["titulo"].split(); m = min(range(1,len(ws)), key=lambda j: abs(len(" ".join(ws[:j]))-len(" ".join(ws[j:]))))
        l2 = [" ".join(ws[:m])," ".join(ws[m:])]; fo = min((encaja(d,l,"b",48 if g["paso"] else 62,anc) for l in l2), key=lambda z:z.size)
        for j,l in enumerate(l2): d.text((tx,y-fo.size*.56+j*fo.size*1.12), l, font=fo, fill=BLA+(int(255*ent),), anchor="lm")
    subt(d, g, t); return im

def sombra():
    if "s" not in _c:
        y = np.arange(VH); a = np.ones(VH); a -= .55*np.clip((420-y)/420,0,1); a -= .35*np.clip((y-1250)/350,0,1)
        _c["s"] = Image.fromarray(np.repeat((a*255).astype("uint8")[:,None],VW,1))
    return _c["s"]
def bloques(g):
    out, cur = [], []
    for p in g["pal"]:
        if cur and len(" ".join(x[2] for x in cur+[p])) > 38:
            sig = []
            while len(cur) > 1 and len(cur[-1][2]) <= 3: sig.insert(0, cur.pop())   # no dejar "de", "la" colgando
            out.append(cur); cur = sig
        cur.append(p)
        if p[2][-1] in ".:" or (p[2][-1]=="," and len(" ".join(x[2] for x in cur))>20): out.append(cur); cur = []
    return out+([cur] if cur else [])
def subt(d, g, t, y=1500):
    bl = bloques(g); act = [b for b in bl if b[0][0]-.08 <= t]
    if not act: return
    b = act[-1]; fo = F("i",62); an = lambda l: d.textlength(" ".join(p[2] for p in l),font=fo)
    lin = [b]
    if an(b) > 900: j = min(range(1,len(b)), key=lambda j: max(an(b[:j]),an(b[j:]))); lin = [b[:j],b[j:]]
    esp = d.textlength(" ",font=fo)
    for j,l in enumerate(lin):
        x = VW/2 - d.textlength(" ".join(p[2] for p in l),font=fo)/2; yy = y+j*78
        for p in l:
            on = p[0]-.04 <= t < p[1]+.12
            d.text((x,yy),p[2],font=fo,fill=AMAR if on else BLA,anchor="lm",stroke_width=7,stroke_fill=(0,0,0)); x += d.textlength(p[2],font=fo)+esp
def cierre(im, g, t):
    im = Image.blend(im.resize((108,192)).filter(ImageFilter.GaussianBlur(3)).resize((VW,VH),Image.BICUBIC), Image.new("RGB",(VW,VH),NEG), .62)
    d = ImageDraw.Draw(im,"RGBA"); q = suave(t/.4); es = escudo(820); y = 230-round((1-q)*40); im.paste(es,((VW-es.width)//2,y),es)
    for pal,yy,txt,col in (("agua",1160,"PRIMERO EL AGUA,",CEL),("motor",1262,"DESPUÉS EL MOTOR",AMAR)):
        if t >= cuando(g,pal)-.45: d.text((VW/2,yy),txt,font=F("b",82),fill=col,anchor="mm",stroke_width=8,stroke_fill=(0,0,0))
    if t >= cuando(g,"bomberos")-.1:
        d.rounded_rectangle([90,1370,VW-90,1540],26,fill=ROJO+(245,)); d.text((VW/2,1420),"BOMBEROS VOLUNTARIOS",font=F("b",56),fill=BLA,anchor="mm"); d.text((VW/2,1492),"YERBA BUENA · TUCUMÁN",font=F("b",46),fill=AMAR,anchor="mm")
    return im

def parte(a):
    k,i0,i1 = a; g = G[k]; out = W/f"p_{k:02d}_{i0:04d}.mp4"
    p = subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{VW}x{VH}","-r",str(FPS),"-i","-","-threads","1","-c:v","libx264","-preset","veryfast","-crf","26","-pix_fmt","yuv420p",str(out)],stdin=subprocess.PIPE)
    for i in range(i0,i1): p.stdin.write(cuadro(g,i).tobytes())
    p.stdin.close(); assert p.wait()==0; return out
def audio():
    sr = 48000; mix = np.zeros(int(TOTAL*sr)+sr, np.float32)
    leer = lambda f: np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",str(f),"-ac","1","-ar",str(sr),"-f","f32le","-"]),np.float32).copy()
    ag = leer(W/"agua.wav"); ag *= .1/np.sqrt((ag**2).mean()); x = sr//2; r = np.linspace(0,1,x)
    vuelta = ag[x:].copy(); vuelta[-x:] = vuelta[-x:]*np.sqrt(1-r)+ag[:x]*np.sqrt(r)   # bucle sin salto
    for g in G:
        v = leer(W/f"{g['id']}.mp3"); v *= .12/np.sqrt((v[np.abs(v)>.01]**2).mean()); a = int((g["t0"]+ANTES)*sr); v = v[:max(0,len(mix)-a)]; mix[a:a+len(v)] += v
        if g["id"] in ("gancho","control","cierre"):   # sonido real del agua, bien bajito
            n = int(g["dur"]*sr); s = np.resize(vuelta,n)*.17; f = int(.35*sr); s[:f] *= np.linspace(0,1,f); s[-f:] *= np.linspace(1,0,f); a = int(g["t0"]*sr); mix[a:a+n] += s
    p = subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(sr),"-ac","1","-i","-","-t",str(TOTAL),"-af","loudnorm=I=-15:TP=-1.5:LRA=11","-ar",str(sr),"-ac","2",str(W/"mezcla.wav")],input=mix.tobytes()); assert p.returncode==0
if __name__ == "__main__":
    print("duración", round(TOTAL,1))
    if len(sys.argv) > 2:
        ts = [float(x) for x in sys.argv[2:]]; ims = []
        for t in ts:
            g = [g for g in G if g["t0"]<=t][-1]; ims.append(cuadro(g,min(g["n"]-1,int((t-g["t0"])*FPS))).resize((432,768)))
        cols = 5; h = Image.new("RGB",(432*cols,768*math.ceil(len(ims)/cols)))
        for j,m in enumerate(ims): h.paste(m,(432*(j%cols),768*(j//cols)))
        h.save(W/"prueba.png"); sys.exit()
    tr = [(k,i,min(i+90,g["n"])) for k,g in enumerate(G) for i in range(0,g["n"],90)]
    with Pool(4) as p: ps = p.map(parte,tr,chunksize=1)
    (W/"lista.txt").write_text("".join(f"file '{x}'\n" for x in ps)); audio()
    subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",str(W/"lista.txt"),"-i",str(W/"mezcla.wav"),"-c:v","copy","-c:a","aac","-b:a","192k","-movflags","+faststart",str(W/"motobomba-bomberos-yerba-buena-v1.mp4")],check=True)
