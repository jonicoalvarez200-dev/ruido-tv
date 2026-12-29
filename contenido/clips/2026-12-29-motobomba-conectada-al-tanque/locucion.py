"""Genera la locución (voz masculina argentina, gratuita) y los tiempos de cada palabra.
Uso: python3 locucion.py CARPETA_DE_TRABAJO"""
import asyncio, json, os, sys, pathlib
import certifi
if os.environ.get("SSL_CERT_FILE"): certifi.where = lambda: os.environ["SSL_CERT_FILE"]
import edge_tts
W = pathlib.Path(sys.argv[1]); G = json.load(open(pathlib.Path(__file__).parent / "guion.json"))
async def main():
    for g in G:
        words = []
        c = edge_tts.Communicate(g["voz"], "es-AR-TomasNeural", rate="-4%", boundary="WordBoundary")
        with open(W / f"{g['id']}.mp3", "wb") as f:
            async for ch in c.stream():
                if ch["type"] == "audio": f.write(ch["data"])
                elif ch["type"] == "WordBoundary":
                    words.append([ch["offset"]/1e7, ch["duration"]/1e7, ch["text"]])
        json.dump(words, open(W / f"{g['id']}.json", "w"), ensure_ascii=False)
asyncio.run(main())
