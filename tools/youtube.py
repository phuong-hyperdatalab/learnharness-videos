"""Tải video lên YouTube (Data API v3) và hẹn giờ công khai theo lịch trong data/plan.json.
Chỉ dùng thư viện chuẩn của Python.

Một lần duy nhất:
  1. Đặt OAuth client (loại Desktop app) tại .youtube/client_secret.json (thư mục .youtube/ không commit).
  2. python tools/youtube.py auth      -> mở trình duyệt, đăng nhập bằng tài khoản quản lý KÊNH DeepSeek Harness Engineering, lưu .youtube/token.json

Mỗi video:
  python tools/youtube.py upload episodes/p0-01-vi-sao-can-harness P0-01           # private + publishAt theo data/schedule.json
  python tools/youtube.py upload episodes/p0-01-vi-sao-can-harness P0-01 --now     # private, không hẹn giờ
  python tools/youtube.py whoami                                               # in tên kênh đang được uỷ quyền

Upload: video (1.600 quota) + thumbnail (50) + phụ đề vi (400). Quota mặc định 10.000/ngày, tức khoảng 4 video/ngày.
Sau khi tải lên, ghi youtube_url và meta.youtube vào tracker; không tự chuyển bước "Đã đăng" (chỉ khi video thật sự công khai).
"""
import http.server, json, os, re, secrets, sys, threading, urllib.parse, urllib.request, webbrowser, mimetypes
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import sq  # hàng đợi + quota YouTube chung của máy (cả 3 kênh dùng chung dự án Google studio-92674)

ROOT = Path(__file__).resolve().parents[1]
CFG = ROOT / ".youtube"
SCOPES = ["https://www.googleapis.com/auth/youtube.upload",
          "https://www.googleapis.com/auth/youtube.force-ssl",
          "https://www.googleapis.com/auth/yt-analytics.readonly"]
UA = {"user-agent": "learnharness-videos/1.0"}


def client():
    d = json.loads((CFG / "client_secret.json").read_text(encoding="utf-8"))
    return d.get("installed") or d.get("web")


def post_form(url, data):
    req = urllib.request.Request(url, data=urllib.parse.urlencode(data).encode(), headers={**UA, "content-type": "application/x-www-form-urlencoded"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read())


def auth():
    c = client()
    state = secrets.token_urlsafe(16)
    got = {}

    class H(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            q = dict(urllib.parse.parse_qsl(urllib.parse.urlparse(self.path).query))
            got.update(q)
            self.send_response(200)
            self.send_header("content-type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write("Xong, có thể đóng tab này.".encode())

        def log_message(self, *a):
            pass

    srv = http.server.HTTPServer(("127.0.0.1", 0), H)
    redirect = f"http://127.0.0.1:{srv.server_port}"
    url = "https://accounts.google.com/o/oauth2/v2/auth?" + urllib.parse.urlencode({
        "client_id": c["client_id"], "redirect_uri": redirect, "response_type": "code", "scope": " ".join(SCOPES),
        "access_type": "offline", "prompt": "consent", "state": state})
    print("Mở trình duyệt để đăng nhập. Nếu không tự mở, dán link này:\n" + url)
    webbrowser.open(url)
    t = threading.Thread(target=srv.handle_request)
    t.start()
    t.join(timeout=600)
    if got.get("state") != state or "code" not in got:
        sys.exit(f"Đăng nhập thất bại: {got}")
    tok = post_form("https://oauth2.googleapis.com/token", {
        "code": got["code"], "client_id": c["client_id"], "client_secret": c["client_secret"],
        "redirect_uri": redirect, "grant_type": "authorization_code"})
    if "refresh_token" not in tok:
        sys.exit("Không nhận được refresh_token; thử lại (đã đặt prompt=consent).")
    (CFG / "token.json").write_text(json.dumps({"refresh_token": tok["refresh_token"]}), encoding="utf-8")
    print("Đã lưu .youtube/token.json")
    whoami()


def access_token():
    c = client()
    rt = json.loads((CFG / "token.json").read_text(encoding="utf-8"))["refresh_token"]
    return post_form("https://oauth2.googleapis.com/token", {
        "client_id": c["client_id"], "client_secret": c["client_secret"], "refresh_token": rt, "grant_type": "refresh_token"})["access_token"]


class ApiError(Exception):
    pass


def api(method, url, token, body=None, ctype="application/json", extra=None):
    data = body if isinstance(body, (bytes, bytearray)) else (json.dumps(body).encode() if body is not None else None)
    h = {**UA, "authorization": f"Bearer {token}", **({"content-type": ctype} if data is not None else {}), **(extra or {})}
    req = urllib.request.Request(url, data=data, method=method, headers=h)
    cost = sq.yt_cost(method, url)
    if cost >= 50 and not sq.yt_can(cost + (400 if cost == 1600 else 0)):
        raise ApiError(f"{method} {url.split('?')[0]} -> quota chung hôm nay đã hết (xem python D:/Project/.studio-queue/studio_queue.py status)")
    try:
        with urllib.request.urlopen(req, timeout=600) as r:
            raw = r.read()
            sq.yt_charge(cost, "harness", f"{method} {url.split('?')[0].rsplit('/', 1)[-1]}")
            return r.headers, (json.loads(raw) if raw else {})
    except urllib.error.HTTPError as e:
        body = e.read().decode(errors='replace')
        if e.code == 429 or "quotaExceeded" in body:
            sq.yt_exhausted("harness")
        elif cost:
            sq.yt_charge(cost, "harness", f"lỗi {e.code}")
        raise ApiError(f"{method} {url.split('?')[0]} -> {e.code} {body[:400]}")


def whoami():
    _, d = api("GET", "https://www.googleapis.com/youtube/v3/channels?part=snippet&mine=true", access_token())
    for ch in d.get("items", []):
        print(f"Kênh: {ch['snippet']['title']} ({ch['id']})")
    return d


def load_plan():
    return json.loads((ROOT / "data" / "plan.json").read_text(encoding="utf-8"))


def merge_tags(tags, code):
    """Thẻ YouTube = thẻ trong seo.md + meta.keywords_en (tiếng Anh), bỏ trùng, tổng ≤ 480 ký tự."""
    kw = load_plan().get("video_meta", {}).get(code, {}).get("keywords_en", [])
    out, seen = [], set()
    for t in list(tags) + kw:
        t = t.strip()
        if t and t.lower() not in seen and len(",".join(out + [t])) <= 480:
            seen.add(t.lower()); out.append(t)
    return out


def ensure_playlists(tok=None):
    """Tạo playlist YouTube cho mọi playlist trong plan.json chưa có youtube_playlist_id; ghi id lại vào plan.json."""
    tok = tok or access_token()
    pf = ROOT / "data" / "plan.json"
    plan = json.loads(pf.read_text(encoding="utf-8"))
    for pl in sorted(plan.get("playlists", []), key=lambda x: x.get("order", 0)):
        if pl.get("youtube_playlist_id"):
            continue
        _, r = api("POST", "https://www.googleapis.com/youtube/v3/playlists?part=snippet,status", tok, {
            "snippet": {"title": pl["title"][:150], "description": pl.get("description", "")[:4900], "defaultLanguage": "vi"},
            "status": {"privacyStatus": "public"}})
        pl["youtube_playlist_id"] = r["id"]
        print("Playlist:", pl["slug"], r["id"])
        pf.write_text(json.dumps(plan, ensure_ascii=False, indent=2), encoding="utf-8")
    return plan


def sync_video(code, tok=None):
    """Đưa video đã tải lên vào đúng các playlist (đúng vị trí theo thứ tự trong playlist) và cập nhật thẻ tiếng Anh."""
    tok = tok or access_token()
    plan = ensure_playlists(tok)
    uf = ROOT / "data" / "uploads.json"
    up = json.loads(uf.read_text(encoding="utf-8"))
    u = up[code]
    if not u.get("tags_synced"):
        _, cur = api("GET", f"https://www.googleapis.com/youtube/v3/videos?part=snippet&id={u['id']}", tok)
        sn = cur["items"][0]["snippet"]
        body = {"id": u["id"], "snippet": {"title": sn["title"], "description": sn.get("description", ""), "categoryId": sn.get("categoryId", "27"),
                "tags": merge_tags(sn.get("tags", []), code), "defaultLanguage": sn.get("defaultLanguage", "vi"), "defaultAudioLanguage": sn.get("defaultAudioLanguage", "vi")}}
        api("PUT", "https://www.googleapis.com/youtube/v3/videos?part=snippet", tok, body)
        u["tags_synced"] = True
        uf.write_text(json.dumps(up, ensure_ascii=False, indent=1), encoding="utf-8")
        print(code, "thẻ tiếng Anh: ok")
    vm = plan.get("video_meta", {}).get(code, {})
    want = [vm.get("playlist")] + vm.get("playlists_extra", [])
    u.setdefault("playlists", {})
    for pl in plan.get("playlists", []):
        if pl["slug"] not in want or pl["slug"] in u["playlists"]:
            continue
        items = pl.get("items") or sorted([c for c, m in plan["video_meta"].items() if m.get("playlist") == pl["slug"]], key=lambda c: plan["video_meta"][c].get("playlist_order", 0))
        idx = items.index(code) if code in items else len(items)
        pos = sum(1 for c in items[:idx] if pl["slug"] in up.get(c, {}).get("playlists", {}))
        _, r = api("POST", "https://www.googleapis.com/youtube/v3/playlistItems?part=snippet", tok, {
            "snippet": {"playlistId": pl["youtube_playlist_id"], "position": pos, "resourceId": {"kind": "youtube#video", "videoId": u["id"]}}})
        u["playlists"][pl["slug"]] = r["id"]
        uf.write_text(json.dumps(up, ensure_ascii=False, indent=1), encoding="utf-8")
        print(code, "playlist", pl["slug"], "vị trí", pos + 1)


def parse_seo(ep):
    s = (ep / "seo.md").read_text(encoding="utf-8")
    title = re.search(r"\*\*Tiêu đề:\*\*\s*(.+)", s).group(1).strip()
    desc = re.search(r"\*\*Mô tả:\*\*\s*\n(.*?)\n\*\*Thẻ:\*\*", s, re.S).group(1).strip()
    tags = [t.strip() for t in re.search(r"\*\*Thẻ:\*\*\s*(.+)", s).group(1).split(",") if t.strip()]
    return title[:100], desc[:4900], tags


def due_of(code):
    """Giờ công khai (ISO, giờ VN) theo data/schedule.json (tạo bằng tools/schedule.py)."""
    f = ROOT / "data" / "schedule.json"
    if not f.exists():
        sys.exit("Thiếu data/schedule.json: chạy python tools/schedule.py")
    sch = json.loads(f.read_text(encoding="utf-8"))
    if code not in sch:
        sys.exit(f"Không thấy {code} trong data/schedule.json")
    return sch[code]


def upload(ep, code, now=False):
    with sq.slot("youtube", "harness", eta=900, what=f"upload {code}"):
        return _upload(ep, code, now)


def _upload(ep, code, now=False):
    ep = Path(ep)
    video = next(ep.glob("*-final.mp4"))
    title, desc, tags = parse_seo(ep)
    tags = merge_tags(tags, code)
    tok = access_token()
    status = {"privacyStatus": "private", "selfDeclaredMadeForKids": False, "embeddable": True}
    if not now:
        status["publishAt"] = due_of(code)
    meta = {"snippet": {"title": title, "description": desc, "tags": tags, "categoryId": "27",
                        "defaultLanguage": "vi", "defaultAudioLanguage": "vi"}, "status": status}
    size = video.stat().st_size
    hdr, _ = api("POST", "https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status", tok, meta,
                 "application/json; charset=UTF-8", {"x-upload-content-type": "video/mp4", "x-upload-content-length": str(size)})
    _, v = api("PUT", hdr["Location"], tok, video.read_bytes(), "video/mp4")
    vid = v["id"]
    print(f"Video: https://youtu.be/{vid}  ({status.get('publishAt', 'private')})")
    uf = ROOT / "data" / "uploads.json"
    up = json.loads(uf.read_text(encoding="utf-8")) if uf.exists() else {}
    up[code] = {"folder": ep.as_posix(), "id": vid, "publishAt": status.get("publishAt", ""), "thumbnail": False}
    uf.write_text(json.dumps(up, ensure_ascii=False, indent=1), encoding="utf-8")
    finish(ep, code, vid, status.get("publishAt", ""), tok)
    try:
        sync_video(code, tok)
    except ApiError as e:
        print(code, "playlist/thẻ: LỖI", str(e)[:200])


def finish(ep, code, vid, publish_at="", tok=None):
    """Thumbnail + phụ đề + ghi tracker cho video đã tải lên. Lỗi từng bước không chặn bước sau."""
    ep, tok = Path(ep), tok or access_token()
    problems = []
    thumb = ep / "thumbnail.png"
    if thumb.exists():
        try:
            api("POST", f"https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId={vid}", tok, thumb.read_bytes(), "image/png")
            print("Thumbnail: ok")
        except ApiError as e:
            problems.append("thumbnail")
            print("Thumbnail: LỖI", e)
    srt = ep / "subs" / "vi.srt"
    if srt.exists():
        boundary = "swd" + secrets.token_hex(8)
        body = (f"--{boundary}\r\ncontent-type: application/json; charset=UTF-8\r\n\r\n"
                + json.dumps({"snippet": {"videoId": vid, "language": "vi", "name": "Tiếng Việt"}})
                + f"\r\n--{boundary}\r\ncontent-type: application/octet-stream\r\n\r\n").encode() + srt.read_bytes() + f"\r\n--{boundary}--".encode()
        try:
            api("POST", "https://www.googleapis.com/upload/youtube/v3/captions?uploadType=multipart&part=snippet", tok, body, f"multipart/related; boundary={boundary}")
            print("Phụ đề vi: ok")
        except ApiError as e:
            problems.append("captions")
            print("Phụ đề: LỖI", e)
    sys.path.insert(0, str(ROOT / "tools"))
    import tracker
    tracker._call("PATCH", f"/videos/{tracker.q('harness-vn:' + code)}", {
        "youtube_url": f"https://youtu.be/{vid}", "meta": {"youtube": {"id": vid, "publishAt": publish_at, "privacy": "private", "missing": problems}}})
    tracker.step(f"harness-vn:{code}", "Thumbnail và SEO", "done", f"Đã tải lên YouTube {vid}, hẹn {publish_at or 'không hẹn'}" + (f"; thiếu {', '.join(problems)}" if problems else ""))
    print("Tracker: đã ghi youtube_url")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    cmd = sys.argv[1]
    if cmd == "auth":
        auth()
    elif cmd == "whoami":
        whoami()
    elif cmd == "daily":    # tải lên tối đa N video kế tiếp (theo thứ tự đăng) đã có bản dựng mà chưa lên YouTube
        n = int(sys.argv[2]) if len(sys.argv) > 2 else 4
        plan = json.loads((ROOT / "data" / "plan.json").read_text(encoding="utf-8"))
        uf = ROOT / "data" / "uploads.json"
        up = json.loads(uf.read_text(encoding="utf-8")) if uf.exists() else {}
        done = 0
        for code, *_ in plan["videos"]:
            if done >= n:
                break
            if code in up:
                continue
            eps = list((ROOT / "episodes").glob(code.lower() + "-*"))
            if not eps or not list(eps[0].glob("*-final.mp4")) or not (eps[0] / "seo.md").exists():
                print(code, "chưa có bản dựng, dừng để giữ đúng thứ tự đăng")
                break
            try:
                upload(eps[0].relative_to(ROOT), code)
                done += 1
            except ApiError as e:
                print(code, "LỖI", str(e)[:300])
                break
        print(f"Đã tải {done} video")
        try:
            for code in json.loads(uf.read_text(encoding="utf-8")):
                sync_video(code)
        except ApiError as e:
            print("sync LỖI", str(e)[:200])
    elif cmd == "sync":     # đồng bộ playlist + thẻ tiếng Anh cho mọi video đã tải lên (bù cho video cũ)
        up = json.loads((ROOT / "data" / "uploads.json").read_text(encoding="utf-8"))
        tok = access_token()
        for code in up:
            try:
                sync_video(code, tok)
            except ApiError as e:
                print(code, "LỖI", str(e)[:200])
                break
    elif cmd == "thumbs":   # đặt lại thumbnail cho mọi video trong data/uploads.json còn thiếu
        f = ROOT / "data" / "uploads.json"
        up = json.loads(f.read_text(encoding="utf-8"))
        tok = access_token()
        for code, u in up.items():
            if u.get("thumbnail"):
                continue
            try:
                api("POST", f"https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId={u['id']}", tok, (ROOT / u["folder"] / "thumbnail.png").read_bytes(), "image/png")
                u["thumbnail"] = True
                print(code, "thumbnail ok")
            except ApiError as e:
                print(code, "LỖI", str(e)[:160])
        f.write_text(json.dumps(up, ensure_ascii=False, indent=1), encoding="utf-8")
    elif cmd == "finish":   # python tools/youtube.py finish <tập> <MÃ> <videoId> [publishAt]
        finish(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5] if len(sys.argv) > 5 else "")
    elif cmd == "upload":
        upload(sys.argv[2], sys.argv[3], "--now" in sys.argv)
