"""Arma los créditos de las imágenes de cada video, para pegar como comentario en YouTube.

Uso: python3 creditos.py plan.json <carpeta_imagenes> <salida.md>
Lee inserts.json (al lado de plan.json) y los <clave>.json que dejó buscar_imagenes.py.
Los créditos NO van dentro del video: solo en el comentario fijado.
"""
import json, os, sys

plan = json.load(open(sys.argv[1]))
insertos = json.load(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "inserts.json")))
carpeta, salida = sys.argv[2], sys.argv[3]

fichas = {}
for f in os.listdir(carpeta):
    if f.endswith(".json") and not f.startswith("queries"):
        try:
            for d in json.load(open(os.path.join(carpeta, f))):
                fichas[d["archivo"]] = d
        except (ValueError, KeyError, TypeError):
            pass


def tramos(item):
    if "tramos" in item:
        return [t[:3] for t in item["tramos"]]
    return [t[:3] for b in item["bloques"] for t in b["tramos"]]


lineas = ["# Créditos de imágenes para los comentarios de YouTube", "",
          "Pegar como **comentario fijado** en cada video. En el video no se aclara nada.",
          "Todas las imágenes salen de Wikimedia Commons con licencia libre o dominio público.", ""]
for item in plan:
    usadas = []
    for clip, a, b in tramos(item):
        for ia, ib, img in insertos.get(clip, []):
            if min(b, ib) - max(a, ia) >= 0.3 and img not in usadas:
                usadas.append(img)
    lineas += [f"## {item['archivo']}", ""]
    if not usadas:
        lineas += ["(sin imágenes de terceros)", ""]
        continue
    lineas += ["```", "📷 Créditos de las imágenes (Wikimedia Commons):"]
    for img in usadas:
        d = fichas.get(img)
        if not d:
            lineas.append(f"- {img}: FALTA FICHA")
            continue
        titulo = d["titulo"].replace("File:", "").rsplit(".", 1)[0]
        autor = d["autor"] or "autor no indicado"
        mitad = len(autor) // 2
        if len(autor) % 2 == 0 and autor[:mitad] == autor[mitad:]:  # Commons a veces lo repite
            autor = autor[:mitad]
        autor = autor.replace("Unknown author", "autor desconocido")
        lineas.append(f"- \"{titulo}\" — {autor} — {d['licencia']} — {d['enlace']}")
    lineas += ["```", ""]
open(salida, "w").write("\n".join(lineas))
print("ok", salida)
