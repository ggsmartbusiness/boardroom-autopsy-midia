import json, subprocess, numpy as np, librosa, sys, re
for b in sys.argv[1:]:
    p = f"audio/{b}.wav"; y, sr = librosa.load(p, sr=16000)
    f0, _, _ = librosa.pyin(y, fmin=60, fmax=300, sr=sr, frame_length=1024)
    w = json.load(open(f"audio/{b}.words.json")); rate = len(w) / (w[-1][2] - w[0][1])
    o = subprocess.run(["ffmpeg", "-i", p, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    I = re.findall(r"I:\s+(-?[\d.]+) LUFS", o)[-1]
    print(b, "tom %.0f Hz" % np.nanmedian(f0), "vel %.2f p/s" % rate, "vol", I, "LUFS", flush=True)
