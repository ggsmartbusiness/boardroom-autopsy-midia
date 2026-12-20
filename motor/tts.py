# Boardroom Autopsy · grava a narração no Gemini TTS
# uso: python3 tts.py tts_items.json audio/raw   (chave: Network secret do ambiente; ou variável GEMINI_KEY nesta sessão)
import json, base64, urllib.request, urllib.error, sys, time, subprocess, os
items = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
VOICE = os.environ.get("VOICE", "Iapetus")
MODELS = os.environ.get("MODELS", "gemini-3.8-flash-tts,gemini-3.1-flash-tts-preview,gemini-2.5-flash-preview-tts").split(",")
H = {"Content-Type": "application/json"}
if os.environ.get("GEMINI_KEY"): H["x-goog-api-key"] = os.environ["GEMINI_KEY"]
def call(model, text):
    body = {"contents": [{"parts": [{"text": text}]}], "generationConfig": {"responseModalities": ["AUDIO"], "temperature": 0.6, "seed": int(os.environ.get("SEED", "7")),
            "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": VOICE}}}}}
    r = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent", data=json.dumps(body).encode(), headers=H)
    return json.load(urllib.request.urlopen(r, timeout=600))
for name, text in items:
    p = f"{out}/{name}.wav"
    if os.path.exists(p): continue
    raw = None
    for attempt in range(6):
        model = MODELS[attempt % len(MODELS)]
        try:
            d = call(model, text); c = d["candidates"][0]
            if "content" not in c: print(name, model, "sem conteúdo", c.get("finishReason"), flush=True); time.sleep(10); continue
            raw = base64.b64decode(c["content"]["parts"][0]["inlineData"]["data"]); break
        except urllib.error.HTTPError as e:
            print(name, model, "HTTP", e.code, e.read().decode()[:160].replace("\n", " "), flush=True); time.sleep(15)
        except Exception as e:
            print(name, model, "erro", e, flush=True); time.sleep(15)
    if raw is None: print("FALHOU", name, flush=True); continue
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", "24000", "-ac", "1", "-i", "-", p], input=raw, check=True)
    print(name, model, round(len(raw) / 48000, 1), "s", flush=True)
