# Boardroom Autopsy · tempo por palavra (alinhamento forçado com o texto do roteiro) e corte de cada gravação nos blocos
# uso (na pasta do caso): python3 ../../motor/split.py   -> audio/<bloco>.wav + audio/<bloco>.words.json
import sys, json, subprocess, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from align import align
from bae import adur
AU = "audio"; B = dict(json.load(open("blocks.json")))
def cut(src, dst, a, e):
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", src, "-ss", f"{a:.3f}", "-to", f"{e:.3f}", "-af", "afade=t=in:d=0.02,areverse,afade=t=in:d=0.08,areverse", dst], check=True)
for name, _ in json.load(open("tts_items.json")):
    src = f"{AU}/raw/{name}.wav"; ks = name.split("_")
    if not os.path.exists(src): print("falta", name); continue
    if all(os.path.exists(f"{AU}/{k}.words.json") for k in ks): continue
    ws = align(src, " ".join(B[k] for k in ks)); pos = 0; total = adur(src)
    for k in ks:
        n = len(B[k].split()); seg = ws[pos:pos + n]; pos += n
        a = max(0, seg[0][1] - .1); e = seg[-1][2] + .3
        cut(src, f"{AU}/{k}.wav", a, e)
        json.dump([[w, round(x - a, 3), round(y - a, 3)] for w, x, y in seg], open(f"{AU}/{k}.words.json", "w"))
        print(name, k, f"{a:.1f}-{e:.1f}s", f"{n / (e - a) * 60:.0f} ppm", flush=True)
    print(name, "fim do texto", ws[-1][2], "fim da gravação", round(total, 1), "(sobra > 2 s = possível repetição)", flush=True)
