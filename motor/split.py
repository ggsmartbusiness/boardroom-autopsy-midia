# Boardroom Autopsy · tempo por palavra (alinhamento forçado com o texto do roteiro) e corte de cada gravação nos blocos
# uso (na pasta do caso): python3 ../../motor/split.py   -> audio/<bloco>.wav + audio/<bloco>.words.json
import sys, json, subprocess, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from align import align, load16
from confere import ouvir, instrucao
from bae import adur
AU = "audio"; B = dict(json.load(open("blocks.json")))
def cut(src, dst, a, e):
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", src, "-ss", f"{a:.3f}", "-to", f"{e:.3f}", "-af", "afade=t=in:d=0.02,areverse,afade=t=in:d=0.08,areverse", dst], check=True)
for name, pedido in json.load(open("tts_items.json")):
    src = f"{AU}/raw/{name}.wav"; ks = name.split("_")
    if not os.path.exists(src): print("falta", name); continue
    if all(os.path.exists(f"{AU}/{k}.words.json") for k in ks): continue
    texto = " ".join(B[k] for k in ks); pre = pedido[:pedido.find(texto)].split() if texto in pedido else []
    # o gemini-3.8-flash-tts às vezes lê em voz alta a instrução de narração: nesse caso alinha com ela junto e corta fora
    if pre and instrucao(ouvir(load16(src)[:16000 * 25])) >= 4:
        ws = align(src, " ".join(pre) + " " + texto)[len(pre):]; print(name, f"instrução lida em voz alta: cortados {ws[0][1]:.1f} s do começo", flush=True)
    else: ws = align(src, texto)
    pos = 0; total = adur(src)
    for k in ks:
        n = len(B[k].split()); seg = ws[pos:pos + n]; pos += n
        a = max(0, seg[0][1] - .1); e = seg[-1][2] + .3
        cut(src, f"{AU}/{k}.wav", a, e)
        json.dump([[w, round(x - a, 3), round(y - a, 3)] for w, x, y in seg], open(f"{AU}/{k}.words.json", "w"))
        print(name, k, f"{a:.1f}-{e:.1f}s", f"{n / (e - a) * 60:.0f} ppm", flush=True)
    print(name, "fim do texto", ws[-1][2], "fim da gravação", round(total, 1), "(sobra > 2 s = possível repetição)", flush=True)
