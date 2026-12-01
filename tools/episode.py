"""Các bước sản xuất một tập sau khi đã có script.md, audio/ và scenes/<file>.py.
Dùng:
  python tools/episode.py durations episodes/p0-01-vi-sao-can-harness       # audio/*.mp3 -> scenes/durations.json (+0,4 s mỗi đoạn)
  python tools/episode.py srt       episodes/p0-01-vi-sao-can-harness       # script.md + audio -> subs/vi.srt
  python tools/episode.py assemble  episodes/p0-01-vi-sao-can-harness p0_01 # ghép media/videos/<p0_01>/1080p60/S??*.mp4 + audio -> <mã>-final.mp4
Quy ước: mỗi đoạn `## sNN-slug` trong script.md ứng với một Scene tên bắt đầu bằng `S<NN>` trong file Manim, dài bằng durations.json.
"""
import json, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def probe(f):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)]))


def segments(ep):
    md = (ep / "script.md").read_text(encoding="utf-8")
    return re.findall(r"^## (\S+)\n(.*?)(?=^## |\Z)", md, re.S | re.M)


def durations(ep):
    d = {f.stem: round(probe(f) + 0.4, 3) for f in sorted((ep / "audio").glob("s*.mp3"))}
    (ep / "scenes").mkdir(exist_ok=True)
    (ep / "scenes" / "durations.json").write_text(json.dumps(d, indent=1), encoding="utf-8")
    print(f"{len(d)} đoạn, tổng {sum(d.values()):.1f} s")


def ts(t):
    return f"{int(t // 3600):02}:{int(t % 3600 // 60):02}:{int(t % 60):02},{int((t % 1) * 1000):03}"


def srt(ep):
    dur = json.loads((ep / "scenes" / "durations.json").read_text(encoding="utf-8"))
    out, n, off = [], 1, 0.0
    for sid, txt in segments(ep):
        spoken = " ".join(l.strip() for l in txt.splitlines() if l.strip() and not l.startswith(">"))
        a = probe(ep / "audio" / f"{sid}.mp3")
        lines = []
        for p in [p for p in re.split(r"(?<=[.?!:])\s+", spoken) if p]:
            while len(p) > 90:
                k = p.rfind(", ", 0, 90)
                k = k if k > 30 else p.rfind(" ", 0, 90)
                lines.append(p[:k + 1].strip())
                p = p[k + 1:].strip()
            lines.append(p)
        total, t = sum(map(len, lines)), off + 0.1
        for l in lines:
            d = (a - 0.2) * len(l) / total
            out.append(f"{n}\n{ts(t)} --> {ts(t + d - 0.05)}\n{l}\n")
            n, t = n + 1, t + d
        off += dur[sid]
    (ep / "subs").mkdir(exist_ok=True)
    (ep / "subs" / "vi.srt").write_text("\n".join(out), encoding="utf-8")
    print(f"{n - 1} dòng phụ đề, {off:.1f} s")


def assemble(ep, module, quality=None):
    if quality is None:  # bản thật mới nhất: 1080p30 (render_all.sh -qh) hoặc 1080p60 cũ
        base = ROOT / "media" / "videos" / module
        quality = next((q for q in ("1080p30", "1080p60") if (base / q).exists()), "1080p30")
    vids = sorted((ROOT / "media" / "videos" / module / quality).glob("S[0-9][0-9]*.mp4"))
    segs = [sid for sid, _ in segments(ep)]
    assert len(vids) == len(segs), f"{len(vids)} cảnh nhưng {len(segs)} đoạn kịch bản"
    tmp = ep / "build"
    tmp.mkdir(exist_ok=True)
    parts = []
    for v, sid in zip(vids, segs):
        o = tmp / f"{sid}.mp4"
        subprocess.check_call(["ffmpeg", "-loglevel", "error", "-y", "-i", str(v), "-i", str(ep / "audio" / f"{sid}.mp3"),
                               "-filter_complex", "[1:a]apad[a]", "-map", "0:v", "-map", "[a]", "-shortest",
                               "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
                               "-c:a", "aac", "-b:a", "192k", "-ar", "48000", str(o)])
        parts.append(o)
    lst = tmp / "list.txt"
    lst.write_text("".join(f"file '{p.name}'\n" for p in parts), encoding="utf-8")
    code = ep.name.split("-")[0] + "-" + ep.name.split("-")[1]
    final = ep / f"{code}-final.mp4"
    subprocess.check_call(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(final)])
    print(f"{final} {probe(final):.1f} s")


if __name__ == "__main__":
    cmd, ep = sys.argv[1], Path(sys.argv[2])
    {"durations": lambda: durations(ep), "srt": lambda: srt(ep), "assemble": lambda: assemble(ep, sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else None)}[cmd]()
