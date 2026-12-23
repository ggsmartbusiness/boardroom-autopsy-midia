# Boardroom Autopsy · fotos reais com licença livre do Wikimedia Commons (token OAuth no Network secret do ambiente)
# uso (na pasta do caso):
#   python3 ../../motor/commons.py busca "Builder.ai" "Sachin Dev Duggal"     -> lista candidatas (licença, tamanho, data)
#   python3 ../../motor/commons.py baixa chave="Título exato.jpg" ...          -> img/<chave>.jpg + img/credits.json
# Só aceita domínio público, CC0, CC BY e CC BY-SA (nunca NC/ND/fair use). Baixa a miniatura de 1280 px pelo curl
# (o upload.wikimedia.org recusa originais e o User-Agent padrão do Python).
import json, sys, os, re, subprocess, time, urllib.parse
API = "https://commons.wikimedia.org/w/api.php?"
OK = re.compile(r"^(public domain|pd|cc0|cc by(-sa)? [\d.]+|cc by(-sa)?|no restrictions|attribution)", re.I)
def get(params):
    r = subprocess.run(["curl", "-s", "--retry", "3", API + urllib.parse.urlencode({**params, "format": "json"})], capture_output=True, text=True)
    return json.loads(r.stdout)
clean = lambda s: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s or "")).strip()
def info(pages):
    for p in pages:
        if "imageinfo" not in p: continue
        i = p["imageinfo"][0]; m = i.get("extmetadata", {})
        yield p["title"][5:], i, clean(m.get("LicenseShortName", {}).get("value")), clean(m.get("Artist", {}).get("value")), clean(m.get("ImageDescription", {}).get("value")), clean(m.get("DateTimeOriginal", {}).get("value"))
def busca(qs):
    for q in qs:
        d = get(dict(action="query", generator="search", gsrsearch=q, gsrnamespace=6, gsrlimit=15, prop="imageinfo", iiprop="size|mime|extmetadata",
                     iiextmetadatafilter="LicenseShortName|Artist|ImageDescription|DateTimeOriginal"))
        print("##", q)
        for t, i, lic, art, desc, date in info(d.get("query", {}).get("pages", {}).values()):
            if not i.get("mime", "").startswith("image/") or i["mime"] == "image/svg+xml" and False: continue
            flag = "ok " if OK.match(lic) and "nc" not in lic.lower() and "nd" not in lic.lower().split() else "NÃO"
            print(f"  [{flag}] {t} | {i['width']}x{i['height']} | {lic} | {date[:10]} | {desc[:90]}")
def baixa(args, out="img"):
    os.makedirs(out, exist_ok=True); cp = f"{out}/credits.json"
    cred = json.load(open(cp)) if os.path.exists(cp) else {}
    for a in args:
        k, title = a.split("=", 1)
        if os.path.exists(f"{out}/{k}.jpg") and k in cred: continue
        d = get(dict(action="query", titles="File:" + title, prop="imageinfo", iiprop="url|size|extmetadata", iiurlwidth=1280, iiextmetadatafilter="LicenseShortName|Artist"))
        got = list(info(d.get("query", {}).get("pages", {}).values()))
        if not got: print(k, "NÃO ACHEI", title); continue
        t, i, lic, art, _, _ = got[0]
        if not OK.match(lic) or "nc" in lic.lower() or " nd" in lic.lower(): print(k, "LICENÇA RECUSADA", lic); continue
        url = i.get("thumburl", i["url"]).split("?")[0].replace("thumb.wikimedia.org/wikipedia", "upload.wikimedia.org/wikipedia")
        if i["width"] <= 1280 and i["url"].lower().endswith((".jpg", ".jpeg", ".png")): url = i["url"].split("?")[0]
        for n in range(4):
            r = subprocess.run(["curl", "-s", "-o", f"{out}/{k}.tmp", "-w", "%{http_code}", url], capture_output=True, text=True)
            if r.stdout == "200": break
            time.sleep(15 * (n + 1))
        else: print(k, "FALHOU download", r.stdout); continue
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{out}/{k}.tmp", "-q:v", "2", f"{out}/{k}.jpg"], check=True); os.remove(f"{out}/{k}.tmp")
        cred[k] = dict(file=t, license=lic, author=(art or "unknown")[:120], page="https://commons.wikimedia.org/wiki/File:" + t.replace(" ", "_"))
        json.dump(cred, open(cp, "w"), indent=1, ensure_ascii=False); print(k, "ok", lic, "|", cred[k]["author"][:50]); time.sleep(1)
if __name__ == "__main__":
    {"busca": busca, "baixa": baixa}[sys.argv[1]](sys.argv[2:])
