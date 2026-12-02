"""Kiểm chống lặp khuôn kịch bản (flows/, FLOWS.md): độ dài, cụm từ có hạn mức, mở/kết giống 5 tập trước,
tên cảnh, số cảnh terminal/chip, luật flow trong data/flows.json. Ghi data/review/<MÃ>-lint.json, exit 1 khi vượt ngưỡng.
  python tools/script_lint.py P0-03 P0-04
  python tools/script_lint.py --all --summary
(Bản đầu do Codex viết, Claude chép vào repo và kiểm thử.)
"""
import argparse
import json
import re
import sys
from dataclasses import dataclass
from datetime import datetime
from difflib import SequenceMatcher
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TOTAL_WORDS = (750, 1000)
SEGMENT_WORDS = (40, 90)
SEGMENT_COUNT = (5, 12)
MAX_OUTLIER_SEGMENTS = 2
MAX_PHRASE_COUNT = 1
OPENING_PREFIX = "bạn giao cho"
OPENING_PREFIX_LOOKBACK = 4
SIMILARITY_LOOKBACK = 5
SIMILARITY_WARNING = 0.60
SIMILARITY_ERROR = 0.75
SLUG_SIMILARITY_WARNING = 0.50
MAX_TERMINAL_SEGMENTS = 3
MAX_CHIP_COUNT = 4
FLOW_LOOKBACK = 2

SEGMENT_HEADING = re.compile(r"## s[0-9]{2}-(\S+)")
CAPPED_PHRASES = {
    "không phải… mà…": re.compile(r"không phải[^.?!]{0,60}?\bmà\b"),
    **{
        phrase: re.compile(re.escape(phrase))
        for phrase in ("đánh đổi", "hãy xem từng bước", "quay lại", "theo bài giảng")
    },
}
VISUAL_KEYWORDS = (
    "chip", "icon_doc", "icon_agent", "icon_loop", "thẻ", "mũi tên",
    "bảng", "biểu đồ", "dòng thời gian", "chia đôi",
)
FLOW_FIELDS = {
    "flow": (re.compile(r"F(?:[1-9]|1[0-2])"), FLOW_LOOKBACK),
    "hook": (re.compile(r"H[1-7]"), 1),
    "ending": (re.compile(r"E[1-6]"), 1),
}
OLD_LAST_SLUGS = {"do-it-now", "lam-ngay", "viec-lam-ngay"}


@dataclass
class Episode:
    slugs: list
    narration: list
    visuals: list

    @property
    def opening(self):
        if not self.narration:
            return ""
        return re.split(r"[.?!:]", self.narration[0], maxsplit=1)[0].strip()

    @property
    def closing(self):
        if not self.narration:
            return ""
        sentences = re.findall(r"[^.?!]+(?:[.?!]+|$)", self.narration[-1])
        return " ".join(
            [sentence.strip() for sentence in sentences if sentence.strip()][-2:]
        )


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def publication_order():
    schedule = read_json(ROOT / "data" / "schedule.json")
    plan = read_json(ROOT / "data" / "plan.json")
    rank = {video[0]: index for index, video in enumerate(plan["videos"])}
    return sorted(
        schedule,
        key=lambda code: (datetime.fromisoformat(schedule[code]), rank.get(code, len(rank))),
    )


def script_paths(code):
    return sorted(ROOT.glob(f"episodes/{code.lower()}-*/script.md"))


def read_episode(path):
    slugs, narration, visuals = [], [], []
    spoken = pictured = None
    for line in path.read_text(encoding="utf-8-sig").splitlines()[1:]:
        if line.startswith("## "):
            heading = SEGMENT_HEADING.fullmatch(line.rstrip())
            spoken = pictured = None
            if heading:
                slugs.append(heading[1])
                spoken, pictured = [], []
                narration.append(spoken)
                visuals.append(pictured)
        elif spoken is not None and line.strip():
            if line.startswith(">"):
                pictured.append(line[1:].strip())
            else:
                spoken.append(line.strip())

    return Episode(slugs, [" ".join(lines) for lines in narration], visuals)


def check_similarity(field, value, previous, errors, warnings):
    if not value:
        return
    matches = (
        (SequenceMatcher(None, value.casefold(), other.casefold()).ratio(), code)
        for code, episode in previous
        if (other := getattr(episode, field))
    )
    ratio, code = max(matches, default=(0, ""), key=lambda match: match[0])
    message = f"{field.capitalize()} similarity with {code} is {ratio:.3f}."
    if ratio > SIMILARITY_ERROR:
        errors.append(message)
    elif ratio > SIMILARITY_WARNING:
        warnings.append(message)


def check_slugs(slugs, previous, errors, warnings):
    if not slugs:
        return
    slug_set = set(slugs)
    identical = [code for code, episode in previous if slugs == episode.slugs]
    if identical:
        errors.append(f"Identical scene sequence in {', '.join(identical)}.")

    matches = (
        (
            len(slug_set & other) / len(slug_set | other),
            code,
        )
        for code, episode in previous
        if (other := set(episode.slugs))
    )
    ratio, code = max(matches, default=(0, ""), key=lambda match: match[0])
    if ratio > SLUG_SIMILARITY_WARNING:
        warnings.append(f"Scene slug Jaccard similarity with {code} is {ratio:.3f}.")
    if slugs[0] == "hook" and slugs[-1] in OLD_LAST_SLUGS:
        warnings.append("Scene names match the old hook and action template.")


def check_flow(code, previous_codes, flows, errors):
    values = dict.fromkeys(FLOW_FIELDS)
    if flows is None:
        return values
    if code not in flows:
        errors.append("Missing flows.json entry.")
        return values
    if flows[code].get("flow") == "legacy":  # tập đã đăng theo khuôn cũ: không kiểm flow
        return {field: flows[code].get(field) for field in FLOW_FIELDS}

    for field, (pattern, lookback) in FLOW_FIELDS.items():
        value = flows[code].get(field)
        values[field] = value
        if not isinstance(value, str) or not pattern.fullmatch(value):
            errors.append(f"Invalid {field} ID {value!r}.")
            continue
        repeats = [
            other_code for other_code in previous_codes[-lookback:]
            if flows.get(other_code, {}).get(field) == value
        ]
        if repeats:
            errors.append(f"{field.capitalize()} {value} repeats {', '.join(repeats)}.")
    return values


def lint(code, episode, previous, previous_codes, flows, script_error=None):
    errors, warnings = [], []
    words = [len(segment.split()) for segment in episode.narration]
    total = sum(words)
    slugs = episode.slugs
    opening, closing = episode.opening, episode.closing
    spoken = " ".join(episode.narration).casefold()
    phrase_counts = {
        phrase: len(pattern.findall(spoken))
        for phrase, pattern in CAPPED_PHRASES.items()
    }
    visual_lines = [line.casefold() for block in episode.visuals for line in block]
    visual_counts = {
        keyword: sum(line.count(keyword) for line in visual_lines)
        for keyword in VISUAL_KEYWORDS
    }
    visual_counts["terminal_segments"] = sum(
        any("terminal" in line.casefold() for line in block)
        for block in episode.visuals
    )
    flow_values = dict.fromkeys(FLOW_FIELDS)

    if script_error:
        errors.append(script_error)
    else:
        if not TOTAL_WORDS[0] <= total <= TOTAL_WORDS[1]:
            errors.append(f"{total} narration words, expected {TOTAL_WORDS[0]}–{TOTAL_WORDS[1]}.")
        if not SEGMENT_COUNT[0] <= len(slugs) <= SEGMENT_COUNT[1]:
            errors.append(f"{len(slugs)} segments, expected {SEGMENT_COUNT[0]}–{SEGMENT_COUNT[1]}.")

        outliers = 0
        for index, (slug, count) in enumerate(zip(slugs, words), start=1):
            if not SEGMENT_WORDS[0] <= count <= SEGMENT_WORDS[1]:
                warnings.append(
                    f"Segment {index} ({slug}) has {count} narration words, "
                    f"expected {SEGMENT_WORDS[0]}–{SEGMENT_WORDS[1]}."
                )
                outliers += 1
        if outliers > MAX_OUTLIER_SEGMENTS:
            errors.append(f"{outliers} segments fall outside the narration word range.")

        for phrase, count in phrase_counts.items():
            if count > MAX_PHRASE_COUNT:
                errors.append(f"“{phrase}” occurs {count} times, limit {MAX_PHRASE_COUNT}.")

        if opening.casefold().startswith(OPENING_PREFIX):
            repeats = [
                other_code
                for other_code, other in previous[-OPENING_PREFIX_LOOKBACK:]
                if other.opening.casefold().startswith(OPENING_PREFIX)
            ]
            if repeats:
                errors.append(f"Opening “{OPENING_PREFIX}” repeats {', '.join(repeats)}.")

        for field, value in (("opening", opening), ("closing", closing)):
            check_similarity(field, value, previous, errors, warnings)
        if all(
            phrase in closing.casefold()
            for phrase in ("video tiếp theo", "việc bạn làm được ngay")
        ):
            warnings.append("Closing uses the old next-video and immediate-action template.")
        check_slugs(slugs, previous, errors, warnings)

        if visual_counts["terminal_segments"] > MAX_TERMINAL_SEGMENTS:
            errors.append(
                f"Terminal appears in {visual_counts['terminal_segments']} segments, "
                f"limit {MAX_TERMINAL_SEGMENTS}."
            )
        if visual_counts["chip"] > MAX_CHIP_COUNT:
            errors.append(f"“chip” occurs {visual_counts['chip']} times, limit {MAX_CHIP_COUNT}.")

        flow_values = check_flow(code, previous_codes, flows, errors)

    return {
        "code": code,
        "ok": not errors,
        "errors": errors,
        "warnings": warnings,
        "metrics": {
            "words_total": total,
            "words_per_segment": words,
            "segments": len(slugs),
            "capped_phrases": phrase_counts,
            "opening": opening,
            "closing": closing,
            "slugs": slugs,
            "visual_counts": visual_counts,
            **flow_values,
        },
    }


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Lint episode scripts.")
    parser.add_argument("codes", nargs="*", metavar="CODE")
    parser.add_argument("--all", action="store_true", help="Lint scheduled scripts.")
    parser.add_argument("--summary", action="store_true", help="Suppress JSON on stdout.")
    parser.add_argument("--out-dir", type=Path, default=ROOT / "data" / "review")
    args = parser.parse_args()
    if args.all == bool(args.codes):
        parser.error("Supply episode codes or --all.")

    requested = list(dict.fromkeys(code.upper() for code in args.codes))
    if any(not re.fullmatch(r"[A-Z0-9]+(?:-[A-Z0-9]+)+", code) for code in requested):
        parser.error("Episode codes must use letters or digits separated by hyphens.")

    scheduled = publication_order()
    paths = {code: script_paths(code) for code in dict.fromkeys(scheduled + requested)}
    scheduled_with_scripts = [code for code in scheduled if paths[code]]
    positions = {code: index for index, code in enumerate(scheduled_with_scripts)}
    codes = scheduled_with_scripts if args.all else requested

    flow_path = ROOT / "data" / "flows.json"
    flows = None
    if flow_path.is_file():
        flows = {entry["code"]: entry for entry in read_json(flow_path)}
    else:
        print("Warning: data/flows.json is missing. Flow checks skipped.")

    episodes = {}
    args.out_dir.mkdir(parents=True, exist_ok=True)
    failed = total_errors = total_warnings = 0
    for code in codes:
        position = positions.get(code, 0)
        previous_codes = scheduled_with_scripts[
            max(0, position - SIMILARITY_LOOKBACK):position
        ]
        previous = []
        for other_code in previous_codes:
            if len(paths[other_code]) == 1:
                if other_code not in episodes:
                    episodes[other_code] = read_episode(paths[other_code][0])
                previous.append((other_code, episodes[other_code]))

        script_error = None
        if len(paths[code]) == 1:
            if code not in episodes:
                episodes[code] = read_episode(paths[code][0])
            episode = episodes[code]
        else:
            script_error = "No script.md found." if not paths[code] else "Multiple scripts found."
            episode = Episode([], [], [])

        result = lint(code, episode, previous, previous_codes, flows, script_error)
        payload = json.dumps(result, ensure_ascii=False, indent=2)
        (args.out_dir / f"{code}-lint.json").write_text(payload + "\n", encoding="utf-8")

        error_count, warning_count = len(result["errors"]), len(result["warnings"])
        total_errors += error_count
        total_warnings += warning_count
        failed += bool(error_count)
        status = "FAIL" if error_count else "PASS"
        print(f"{code} {status} · {error_count} errors · {warning_count} warnings")
        if not args.summary:
            print(payload)

    print(
        f"Total {len(codes)} · {len(codes) - failed} passed · {failed} failed · "
        f"{total_errors} errors · {total_warnings} warnings"
    )
    return int(bool(failed))


if __name__ == "__main__":
    sys.exit(main())
