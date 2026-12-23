# Boardroom Autopsy · envio para o YouTube (OAuth de app para computador; só stdlib)
# Variáveis no ambiente "Boardroom Autopsy": YT_CLIENT_ID, YT_CLIENT_SECRET e, depois da autorização, YT_REFRESH_TOKEN.
# uso:
#   python3 yt.py auth-url                     -> link para autorizar (abrir logado na conta do canal)
#   python3 yt.py auth-code "<url ou código>"  -> troca o código pelo refresh token e grava em ~/.yt_refresh (nunca imprime o token)
#   python3 yt.py upload video.mp4 meta.json [capa.jpg] [legendas.srt]
#   python3 yt.py unschedule <id> ...         -> tira o agendamento (fica privado); usar antes de subir a versão corrigida
#      meta.json: {"title","description","tags":[],"privacy":"private|public|unlisted","publishAt":"2026-12-18T14:00:00Z","shorts":false}
import os, sys, json, urllib.request, urllib.parse
SC = "https://www.googleapis.com/auth/youtube.upload https://www.googleapis.com/auth/youtube.force-ssl"
RED = "http://127.0.0.1:8765"
CID, CSEC = os.environ.get("YT_CLIENT_ID"), os.environ.get("YT_CLIENT_SECRET")
def refresh_token():
    if os.environ.get("YT_REFRESH_TOKEN"): return os.environ["YT_REFRESH_TOKEN"]
    p = os.path.expanduser("~/.yt_refresh")
    return open(p).read().strip() if os.path.exists(p) else None
def post(url, data, headers=None):
    r = urllib.request.Request(url, data=data, headers=headers or {}); return json.load(urllib.request.urlopen(r, timeout=600))
def access_token():
    d = post("https://oauth2.googleapis.com/token", urllib.parse.urlencode({"client_id": CID, "client_secret": CSEC, "refresh_token": refresh_token(), "grant_type": "refresh_token"}).encode())
    return d["access_token"]
def upload(video, meta, thumb=None, srt=None):
    m = json.load(open(meta)); tok = access_token()
    status = {"privacyStatus": m.get("privacy", "private"), "selfDeclaredMadeForKids": False, "containsSyntheticMedia": True, "embeddable": True, "publicStatsViewable": True}
    if m.get("publishAt"): status.update(privacyStatus="private", publishAt=m["publishAt"])
    body = {"snippet": {"title": m["title"], "description": m["description"], "tags": m.get("tags", []), "categoryId": m.get("categoryId", "27"), "defaultLanguage": "en", "defaultAudioLanguage": "en"}, "status": status}
    size = os.path.getsize(video)
    r = urllib.request.Request("https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status", data=json.dumps(body).encode(),
                               headers={"Authorization": "Bearer " + tok, "Content-Type": "application/json", "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(size)})
    loc = urllib.request.urlopen(r).headers["Location"]
    r = urllib.request.Request(loc, data=open(video, "rb").read(), method="PUT", headers={"Authorization": "Bearer " + tok, "Content-Type": "video/mp4"})
    vid = json.load(urllib.request.urlopen(r, timeout=3600))["id"]; print("video", vid, "https://youtu.be/" + vid, flush=True)
    if thumb:
        r = urllib.request.Request(f"https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId={vid}", data=open(thumb, "rb").read(), headers={"Authorization": "Bearer " + tok, "Content-Type": "image/jpeg"})
        urllib.request.urlopen(r); print("capa ok")
    if srt:
        bd = "bndry42"; meta_c = json.dumps({"snippet": {"videoId": vid, "language": "en", "name": "English"}})
        data = (f"--{bd}\r\nContent-Type: application/json\r\n\r\n{meta_c}\r\n--{bd}\r\nContent-Type: application/octet-stream\r\n\r\n").encode() + open(srt, "rb").read() + f"\r\n--{bd}--".encode()
        r = urllib.request.Request("https://www.googleapis.com/upload/youtube/v3/captions?uploadType=multipart&part=snippet", data=data, headers={"Authorization": "Bearer " + tok, "Content-Type": f"multipart/related; boundary={bd}"})
        urllib.request.urlopen(r); print("legenda ok")
    return vid
def unschedule(vid):
    """tira o agendamento: o vídeo fica privado e não publica sozinho (dá para reagendar depois; nada é apagado)"""
    H = {"Authorization": "Bearer " + access_token(), "Content-Type": "application/json"}; u = "https://www.googleapis.com/youtube/v3/videos?part=status"
    get = lambda: json.load(urllib.request.urlopen(urllib.request.Request(u + "&id=" + vid, headers=H)))["items"][0]["status"]
    if get()["privacyStatus"] != "private": raise SystemExit(f"{vid} já não é privado: não mexi")
    b = {"id": vid, "status": {"privacyStatus": "private", "selfDeclaredMadeForKids": False, "containsSyntheticMedia": True, "embeddable": True, "publicStatsViewable": True}}
    urllib.request.urlopen(urllib.request.Request(u, data=json.dumps(b).encode(), headers=H, method="PUT"))
    st = get(); print(vid, st["privacyStatus"], "publishAt:", st.get("publishAt"))
if __name__ == "__main__":
    c = sys.argv[1]
    if c == "auth-url":
        print("https://accounts.google.com/o/oauth2/v2/auth?" + urllib.parse.urlencode({"client_id": CID, "redirect_uri": RED, "response_type": "code", "scope": SC, "access_type": "offline", "prompt": "consent"}))
    elif c == "auth-code":
        a = sys.argv[2]; code = urllib.parse.parse_qs(urllib.parse.urlparse(a).query).get("code", [a])[0]
        d = post("https://oauth2.googleapis.com/token", urllib.parse.urlencode({"client_id": CID, "client_secret": CSEC, "code": code, "redirect_uri": RED, "grant_type": "authorization_code"}).encode())
        p = os.path.expanduser("~/.yt_refresh"); open(p, "w").write(d["refresh_token"]); os.chmod(p, 0o600); print("refresh token salvo em", p, "(não impresso)")
    elif c == "upload":
        upload(*sys.argv[2:6])
    elif c == "unschedule":
        for v in sys.argv[2:]: unschedule(v)
