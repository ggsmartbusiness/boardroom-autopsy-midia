import json,sys,time,urllib.request,urllib.parse
UA={"User-Agent":"ExplainerVideoBot/0.1 (educational test)"}
def get(url):
    for a in range(8):
        try: return urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code==429: time.sleep(int(e.headers.get('retry-after') or 30)+2); continue
            raise
    raise SystemExit("rate limited")
def info(title,w=2400):
    q=urllib.parse.urlencode({"action":"query","prop":"imageinfo","iiprop":"url|size|extmetadata","iiurlwidth":w,"format":"json","titles":title})
    p=list(json.loads(get("https://commons.wikimedia.org/w/api.php?"+q))['query']['pages'].values())[0]
    i=p['imageinfo'][0]; m=i['extmetadata']
    return i, m.get('LicenseShortName',{}).get('value'), m.get('Artist',{}).get('value','')[:120]
def search(q,n=8):
    qs=urllib.parse.urlencode({"action":"query","list":"search","srnamespace":6,"format":"json","srlimit":n,"srsearch":q})
    return [x['title'] for x in json.loads(get("https://commons.wikimedia.org/w/api.php?"+qs))['query']['search']]
if __name__=="__main__":
    cmd=sys.argv[1]
    if cmd=="search":
        for q in sys.argv[2:]: print("==",q); [print("  ",t) for t in search(q)]; time.sleep(3)
    else:
        out=sys.argv[2]; t=sys.argv[3]
        i,lic,art=info(t); print(t,i['width'],i['height'],lic,art)
        open(out,"wb").write(get(i.get('thumburl') or i['url'])); time.sleep(3)
