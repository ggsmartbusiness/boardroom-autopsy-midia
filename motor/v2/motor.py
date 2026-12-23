#!/usr/bin/env python3
"""Boardroom Autopsy · motor v2 (camada por cima do motor atual). Guia completo: motor/v2/MOTOR.md
  python3 motor/v2/motor.py novo AAAA-MM-DD-tema --tipo short|longo|teste [--modelo who-killed-it]
  python3 motor/v2/motor.py roteiro PASTA          confere gancho e tamanho, gera os blocos
  python3 motor/v2/motor.py aprovar PASTA roteiro|storyboard "palavras da pessoa"
  python3 motor/v2/motor.py fotos PASTA busca "termo" ... | baixa chave="Arquivo.jpg" ...
  python3 motor/v2/motor.py storyboard PASTA       folha visual para aprovação
  python3 motor/v2/motor.py voz PASTA              grava, corta, ajusta pausas e confere
  python3 motor/v2/motor.py checar PASTA [--formato 9x16|16x9]
  python3 motor/v2/motor.py render PASTA [--formato 9x16|16x9|ambos]
  python3 motor/v2/motor.py creditos PASTA"""
import sys, os, json, re, hashlib, subprocess, shutil, argparse, datetime
V2 = os.path.dirname(os.path.abspath(__file__)); MOTOR = os.path.dirname(V2); RAIZ = os.path.dirname(MOTOR); sys.path[:0] = [V2, MOTOR]
SUB = ["roteiro", "storyboard", "imagens", "videos", "audios", "legendas", "renders"]
PREFIXO = "Read the following as a confident, engaging YouTube documentary narrator. Keep a brisk, steady pace with energy and only short pauses between sentences: "
def sai(m): print("PARADO:", m); sys.exit(1)
def le_roteiro(p):
    t = open(f"{p}/roteiro/roteiro.md").read(); cab = dict(re.findall(r"^(titulo|tipo|quadro|caso):\s*(.+)$", t, re.M)); B = []
    for m in re.finditer(r"^## (\S+).*\n([\s\S]*?)(?=^## |\Z)", t, re.M):
        x = " ".join(l.strip() for l in m[2].splitlines() if l.strip() and not l.startswith((">", "#", "<!--"))); B.append([m[1], x])
    if not B or any("<" in x or not x for _, x in B): sai("roteiro.md ainda tem trecho em branco ou marcado com <...>")
    return cab, B
def marca(p, oque):
    if oque == "roteiro": x = json.dumps(le_roteiro(p)[1])
    else: x = open(f"{p}/storyboard/storyboard.json").read()
    return hashlib.sha256(x.encode()).hexdigest()[:16]
def aprovado(p, oque):
    tipo = le_roteiro(p)[0].get("tipo", "short")
    if tipo != "longo": return   # decisão de 22/12/2026: só o longo semanal espera aprovação
    f = f"{p}/aprovacoes.json"; A = json.load(open(f)) if os.path.exists(f) else {}
    if oque not in A: sai(f"falta a aprovação do {oque}. Mostre à pessoa e rode: motor.py aprovar {p} {oque} \"<palavras dela>\"")
    if A[oque]["versao"] != marca(p, oque): sai(f"o {oque} mudou depois de aprovado; mostre a versão nova à pessoa")
def ponte(p):   # os scripts atuais esperam audio/, img/ e blocks.json na pasta em que rodam
    w = f"{p}/.ponte"; os.makedirs(w, exist_ok=True)
    for a, b in (("audio", "../audios"), ("img", "../imagens"), ("blocks.json", "../roteiro/blocks.json"), ("tts_items.json", "../roteiro/tts_items.json")):
        if not os.path.islink(f"{w}/{a}"): os.symlink(b, f"{w}/{a}")
    return w
def velho(p, script, *a): return subprocess.run([sys.executable, f"{MOTOR}/{script}", *a], cwd=ponte(p)).returncode
def novo(a):
    p = f"{RAIZ}/videos/{a.pasta}"
    if os.path.exists(p): sai(f"{p} já existe")
    for s in SUB: os.makedirs(f"{p}/{s}")
    mod = a.modelo or {"longo": "longo", "teste": "teste"}.get(a.tipo, "who-killed-it"); src = f"{V2}/templates/{mod}.json"
    if not os.path.exists(src): shutil.rmtree(p); sai(f"modelo {mod} não existe; há: " + ", ".join(sorted(x[:-5] for x in os.listdir(V2 + '/templates') if x.endswith('.json'))))
    sb = json.load(open(src)); sb["tipo"] = a.tipo; json.dump(sb, open(f"{p}/storyboard/storyboard.json", "w"), indent=1, ensure_ascii=False)
    t = open(f"{V2}/templates/roteiro.md").read().replace("{TIPO}", a.tipo).replace("{QUADRO}", sb.get("quadro", "")); open(f"{p}/roteiro/roteiro.md", "w").write(t); print("criado", p)
def roteiro(a, p):
    import gancho
    cab, B = le_roteiro(p); json.dump(B, open(f"{p}/roteiro/blocks.json", "w"), indent=1, ensure_ascii=False)
    json.dump([[b, PREFIXO + t] for b, t in B], open(f"{p}/roteiro/tts_items.json", "w"), indent=1, ensure_ascii=False)
    f = f"{p}/storyboard/storyboard.json"; sb = json.load(open(f)) if os.path.exists(f) and "<" not in open(f).read() else None
    n, bl = gancho.avalia(B, cab.get("tipo", "short"), sb)
    if n < 70 or bl: sai("roteiro precisa de ajuste")
    if cab.get("tipo") == "longo": print("AGORA PARE: mostre o roteiro à pessoa e espere a aprovação.")
def sb_pronto(p):
    if "<" in open(f"{p}/storyboard/storyboard.json").read(): sai("storyboard.json ainda tem campos marcados com <...>")
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["novo", "roteiro", "aprovar", "fotos", "storyboard", "voz", "checar", "render", "creditos"]); ap.add_argument("pasta"); ap.add_argument("resto", nargs="*")
    ap.add_argument("--tipo", choices=["short", "longo", "teste"], default="short"); ap.add_argument("--modelo"); ap.add_argument("--formato", choices=["9x16", "16x9", "ambos"])
    a = ap.parse_args()
    if a.cmd == "novo": return novo(a)
    p = os.path.abspath(a.pasta if os.path.isdir(a.pasta) else f"{RAIZ}/videos/{a.pasta}")
    if not os.path.isdir(p): sai(f"não achei a pasta {a.pasta}")
    if a.cmd == "roteiro": return roteiro(a, p)
    if a.cmd == "aprovar":
        oque, fala = a.resto[0], " ".join(a.resto[1:])
        if oque not in ("roteiro", "storyboard") or not fala: sai('uso: aprovar PASTA roteiro|storyboard "palavras da pessoa"')
        f = f"{p}/aprovacoes.json"; A = json.load(open(f)) if os.path.exists(f) else {}
        A[oque] = dict(versao=marca(p, oque), fala=fala, quando=datetime.datetime.now().isoformat(timespec="minutes")); json.dump(A, open(f, "w"), indent=1, ensure_ascii=False); return print("registrado:", oque)
    if a.cmd == "fotos": sys.exit(velho(p, "commons.py", *a.resto))
    if a.cmd == "voz":
        aprovado(p, "roteiro"); aprovado(p, "storyboard"); B = [b for b, _ in json.load(open(f"{p}/roteiro/blocks.json"))]
        if velho(p, "tts.py", "tts_items.json", "audio/raw") or velho(p, "split.py") or velho(p, "tighten.py", *B): sai("a voz falhou")
        if velho(p, "confere.py", *B): sai("a narração não bate com o roteiro; apague audios/raw/<bloco>.wav e audios/<bloco>.* e grave de novo")
        return
    sb_pronto(p); from cenas import Cenas, FORMATOS
    if a.cmd == "storyboard":
        aprovado(p, "roteiro"); import storyboard as S; print("\n".join(S.folha(p)))
        if le_roteiro(p)[0].get("tipo") == "longo": print("AGORA PARE: mostre a folha à pessoa e espere a aprovação.")
        return
    tipo = le_roteiro(p)[0].get("tipo", "short"); fm = a.formato or ("16x9" if tipo == "longo" else "9x16"); fm = list(FORMATOS) if fm == "ambos" else [fm]
    if a.cmd == "creditos": return print(Cenas(p, fm[0]).credits_text([f + ".mp3" for f in json.load(open(f"{p}/storyboard/storyboard.json")).get("trilha", [])]))
    import qa; ruim = False
    for f in fm:
        C = Cenas(p, f); P = qa.antes(C); print(f"[{f}] {len(C.cenas)} cenas, {C.TOTAL:.1f} s, média {C.TOTAL / len(C.cenas):.1f} s"); [print("  PROBLEMA:", x) for x in P]
        if P: ruim = True; continue
        if a.cmd == "checar": print("  textos e cenas ok"); continue
        aprovado(p, "roteiro"); aprovado(p, "storyboard")
        if set(C.TL.ORDER) - set(C.TL.WORDS): sai("falta gravar a voz (motor.py voz)")
        import legendas, som; ass = legendas.gera(C); n = C.render(); mix = som.mixa(C); os.makedirs(p + "/renders", exist_ok=True)
        o = f"{p}/renders/{os.path.basename(p)}_{f}.mp4"; vf = "hqdn3d=2:2:3:3" + (f",ass={ass}:fontsdir={RAIZ}/canal/fonts" if ass else ""); br = "5M" if C.vert else "4M"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "24", "-i", f"{C.tmp}/quadros/f%05d.jpg", "-i", mix, "-vf", vf, "-c:v", "libx264", "-preset", "fast", "-b:v", br, "-maxrate", "8M", "-bufsize", "12M",
                        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "320k", "-aac_pns", "0", "-aac_tns", "0", "-t", f"{n / 24:.3f}", "-movflags", "+faststart", o], check=True)
        shutil.rmtree(f"{C.tmp}/quadros"); P = qa.depois(C, o); [print("  PROBLEMA:", x) for x in P]; print(o, "OK" if not P else "COM PROBLEMAS"); ruim |= bool(P)
    sys.exit(ruim)
if __name__ == "__main__": main()
