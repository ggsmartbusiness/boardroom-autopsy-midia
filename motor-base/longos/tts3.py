# grava os pares no Gemini TTS (a chave entra pelo Network secret do ambiente)
import json, base64, urllib.request, sys, time, subprocess, os
items = json.load(open(sys.argv[1])); out = sys.argv[2]; MODEL = sys.argv[3]
os.makedirs(out, exist_ok=True)
for name, text in items:
    p = f"{out}/{name}.wav"
    if os.path.exists(p): continue
    body = {"contents": [{"parts": [{"text": text}]}], "generationConfig": {"responseModalities": ["AUDIO"], "temperature": float(os.environ.get("TEMP","0.7")), **({"seed": int(os.environ["SEED"])} if os.environ.get("SEED") else {}), "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": "Charon"}}}}}
    d = None
    for a in range(3):
        try:
            r = urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models/" + MODEL + ":generateContent", data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
            d = json.load(urllib.request.urlopen(r, timeout=300))
            if "content" in d["candidates"][0]: break
            print(name, "sem conteúdo", json.dumps(d)[:200], flush=True); d = None; time.sleep(20)
        except urllib.error.HTTPError as e:
            full = e.read().decode(); msg = full[:300]; print(name, "HTTP", e.code, msg, flush=True); msg = full
            if "per day" in msg or "PerDay" in msg: sys.exit("cota diária")
            if e.code == 400: sys.exit("400")
            time.sleep(65)
        except Exception as e:
            print(name, "erro", e, flush=True); time.sleep(20)
    if d is None: print("FALHOU", name, flush=True); continue
    raw = base64.b64decode(d["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", "24000", "-ac", "1", "-i", "-", p], input=raw, check=True)
    print(name, subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout.strip(), flush=True)
    time.sleep(25)
