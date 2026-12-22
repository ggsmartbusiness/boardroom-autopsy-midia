# Motor v2 · verificador. antes(C): textos e cenas, antes de renderizar. depois(C, mp4): o arquivo final. Devolve a lista de problemas.
import re
from cenas import *
def _bate(a, b, folga=4): return min(a[2], b[2]) - max(a[0], b[0]) > folga and min(a[3], b[3]) - max(a[1], b[1]) > folga
def antes(C):
    P = []; X0, Y0, X1, Y1 = SAFE[C.fmt]
    if C.TL.missing: P.append(f"frases do storyboard que não existem no roteiro: {C.TL.missing}")
    if C.TL.fallback: P.append(f"frases com tempo estimado, não medido: {C.TL.fallback}")
    C.prepara([c["t1"] - .05 for c in C.cenas])
    for i, c in enumerate(C.cenas, 1):
        n = f"cena {i} ({c['t0']:.1f} s)"; cx = {}
        for k in ("imagem", "fundo"):
            if c.get(k) and not glob.glob(f"{C.img}/{c[k]}.*"): P.append(f"{n}: falta imagens/{c[k]}")
            if c.get(k) and c[k] not in C.cred: P.append(f"{n}: imagem {c[k]} sem crédito de licença em credits.json")
        if c["dur"] > (6 if c["tipo"] == "anima" else 4.5): P.append(f"{n}: longa, {c['dur']:.1f} s")
        if c["dur"] < .6: P.append(f"{n}: curta demais, {c['dur']:.1f} s")
        if c["tipo"] == "anima":
            for q in json.load(open(C._dir(c) + "/caixas.json")):
                cx[q["texto"]] = (q["x0"], q["y0"], q["x1"], q["y1"])
                if q["op"] < .9 and not any(it.get("risca") is not None for it in c["dados"].get("itens", [])): P.append(f"{n}: '{q['texto']}' ainda não apareceu por inteiro quando a cena acaba")
        if c.get("legenda"): cx["tarja"] = C.tarja_box(c["legenda"])[:4]
        if c.get("gancho"): s, L, x, y, h = C.gancho_layout(c["gancho"]); cx["gancho"] = (x, y, x + max(font(AB, s).getlength(" ".join(l).replace("*", "")) for l in L), y + h)
        for k, b in cx.items():
            if b[0] < X0 - 12 or b[2] > X1 + 12 or b[1] < Y0 - 12 or b[3] > Y1 + 12: P.append(f"{n}: '{k}' sai da área segura {tuple(map(int, b))}")
            if C.vert and _bate(b, LEG): P.append(f"{n}: '{k}' encosta na legenda")
        ks = list(cx)
        for a in range(len(ks)):
            for b in range(a + 1, len(ks)):
                if _bate(cx[ks[a]], cx[ks[b]], 12): P.append(f"{n}: '{ks[a]}' sobre '{ks[b]}'")
    if all(c["transicao"] == "corte" for c in C.cenas) and len(C.cenas) > 6: P.append("nenhuma transição além do corte seco")
    return P
def _ff(args): return subprocess.run(["ffmpeg", "-hide_banner", *args, "-f", "null", "-"], capture_output=True, text=True).stderr
def depois(C, mp4, legendas=True):
    from som import volume
    P = []; I = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", mp4], capture_output=True, text=True).stdout)
    v = next(x for x in I["streams"] if x["codec_type"] == "video"); a = next((x for x in I["streams"] if x["codec_type"] == "audio"), None); D = float(I["format"]["duration"])
    if (v["width"], v["height"]) != (C.W, C.H): P.append(f"tamanho {v['width']}x{v['height']}")
    if not a: return P + ["sem áudio"]
    if abs(float(v["duration"]) - float(a["duration"])) > .15: P.append(f"vídeo {v['duration']} s e áudio {a['duration']} s não batem")
    mn = {"short": 60, "longo": 600}.get(C.sb.get("tipo"), 0)
    if D <= mn: P.append(f"dura {D:.1f} s, precisa passar de {mn} s")
    e = _ff(["-i", mp4, "-vf", "blackdetect=d=0.08:pix_th=0.06:pic_th=0.985,freezedetect=n=0.0006:d=2.5", "-af", "silencedetect=n=-45dB:d=0.8"])
    for x, y in re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", e):
        if float(y) < D - .4: P.append(f"tela preta de {float(x):.1f} a {float(y):.1f} s")
    for x in re.findall(r"freeze_start: ([\d.]+)", e): P.append(f"imagem parada a partir de {float(x):.1f} s")
    for x in re.findall(r"silence_start: ([\d.]+)", e):
        if float(x) < D - 1.5: P.append(f"silêncio a partir de {float(x):.1f} s")
    lu, pk = volume(mp4)
    if abs(lu + 14) > 1.5 or pk > -.5: P.append(f"volume {lu} LUFS, pico {pk} dB (alvo -14 e abaixo de -0,5)")
    med = None
    if legendas:   # ouve o MP4 pronto e compara com o tempo de cada palavra da legenda
        from confere import ouvir; from align import load16, spoken; from legendas import grupos; import difflib
        w16 = C.tmp + "/final.wav"; subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp4, "-ac", "1", "-ar", "16000", w16], check=True)
        x = load16(w16)[:16000 * 180]; h = ouvir(x); ref = [(q, w[1]) for _, _, ws in grupos(C)[1] for w in ws for n, q in enumerate(spoken(w[0])) if n == 0 and w[1] < 180]
        d = [abs(ref[m.a + k][1] - h[m.b + k][1]) for m in difflib.SequenceMatcher(None, [r[0] for r in ref], [q[0] for q in h], autojunk=False).get_matching_blocks() for k in range(m.size)]
        if len(d) < .5 * len(ref): P.append(f"só {len(d)} de {len(ref)} palavras reconhecidas no áudio final")
        else:
            med = (float(np.median(d)), max(d), len(d), len(ref)); print(f"legenda x fala no MP4: mediana {med[0]:.2f} s, pior {med[1]:.2f} s ({len(d)} de {len(ref)} palavras ouvidas)")
            if med[0] > .12 or sum(q > .35 for q in d) > max(1, .03 * len(d)): P.append(f"legenda fora de tempo: mediana {med[0]:.2f} s, pior {med[1]:.2f} s")
    print(f"{os.path.basename(mp4)}: {v['width']}x{v['height']}, {D:.1f} s, {lu} LUFS, pico {pk} dB")
    N = 12; o = f"{C.pasta}/renders/quadros_{C.fmt}.jpg"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp4, "-vf", f"fps={N / D:.5f},scale={270 if C.vert else 480}:-1,tile=6x2", "-frames:v", "1", o], check=True); print("quadros para olhar:", o)
    return P
