# Recria o fotos.js lendo as pastas dentro de "fotos" (máximo 2 pastas = 2 jogos).
# Nome da pasta = nome do jogo. Preço fica no arquivo preco.txt.
import os, json
base = os.path.dirname(os.path.abspath(__file__)); os.chdir(base)
preco = open("preco.txt", encoding="utf-8").read().strip() if os.path.exists("preco.txt") else "R$ 3,00"
exts = (".jpg", ".jpeg", ".png", ".webp")
pastas = sorted(p for p in os.listdir("fotos") if os.path.isdir(os.path.join("fotos", p)))
if len(pastas) > 2: print("Aviso: só as 2 primeiras pastas aparecem no site:", pastas[:2])
jogos = []
for p in pastas[:2]:
    arqs = sorted(f for f in os.listdir(os.path.join("fotos", p)) if f.lower().endswith(exts))
    fotos = [{"arquivo": f"fotos/{p}/{f}", "titulo": "Foto " + os.path.splitext(f)[0].replace("IMG_", "").replace("_", " "), "preco": preco} for f in arqs]
    jogos.append({"nome": p, "fotos": fotos}); print(p, "->", len(fotos), "fotos")
open("fotos.js", "w", encoding="utf-8").write("window.PRECO = " + json.dumps(preco, ensure_ascii=False) + ";\nwindow.JOGOS = " + json.dumps(jogos, ensure_ascii=False, indent=1) + ";\n")
