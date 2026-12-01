"""Theo dõi nguồn kiến thức của kênh (data/sources.json): tải bản mới, đo độ lệch so với mốc đã review.

Mỗi nguồn là một repo git có `pin` (commit đã review). Mỗi tham chiếu (ref) là một file/thư mục trong nguồn.
Kịch bản chỉ được viết từ bản mới nhất (HEAD); review ghi lại commit đã đối chiếu. Khi HEAD vượt pin,
các video dùng ref bị đổi cần review lại.

  python tools/sources.py fetch                 # clone/fetch mọi nguồn vào .cache/sources/<id>
  python tools/sources.py drift                 # pin..HEAD cho từng ref -> data/review/drift.json, in tóm tắt
  python tools/sources.py drift --video P0-01   # chỉ các ref của một video
  python tools/sources.py diff L05              # in git diff pin..HEAD của một ref (cho agent đọc)
  python tools/sources.py path L05              # in đường dẫn local của ref ở HEAD
  python tools/sources.py site                  # so learnharness.org (repo site) với nguồn gốc -> data/review/site-drift.json
  python tools/sources.py pin lhe               # dời pin của nguồn lên HEAD (chỉ sau khi review xong)
  python tools/sources.py watch                 # fetch + drift + site; ghi chú lên tracker cho video bị ảnh hưởng (chạy định kỳ)

Chỉ dùng thư viện chuẩn và lệnh git.
"""
import argparse, json, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / ".cache" / "sources"
SRC_FILE = ROOT / "data" / "sources.json"
PLAN_FILE = ROOT / "data" / "plan.json"
OUT = ROOT / "data" / "review"


def load():
    return json.loads(SRC_FILE.read_text(encoding="utf-8"))


def plan():
    return json.loads(PLAN_FILE.read_text(encoding="utf-8"))


def git(repo_dir, *args, check=True):
    r = subprocess.run(["git", "-C", str(repo_dir), *args], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if check and r.returncode:
        raise RuntimeError(f"git {' '.join(args)}: {r.stderr.strip()[:400]}")
    return r.stdout


def repo_dir(sid):
    return CACHE / sid


def head(sid, s):
    return git(repo_dir(sid), "rev-parse", f"origin/{s['branch']}").strip()


def fetch(data):
    CACHE.mkdir(parents=True, exist_ok=True)
    for sid, s in data["sources"].items():
        d = repo_dir(sid)
        if not (d / ".git").exists():
            subprocess.run(["git", "clone", "-q", "--filter=blob:none", "--no-checkout", s["repo"], str(d)], check=True)
        git(d, "fetch", "-q", "origin", s["branch"])
        git(d, "checkout", "-q", "--detach", f"origin/{s['branch']}")
        print(f"{sid:10} HEAD {head(sid, s)[:10]}  pin {s['pin'][:10]}")


def ref_drift(data, rid):
    r = data["refs"][rid]
    s = data["sources"][r["src"]]
    d = repo_dir(r["src"])
    h = head(r["src"], s)
    exists = bool(git(d, "ls-tree", h, "--", r["path"]).strip())
    if s["pin"] == h:
        return {"src": r["src"], "path": r["path"], "changed": False, "exists": exists, "commits": [], "added": 0, "deleted": 0}
    stat = git(d, "diff", "--numstat", f"{s['pin']}..{h}", "--", r["path"])
    add = dele = 0
    for line in stat.splitlines():
        a, b, *_ = line.split("\t")
        add += int(a) if a.isdigit() else 0
        dele += int(b) if b.isdigit() else 0
    commits = [c for c in git(d, "log", "--format=%h %cs %s", f"{s['pin']}..{h}", "--", r["path"]).splitlines() if c]
    return {"src": r["src"], "path": r["path"], "changed": bool(commits) or not exists, "exists": exists,
            "commits": commits[:20], "added": add, "deleted": dele}


def drift(data, video=None, quiet=False):
    p = plan()
    vids = {v[0]: v[3] for v in p["videos"]}
    if video:
        vids = {video: vids[video]}
    rids = sorted({r for rs in vids.values() for r in rs})
    refs = {rid: ref_drift(data, rid) for rid in rids}
    sources = {}
    for sid, s in data["sources"].items():
        h = head(sid, s)
        n = int(git(repo_dir(sid), "rev-list", "--count", f"{s['pin']}..{h}").strip() or 0)
        sources[sid] = {"pin": s["pin"], "head": h, "head_date": git(repo_dir(sid), "log", "-1", "--format=%cs", h).strip(),
                        "commits_since_pin": n, "volatile": bool(s.get("volatile"))}
    affected = {code: [r for r in rs if refs[r]["changed"]] for code, rs in vids.items()}
    affected = {k: v for k, v in affected.items() if v}
    out = {"generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"), "sources": sources, "refs": refs, "affected_videos": affected}
    if not video:
        OUT.mkdir(parents=True, exist_ok=True)
        (OUT / "drift.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    if not quiet:
        for sid, s in sources.items():
            print(f"{sid:10} {s['commits_since_pin']:4} commit mới từ pin" + (" (biến động)" if s["volatile"] else ""))
        for code, rs in affected.items():
            print(f"  {code}: " + ", ".join(f"{r} (+{refs[r]['added']}/-{refs[r]['deleted']}{'' if refs[r]['exists'] else ', ĐÃ XOÁ'})" for r in rs))
        print(f"{len(affected)}/{len(vids)} video có nguồn đổi so với pin")
    return out


def site(data):
    """So bản sao trên site với nguồn gốc ở HEAD: file thiếu, file thừa, file khác nội dung."""
    out = {"generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"), "mirrors": {}}
    for sid, s in data["sources"].items():
        m = s.get("mirror")
        if not m:
            continue
        of = data["sources"][m["of"]]
        hs, ho = head(sid, s), head(m["of"], of)
        for mp, op in m["paths"].items():
            fm = {l.split("\t")[1][len(mp) + 1:]: l.split()[2] for l in git(repo_dir(sid), "ls-tree", "-r", hs, "--", mp).splitlines()}
            fo = {l.split("\t")[1][len(op) + 1:]: l.split()[2] for l in git(repo_dir(m["of"]), "ls-tree", "-r", ho, "--", op).splitlines()}
            rep = {
                "site_commit": hs, "site_date": git(repo_dir(sid), "log", "-1", "--format=%cs", hs).strip(),
                "source_commit": ho, "source_date": git(repo_dir(m["of"]), "log", "-1", "--format=%cs", ho).strip(),
                "missing_on_site": sorted(set(fo) - set(fm)),
                "only_on_site": sorted(set(fm) - set(fo)),
                "outdated_on_site": sorted(k for k in set(fm) & set(fo) if fm[k] != fo[k]),
            }
            out["mirrors"][f"{sid}:{mp}"] = rep
            print(f"{sid}:{mp} (site {rep['site_date']}, nguồn {rep['source_date']}): thiếu {len(rep['missing_on_site'])}, "
                  f"cũ {len(rep['outdated_on_site'])}, chỉ có trên site {len(rep['only_on_site'])}")
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "site-drift.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    return out


def pin(data, sid):
    s = data["sources"][sid]
    h = head(sid, s)
    s["pin"], s["pinned_at"] = h, git(repo_dir(sid), "log", "-1", "--format=%cs", h).strip()
    SRC_FILE.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{sid}: pin -> {h[:10]} ({s['pinned_at']})")


def watch(data):
    fetch(data)
    d = drift(data)
    site(data)
    sys.path.insert(0, str(ROOT / "tools"))
    import review_gate
    stale = review_gate.stale_reviews(data, d)
    if not stale:
        print("Không video nào cần review lại.")
        return
    try:
        import tracker
    except Exception as e:  # thiếu khoá tracker thì chỉ in ra
        print("Không gọi được tracker:", e)
        tracker = None
    slug = plan()["channel"]["slug"]
    for code, why in stale.items():
        print(f"Cần review lại {code}: {why}")
        if tracker:
            try:
                tracker.step(f"{slug}:{code}", "Review nội dung", "todo", "Nguồn đã đổi: " + why)
            except Exception as e:
                print("  tracker lỗi:", str(e)[:200])


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["fetch", "drift", "diff", "path", "site", "pin", "watch"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--video")
    a = ap.parse_args()
    data = load()
    if a.cmd == "fetch":
        fetch(data)
    elif a.cmd == "drift":
        drift(data, a.video)
    elif a.cmd == "diff":
        r = data["refs"][a.arg]
        s = data["sources"][r["src"]]
        print(git(repo_dir(r["src"]), "diff", f"{s['pin']}..{head(r['src'], s)}", "--", r["path"]))
    elif a.cmd == "path":
        r = data["refs"][a.arg]
        print((repo_dir(r["src"]) / r["path"]).as_posix())
    elif a.cmd == "site":
        site(data)
    elif a.cmd == "pin":
        pin(data, a.arg)
    elif a.cmd == "watch":
        watch(data)
