import json, sys, urllib.parse, subprocess
q = sys.argv[1]
u = "https://www.loc.gov/photos/?" + urllib.parse.urlencode({"q": q, "fo": "json", "c": 30})
d = json.loads(subprocess.run(["curl","-s",u],capture_output=True,text=True).stdout)
for r in d.get("results", []):
    imgs = r.get("image_url") or []
    print(r.get("title","")[:100], "|", imgs[-1].split("#")[0] if imgs else "")
