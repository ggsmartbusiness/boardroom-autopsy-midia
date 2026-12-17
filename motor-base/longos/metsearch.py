import json, sys, urllib.parse, subprocess
q=sys.argv[1]; n=int(sys.argv[2]) if len(sys.argv)>2 else 12
u="https://collectionapi.metmuseum.org/public/collection/v1.1/search?"+urllib.parse.urlencode({"q":q,"hasImages":"true","isPublicDomain":"true","limit":n})
d=json.loads(subprocess.run(["curl","-s",u],capture_output=True,text=True).stdout)
ids=[o if isinstance(o,int) else o.get("objectID") for o in (d.get("objectIDs") or d.get("results") or d.get("objects") or [])][:n]
for i in ids:
    o=json.loads(subprocess.run(["curl","-s",f"https://collectionapi.metmuseum.org/public/collection/v1/objects/{i}"],capture_output=True,text=True).stdout or "{}")
    print(i,"|",o.get("title","")[:70],"|",o.get("artistDisplayName","")[:30],"|",o.get("objectDate",""),"|",o.get("primaryImageSmall",""))
