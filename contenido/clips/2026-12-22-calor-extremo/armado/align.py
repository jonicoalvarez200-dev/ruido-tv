import json,difflib,re,sys
C=["El Servicio Meteorológico Nacional mantiene la alerta amarilla para gran parte de la provincia. El lunes, en la capital, la sensación térmica llegó a los 48 grados.",
"Y este martes, a las 12 y media, las estaciones de la Obispo Colombres ya marcaban 39 grados en el norte, en Benjamín Paz, y 38 en el sur, en La Cocha.",
"El miércoles sigue el calor: la máxima estaría entre 37 y 41 grados. En Nochebuena empieza a bajar, y el sábado llega el alivio, con 26 grados y tormentas.",
"Atención: para la noche de este martes también hay alerta amarilla por tormentas, con posible granizo y ráfagas de hasta 90 kilómetros por hora.",
"¿Cómo te cuidás? Tomá un vaso de agua por hora, aunque no tengas sed. Evitá el sol de 11 a 17. Usá ropa liviana y clara. Y evitá el alcohol y las bebidas azucaradas.",
"Cuidá a los más vulnerables: bebés, mayores de 65 y personas con enfermedades crónicas. Y nunca dejes a nadie dentro de un auto cerrado, tampoco a tu mascota.",
"Dolor de cabeza, mareos, náuseas o debilidad son señales de alerta. Si hay confusión, desmayo o la piel muy caliente, puede ser un golpe de calor. Es una emergencia.",
"Llamá al 107. Llevá a la persona a la sombra, mojala con agua fresca y dale aire. Si está confundida o desmayada, no le des nada de tomar."]
T={'ruido':["Tucumán está bajo alerta por calor extremo. Te contamos qué se viene y cómo cuidarte."]+C+["Cuidate, cuidá a los tuyos y compartí este video. RUIDO TV. Hacemos ruido."],
'bomberos':["Alerta por calor extremo en Tucumán. Desde Bomberos Voluntarios de Yerba Buena te contamos cómo cuidarte."]+C+["Si necesitás a los bomberos, llamá al 100, o a la guardia: 381-425-2670. Si no es una emergencia, no ocupes la línea. Bomberos Voluntarios de Yerba Buena. ¡Estamos aquí!"]}
import unicodedata
def nz(s): return re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',s.lower()))
for n,segs in T.items():
    W=json.load(open(f'voz/{n}.json'));a=[nz(w[2]) for w in W]
    toks=[(w,i) for i,s in enumerate(segs) for w in s.split()];b=[nz(w) for w,_ in toks]
    t=[None]*len(toks)
    for o in difflib.SequenceMatcher(None,b,a,autojunk=False).get_opcodes():
        if o[0]=='delete': continue
        if o[0]=='equal':
            for k in range(o[2]-o[1]): t[o[1]+k]=W[o[3]+k][:2]
        elif o[0]=='replace':
            s,e=W[o[3]][0],W[o[4]-1][1];m=o[2]-o[1]
            for k in range(m): t[o[1]+k]=[s+(e-s)*k/m,s+(e-s)*(k+1)/m]
    for k in range(len(t)):
        if t[k] is None: p=t[k-1][1] if k else 0; t[k]=[p,p+.15]
    out=[[w,round(t[k][0],2),round(t[k][1],2),i] for k,(w,i) in enumerate(toks)]
    print(n,sum(x is None for x in t),[next(o[1] for o in out if o[3]==i) for i in range(len(segs))]);bad=[(b[k],) for k in range(len(b)) if b[k] not in a];print(bad)
    json.dump(out,open(f'site/w_{n}.json','w'),ensure_ascii=False)
