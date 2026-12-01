"""Chép file này vào tools/sq.py của mỗi dự án. Nếu thiếu D:/Project/.studio-queue thì mọi hàm thành no-op."""
import contextlib, sys
from pathlib import Path

try:
    sys.path.insert(0, str(Path("D:/Project/.studio-queue")))
    import studio_queue as _q
except Exception:  # pragma: no cover
    _q = None

COST = {("POST", "/upload/youtube/v3/videos"): 1600, ("POST", "/upload/youtube/v3/captions"): 400,
        ("POST", "/upload/youtube/v3/thumbnails/set"): 50, ("POST", "/youtube/v3/playlists"): 50,
        ("POST", "/youtube/v3/playlistItems"): 50, ("PUT", "/youtube/v3/videos"): 50, ("PUT", "/youtube/v3/playlists"): 50}


def slot(res, project, eta=600, what=""):
    return _q.slot(res, project, eta, what) if _q else contextlib.nullcontext()


def yt_cost(method, url):
    path = url.split("?")[0].split("googleapis.com", 1)[-1]
    if method == "PUT" and "upload_id=" in url:
        return 0  # phần thân của resumable upload: đã tính ở bước POST
    return COST.get((method, path), 1)


def yt_can(units):
    return _q.youtube_can(units) if _q else True


def yt_charge(units, project, what=""):
    if _q and units:
        _q.youtube_charge(units, project, what)


def yt_exhausted(project):
    if _q:
        _q.youtube_exhausted(project)
