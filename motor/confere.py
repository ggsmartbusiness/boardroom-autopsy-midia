# Boardroom Autopsy · confere a narração final contra o roteiro (rodar antes do render; sai com erro se houver problema)
# uso (na pasta do caso): python3 ../../motor/confere.py s1 s2 s3
# Transcreve o áudio final livremente e compara: instrução de voz lida em voz alta, trechos a mais/a menos, legenda fora de sincronia.
import sys, os, json, difflib, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from align import emissions, load16, spoken, V
I = {v: k for k, v in V.items()}
def ouvir(x):
    """transcrição livre: [(palavra, início em s), ...]"""
    out, cur, s, p = [], "", 0, -1
    for t, k in enumerate(list(emissions(x).argmax(1)) + [V["|"]]):
        if k != p and k in I:
            if I[k] == "|":
                if cur: out.append((cur.lower(), s))
                cur = ""
            else:
                if not cur: s = t * .02
                cur += I[k]
        p = k
    return out
VAZOU = {"following", "confident", "engaging", "youtube", "documentary", "narrator", "brisk", "steady", "pace", "energy", "pauses", "sentences"}
def instrucao(hyp, ate=20):
    """quantas palavras do pedido de voz aparecem no começo da gravação"""
    return len({h for h, s in hyp if s < ate} & VAZOU)
if __name__ == "__main__":
    B = dict(json.load(open("blocks.json"))); ruim = False
    for b in sys.argv[1:]:
        hyp = ouvir(load16(f"audio/{b}.wav")); w = json.load(open(f"audio/{b}.words.json")); ref = []
        for t, a, _ in w: ref += [(q, a if n == 0 else None) for n, q in enumerate(spoken(t))]
        blocos = difflib.SequenceMatcher(None, [r[0] for r in ref], [h[0] for h in hyp], autojunk=False).get_matching_blocks()
        d = [(abs(ref[m.a + q][1] - hyp[m.b + q][1]), ref[m.a + q][0], ref[m.a + q][1]) for m in blocos for q in range(m.size) if ref[m.a + q][1] is not None]
        sim = difflib.SequenceMatcher(None, "".join(r[0] for r in ref), "".join(h[0] for h in hyp), autojunk=False).ratio()
        roteiro = {r[0] for r in ref}; vaz = len(({h for h, s in hyp if s < 20} & VAZOU) - roteiro); fora = [x for x in d if x[0] > .3]
        ok = vaz < 3 and sim > .85 and len(fora) <= max(1, .02 * len(d)); ruim |= not ok
        print(f"{b}: {'OK' if ok else 'PROBLEMA'} | semelhança com o roteiro {sim:.0%} | desvio mediano {np.median([x[0] for x in d]):.2f} s | fora de sincronia: {[(x[1], round(x[2], 1)) for x in fora][:8]}"
              + (" | A VOZ LEU A INSTRUÇÃO EM VOZ ALTA" if vaz >= 3 else ""), flush=True)
    sys.exit(ruim)
