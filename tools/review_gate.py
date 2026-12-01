"""Cổng review: video chỉ được lồng tiếng khi kịch bản đã qua review nhiều agent, và nguồn chưa đổi từ lúc review.

Kết quả review của một tập nằm ở episodes/<tập>/review/:
  <vai>.json      phát hiện của từng reviewer (nguon, su-that, dsh, su-pham)
  verdict.json    kết luận của trọng tài, ghi bằng lệnh `record` (không viết tay)

  python tools/review_gate.py record episodes/<tập> pass "<tóm tắt>"   # pass | fix | block
  python tools/review_gate.py check  episodes/<tập>                     # exit 0 nếu được đi tiếp
  python tools/review_gate.py status                                    # bảng mọi video: kịch bản, review, còn hợp lệ?

verdict.json ghi sha256 của script.md và commit HEAD của từng nguồn lúc review. `check` trả lỗi khi:
verdict khác pass; script.md bị sửa sau review; hoặc một ref của video đã đổi ở nguồn sau commit đó.
"""
import hashlib, json, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import sources  # noqa: E402

ROLES = ["nguon", "su-that", "dsh", "su-pham"]


def plan_refs():
    return {v[0]: v[3] for v in sources.plan()["videos"]}


def episode_dir(code):
    eps = sorted((ROOT / "episodes").glob(code.lower() + "-*"))
    return eps[0] if eps else None


def code_of(ep):
    return "-".join(Path(ep).name.split("-")[:2]).upper()


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def record(ep, verdict, summary=""):
    ep = Path(ep)
    assert verdict in ("pass", "fix", "block"), "verdict phải là pass | fix | block"
    data, code = sources.load(), code_of(ep)
    refs = plan_refs()[code]
    srcs = sorted({data["refs"][r]["src"] for r in refs})
    findings = {}
    for role in ROLES:
        f = ep / "review" / f"{role}.json"
        if f.exists():
            findings[role] = json.loads(f.read_text(encoding="utf-8"))
    missing = [r for r in ROLES if r not in findings and not (r == "dsh" and not any(s in ("dsh", "installer", "flow", "map") for s in srcs))]
    if verdict == "pass" and missing:
        sys.exit(f"Chưa đủ reviewer: thiếu {', '.join(missing)}")
    v = {
        "code": code, "verdict": verdict, "summary": summary,
        "reviewed_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "script_sha256": sha(ep / "script.md"),
        "refs": refs,
        "source_commits": {s: sources.head(s, data["sources"][s]) for s in srcs},
        "open_findings": sum(1 for f in findings.values() for x in f.get("findings", []) if x.get("severity") in ("cao", "high")),
    }
    (ep / "review").mkdir(exist_ok=True)
    (ep / "review" / "verdict.json").write_text(json.dumps(v, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{code}: {verdict} ({v['open_findings']} phát hiện mức cao)")


def why_invalid(ep, data=None):
    """Trả về lý do tập chưa được đi tiếp, hoặc None nếu hợp lệ."""
    ep = Path(ep)
    f = ep / "review" / "verdict.json"
    if not f.exists():
        return "chưa review"
    v = json.loads(f.read_text(encoding="utf-8"))
    if v["verdict"] != "pass":
        return f"verdict {v['verdict']}: {v.get('summary', '')}"
    if sha(ep / "script.md") != v["script_sha256"]:
        return "script.md đã sửa sau review"
    data = data or sources.load()
    changed = []
    for rid in v["refs"]:
        r = data["refs"][rid]
        s = data["sources"][r["src"]]
        old, new = v["source_commits"].get(r["src"]), sources.head(r["src"], s)
        if old and old != new:
            q = subprocess.run(["git", "-C", str(sources.repo_dir(r["src"])), "diff", "--quiet", f"{old}..{new}", "--", r["path"]])
            if q.returncode:
                changed.append(rid)
    if changed:
        return "nguồn đổi sau review: " + ", ".join(changed)
    return None


def stale_reviews(data, drift=None):
    """Video đã có verdict pass nhưng nay không còn hợp lệ (dùng cho `sources.py watch`)."""
    out = {}
    for code in plan_refs():
        ep = episode_dir(code)
        if not ep or not (ep / "review" / "verdict.json").exists():
            continue
        v = json.loads((ep / "review" / "verdict.json").read_text(encoding="utf-8"))
        if v["verdict"] != "pass":
            continue
        why = why_invalid(ep, data)
        if why:
            out[code] = why
    return out


def status():
    data = sources.load()
    rows = []
    for code in plan_refs():
        ep = episode_dir(code)
        if not ep:
            rows.append((code, "-", "-", ""))
            continue
        has = "có" if (ep / "script.md").exists() else "-"
        why = why_invalid(ep, data) if has == "có" else "chưa có kịch bản"
        rows.append((code, has, "OK" if not why else "chặn", why or ""))
    for r in rows:
        print(f"{r[0]:6} kịch bản:{r[1]:3} review:{r[2]:5} {r[3]}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    cmd = sys.argv[1]
    if cmd == "record":
        record(sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else "")
    elif cmd == "check":
        why = why_invalid(sys.argv[2])
        print("OK" if not why else "CHẶN: " + why)
        sys.exit(1 if why else 0)
    elif cmd == "status":
        status()
