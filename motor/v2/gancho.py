# Motor v2 · nota do gancho e do roteiro (0 a 100, mínimo 70). Regras em ROTEIRO.md.
import re
PPS = 2.8
TIQUES = ["here's the thing", "but here's where it gets", "let's dive in", "buckle up", "in this video", "welcome to", "welcome back", "today we", "hey guys", "what if i told you", "spoiler alert", "little did they know"]
INVEST = ["you should buy", "you should sell", "buy the stock", "sell the stock", "good investment", "invest in", "price target"]
VIRADA = ["but ", "then ", "instead", "until", "except", "yet ", "however", "suddenly", "the problem", "the twist"]
FORTE = ["kill", "died", "dead", "bankrupt", "collapse", "lost", "destroy", "fraud", "fatal", "vanish", "fell", "broke", "crash", "fired", "secret", "lie", "wrong", "refused", "laughed", "worthless", "gone", "never"]
def frases(t): return [x.strip() for x in re.split(r"(?<=[.!?])\s+", t.strip()) if x.strip()]
def avalia(blocos, tipo, sb=None):
    txt = " ".join(t for _, t in blocos); low = txt.lower(); F = frases(txt); n = len(txt.split()); p1 = F[0]; tres = " ".join(txt.split()[:int(3 * PPS)]).lower()
    R = []; add = lambda pts, ok, nome: R.append((pts, bool(ok), nome))
    add(20, len(p1.split()) <= 12, f"1ª frase com até 12 palavras (tem {len(p1.split())})")
    add(25, any(k in p1.lower() for k in FORTE) or re.search(r"\d|\?|\$|hundred|thousand|million|billion", p1) , "1ª frase traz conflito, número ou pergunta")
    add(15, not any(k in tres for k in TIQUES) and re.search(r"\b[A-Z][a-zA-Z.&']+|\byou\b", p1), "começa pelo assunto, sem saudação nem apresentação")
    q15 = " ".join(txt.split()[:int(15 * PPS)]).lower(); add(15, "?" in q15 or any(k in q15 for k in VIRADA), "contradição ou pergunta central em até 15 s")
    w = low.split(); bl = [" ".join(w[i:i + int(30 * PPS)]) + " " for i in range(0, max(1, n - 30), int(30 * PPS))]
    add(15, all(any(k in b for k in VIRADA) or "?" in b for b in bl), "uma virada a cada 30 s")
    t = [k for k in TIQUES if k in low]; add(10, not t, "sem frases de IA" + (f": {t}" if t else ""))
    nota = sum(p for p, ok, _ in R if ok); bloqueios = []
    inv = [k for k in INVEST if k in low]
    if inv: bloqueios.append(f"parece dica de investimento: {inv}")
    d = n / PPS
    if tipo == "short" and n < 190: bloqueios.append(f"curto demais para um short de 1 min ({n} palavras, mínimo 190)")
    if tipo == "longo" and n < 1900: bloqueios.append(f"curto demais para um longo de 10 min ({n} palavras, mínimo 1.900)")
    if sb:
        c = sb["cenas"][0]; v = c.get("gancho") or c["tipo"] == "anima"; R.append((0, v, "algo escrito na tela desde o 1º quadro"))
        if not v: bloqueios.append("a 1ª cena não tem gancho escrito (campo \"gancho\") nem animação")
    print(f"Roteiro: {n} palavras, ~{d:.0f} s"); [print(f"  {'✓' if ok else '✗'} {nome} ({p})") for p, ok, nome in R]
    print(f"Nota do gancho: {nota}/100"); [print("  BLOQUEIO:", b) for b in bloqueios]
    return nota, bloqueios
