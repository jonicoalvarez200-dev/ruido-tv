import json,re,difflib,unicodedata
C=["41 grados. Eso marcaban los termómetros este martes, a las 5 de la tarde, en el sur y el este de Tucumán.",
"En Viclos, departamento Leales: 41,4. En Monte Toro, Graneros: 41,1. Y en Casas Viejas, La Cocha, 40 y medio. Son datos de las estaciones de la Obispo Colombres.",
"¿Y hasta cuándo sigue? El miércoles será otro día bravo: puede llegar a los 41 grados. El jueves, en Nochebuena, afloja un poco. Y el sábado, con la lluvia, bajaría a 26.",
"Un calor así no es solo una molestia. Es un riesgo para el que trabaja al sol, para el que entrena, y para la persona mayor que está sola en su casa.",
"El cuerpo avisa: mucha sed, mareos, dolor de cabeza. Si te pasa, frená, andá a la sombra y tomá agua.",
"Pero si alguien está confundido, se desmaya o tiene la piel ardiendo, puede ser un golpe de calor. Llamá al 107. Y mientras llega la ayuda, enfrialo: agua fresca en el cuerpo, paños mojados y aire.",
"Estos días, hacé algo simple: golpeale la puerta a tu vecino, y preguntale si tiene agua, y si está bien.",
"RUIDO TV. Hacemos ruido."]
nz=lambda s:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',s.lower()))
W=json.load(open('voz/ruido2.json'));a=[nz(w[2]) for w in W];tk=[(w,i) for i,s in enumerate(C) for w in s.split()];b=[nz(w) for w,_ in tk];t=[None]*len(tk)
for o in difflib.SequenceMatcher(None,b,a,autojunk=False).get_opcodes():
    m=o[2]-o[1]
    if o[0]=='equal':
        for k in range(m): t[o[1]+k]=W[o[3]+k][:2]
    elif o[0]=='replace':
        s,e=W[o[3]][0],W[o[4]-1][1]
        for k in range(m): t[o[1]+k]=[s+(e-s)*k/m,s+(e-s)*(k+1)/m]
    if o[0]!='equal': print(o[0],b[o[1]:o[2]],a[o[3]:o[4]])
for k in range(len(t)):
    if t[k] is None: t[k]=[t[k-1][1],t[k-1][1]+.15]
out=[[w,round(t[k][0],2),round(t[k][1],2),i] for k,(w,i) in enumerate(tk)];json.dump(out,open('site/w_r2.json','w'),ensure_ascii=False)
print([next(o[1] for o in out if o[3]==i) for i in range(8)],out[-1])
