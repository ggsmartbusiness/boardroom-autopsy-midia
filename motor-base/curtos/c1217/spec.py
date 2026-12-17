QUADRO = "mapa"
TEXT = open(__file__.replace("spec.py", "text.txt")).read()
KEYS = ["cem", "quatrocentos", "caravana", "hebrom", "siquém", "dotã", "rota", "comércio", "poço", "vinte", "prata", "gaza", "sinai", "hórus", "nilo", "escravo", "faraó", "amanhã"]
TAIL = 2.6
HEB, SIQ, DOT, GIL, GAZA, DELTA = [35.10, 31.53], [35.28, 32.21], [35.20, 32.42], [35.95, 32.45], [34.45, 31.50], [31.85, 30.80]
COAST = [DOT, [34.98, 32.44], [34.78, 32.08], [34.56, 31.68], GAZA, [33.80, 31.13], [33.0, 31.06], [32.35, 30.98], DELTA]
CRED_BH = "fac-símile da tumba de Khnumhotep II, Beni Hassan, c. 1890 a.C. (Met)"
def scenes(A, AE, dur):
    s = []
    t0 = A("José", 1)
    s.append(dict(t=t0, type="image", src="met_468925.jpg", focus=[.5, .62], z0=1.25, z1=1.45, origin="50% 62%", tr="cut", items=[
        dict(k="credit", text="José vendido pelos irmãos, iluminura de G. P. da Cemmo, c. 1490 (Met)"),
        dict(k="tag", text="+100 KM", style="dark", big=True, x=90, y=360, at=A("cem"), until=A("quatrocentos") - .1),
        dict(k="count", fmt="{v} KM", frm=0, **{"from": 0}, to=400, dur=1.0, style="gold", x=0, y=360, center=True, at=A("quatrocentos")),
        dict(k="stamp", text="AMARRADO", x=0, y=950, center=True, at=A("amarrado"))]))
    t1 = A("Vamos")
    s.append(dict(t=t1, type="map", tr="zoom", cy=780,
        cam=[[[10, 22], 520, 0], [[35.2, 31.95], 30000, A("Tudo") - t1 + .3], [[35.2, 32.0], 33000, A("Fica") - t1]],
        labels=[["CANAÃ", 35.0, 31.2, 70, -6], ["MAR MEDITERRÂNEO", 34.55, 32.3, 40, -70, "rgba(30,60,90,.6)"], ["RIO JORDÃO", 35.68, 31.95, 34, -80, "rgba(30,60,90,.7)"]],
        pins=[dict(name="Hebrom", ll=HEB, at=A("Hebrom,")), dict(name="Siquém", ll=SIQ, at=A("Siquém,"), col="#2f5e8c"), dict(name="Dotã", ll=DOT, at=A("Dotã,", 1), col="#2f5e8c", dy=-130)],
        routes=[dict(pts=[HEB, [35.15, 31.85], SIQ], t0=A("manda"), t1=A("norte.")), dict(pts=[SIQ, DOT], t0=A("segue"), t1=A("Dotã,", 1))],
        items=[dict(k="tag", text="SIGA A ROTA", style="gold", x=0, y=360, center=True, at=A("rota", 1), until=A("Tudo")),
               dict(k="tag", text="JACÓ VIVIA AQUI", style="dark", x=0, y=360, center=True, at=A("Jacó,"), until=A("manda")),
               dict(k="count", fmt="~{v} KM", **{"from": 0}, to=80, dur=.9, x=0, y=360, center=True, at=A("oitenta"), until=A("Eles")),
               dict(k="stamp", text="NÃO ESTÃO LÁ", x=0, y=980, center=True, at=A("Eles"), until=A("segue")),
               dict(k="tag", text="+20 KM", style="gold", big=True, x=0, y=360, center=True, at=A("vinte", 1))]))
    t2 = A("Fica")
    s.append(dict(t=t2, type="map", tr="cut", cy=760, cam=[[[34.8, 32.0], 20000, 0], [[33.8, 31.4], 11500, A("Egito.", 1) - t2 + .4]],
        labels=[["GILEADE", 36.1, 32.2, 52, 0], ["EGITO", 31.6, 30.2, 80, -4], ["CANAÃ", 35.0, 31.2, 60, -6], ["MAR MEDITERRÂNEO", 33.3, 32.4, 40, 0, "rgba(30,60,90,.6)"]],
        pins=[dict(name="Dotã", ll=DOT, at=t2 + .05, col="#2f5e8c", dy=-130)],
        routes=[dict(pts=[GIL, [35.55, 32.45], DOT] + COAST[1:], t0=A("rota", 2) - .2, t1=A("Egito.", 1) + .3, col="#e0b04a", dash=True, w=12)],
        items=[dict(k="tag", text="ROTA DE COMÉRCIO", style="gold", x=0, y=360, center=True, at=A("rota", 2))]))
    t3 = A("Por")
    s.append(dict(t=t3, type="image", src="met_340218.jpg", focus=[.5, .55], z0=1.1, z1=1.25, tr="whip", items=[
        dict(k="credit", text="José vendido pelos irmãos, E. Procaccini, séc. XVII (Met)"),
        dict(k="tag", text="O POÇO", style="dark", big=True, x=0, y=360, center=True, at=A("poço,")),
        dict(k="tag", text="PASSA UMA CARAVANA", style="gold", x=0, y=1020, center=True, at=A("caravana", 2))]))
    t4 = A("especiarias,")
    s.append(dict(t=t4, type="image", src="hi_544548.jpg", focus=[.5, .4], z0=1.0, z1=1.12, tr="zoom", items=[
        dict(k="credit", text=CRED_BH),
        dict(k="tag", text="ESPECIARIAS", style="cream", x=80, y=380, at=A("especiarias,")),
        dict(k="tag", text="BÁLSAMO", style="cream", x=80, y=500, at=A("bálsamo")),
        dict(k="tag", text="MIRRA", style="cream", x=80, y=620, at=A("mirra.")),
        dict(k="stamp", text="20 PEÇAS<br/>DE PRATA", x=0, y=900, center=True, at=A("vinte", 2))]))
    t5 = A("Dali")
    s.append(dict(t=t5, type="map", tr="slide", cy=760, cam=[[[34.2, 31.7], 17000, 0], [[32.9, 31.0], 12500, A("Nilo.") - t5]], ease="power1.inOut",
        labels=[["EGITO", 31.4, 30.0, 80, -4], ["SINAI", 33.6, 30.2, 70, -6], ["MAR MEDITERRÂNEO", 33.0, 32.0, 42, 0, "rgba(30,60,90,.6)"], ["CAMINHOS DE HÓRUS", 33.0, 30.75, 40, 0, "#a8452c", A("Caminhos")]],
        pins=[dict(name="Gaza", ll=GAZA, at=A("Gaza"), col="#2f5e8c", dx=-60, dy=10), dict(name="Delta do Nilo", ll=DELTA, at=A("Delta"), dx=-330)],
        routes=[dict(pts=COAST, t0=t5 + .3, t1=A("Nilo.") + .2, sticker="man_sticker.png", sw=210)],
        items=[dict(k="tag", text="~2 SEMANAS", style="gold", big=True, x=0, y=1000, center=True, at=A("duas"))]))
    t6 = A("rapaz", 1, -.3)
    s.append(dict(t=t6, type="card", bg="paper", src="card_sold.png", x=170, y=330, w=740, tr="whip", items=[
        dict(k="stamp", text="ESCRAVO", x=0, y=1000, center=True, at=A("escravo."), size=150)]))
    t7 = A("Como", 3)
    s.append(dict(t=t7, type="card", bg="lapis", tr="iris", items=[
        dict(k="sticker", src="pharaoh_sticker.png", x=330, y=620, w=420, from_="bottom", at=t7 + .1),
        dict(k="tag", text="Nº 2 DO EGITO?", style="gold", big=True, x=0, y=330, center=True, at=A("poderoso"))]))
    t8 = A("episódio")
    s.append(dict(t=t8, type="end", bg="black", thumb="thumb-ep12.jpg", tr="zoom", items=[
        dict(k="tag", text="EPISÓDIO COMPLETO", style="cream", x=0, y=360, center=True, at=t8 + .1),
        dict(k="tag", text="AMANHÃ · 18H", style="red", big=True, size=86, x=0, y=1060, center=True, at=A("amanhã,"))]))
    for sc in s:
        for it in sc.get("items", []):
            if "from_" in it: it["from"] = it.pop("from_")
            it.pop("frm", None)
    return s
