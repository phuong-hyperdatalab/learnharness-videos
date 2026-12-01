"""P0-01 · Mô hình mạnh vẫn thất bại: vì sao AI coding agent cần harness.
Mỗi class S<NN>... ứng với một đoạn trong script.md và dài đúng durations.json[key].
Mốc thời gian dựng hình lấy theo vị trí cụm từ trong lời đọc (cue), nên hình khớp lời mà không cần chép số giây.
"""
import json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "templates"))
from harness import *  # noqa
from bbg import _tint  # noqa
from manim import (  # noqa
    Scene, FadeIn, FadeOut, Create, GrowFromEdge, VGroup, Rectangle, RoundedRectangle, Line, Dot, Text, Arrow, Circle,
    DashedVMobject, UP, DOWN, LEFT, RIGHT, ORIGIN, DL, NORMAL, BOLD, LaggedStart,
)

DUR = json.loads((HERE / "durations.json").read_text(encoding="utf-8"))
TITLE = "Mô hình mạnh vẫn thất bại"


def _narration():
    out, key = {}, None
    for ln in (HERE.parent / "script.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"^## (s\d+\S*)", ln)
        if m:
            key = m.group(1)
            out[key] = ""
        elif key and ln.strip() and not ln.startswith(">"):
            out[key] += ln.strip() + " "
    return {k: v.lower() for k, v in out.items()}


NARR = _narration()


class Seg(Scene):
    key = ""
    sec = ""

    def setup(self):
        self.add(header(TITLE, self.sec))

    def cue(self, phrase, lead=0.25):
        """Giây mà lời đọc tới cụm từ này (ước theo vị trí ký tự), trừ một chút để hình tới trước tiếng."""
        s = NARR[self.key]
        i = s.find(phrase.lower())
        if i < 0:
            raise ValueError(f"{self.key}: không thấy cụm '{phrase}' trong lời đọc")
        return max(0.0, DUR[self.key] * i / len(s) - lead)

    def at(self, phrase):
        t = self.cue(phrase) if isinstance(phrase, str) else phrase
        if t > self.time:
            self.wait(t - self.time)

    def show(self, *mobs, rt=0.45, lag=0.15):
        reveal(self, *mobs, rt=rt, lag=lag)

    def fill(self):
        left = DUR[self.key] - self.time
        if left > 0.02:
            self.wait(left)

    def run_pulse(self, a, color=CYAN, rt=0.5):
        d, an = pulse(a, color, rt)
        self.play(an, run_time=rt)
        self.remove(d)


# ---------- tiện ích ----------
def tn(label, color, w=None, size=0.3, h=0.62):
    return node(label, color, "tint", w=w, h=h, size=size)


def src(s):
    return text(s, 0.22, MUTE, NORMAL).to_corner(DL, buff=0.35)


def mono(s, size=0.3, color=INK):
    return Text(s, font=MONO, color=color).scale(size)


def recolor(n, color):
    """Animation đổi màu một khối tint."""
    return n[0].animate.set_stroke(color).set_fill(_tint(color))


def frame(w, h, pos, label="", color="#D4D4D4", label_color=INK):
    box = RoundedRectangle(corner_radius=0.2, width=w, height=h, stroke_color=color, stroke_width=2.5,
                           fill_color=PANEL, fill_opacity=0.45).move_to(pos)
    dashed = DashedVMobject(box.copy().set_fill(opacity=0), num_dashes=int((w + h) * 5), dashed_ratio=0.55)
    g = VGroup(box.copy().set_stroke(width=0), dashed)
    if label:
        g.add(text(label, 0.36, label_color).next_to(box, UP, buff=0.12))
    return g


def box2(lines, color, w, size=0.28, h=1.0):
    r = RoundedRectangle(corner_radius=0.18, width=w, height=h, fill_color=_tint(color), fill_opacity=1,
                         stroke_color=color, stroke_width=3)
    t = VGroup(*[text(l, size) for l in lines]).arrange(DOWN, buff=0.1).move_to(r)
    return VGroup(r, t)


def icon_question(s=0.55, color=RED):
    c = Circle(radius=s / 2, color=color, stroke_width=SW)
    return VGroup(c, text("?", s * 0.75, color).move_to(c))


def icon_sessions(s=0.6, color=RED):
    a = RoundedRectangle(corner_radius=0.04, width=s * 0.42, height=s * 0.6, color=color, stroke_width=SW)
    b = a.copy()
    g = VGroup(a, b).arrange(RIGHT, buff=s * 0.3)
    gap = DashedVMobject(Line(a.get_right(), b.get_left(), color=color, stroke_width=SW * 0.8), num_dashes=3)
    return VGroup(g, gap)


# =====================================================================
class S01Hook(Seg):
    key, sec = "s01-hook", "Vì sao cần harness"

    def construct(self):
        term = terminal(["# đang làm việc... 20 phút", "✔ Xong rồi!"], title="agent", width=5.4, size=0.34)
        term.move_to([-3.4, 0.9, 0])
        rows = term[3]
        rows[1].set_color(GREEN)
        ag = icon_agent(0.6).next_to(term, UP, buff=0.2).align_to(term, LEFT)
        self.show(ag, VGroup(term[0], term[1], term[2]))
        self.at("nó chạy")
        self.show(rows[0])
        self.at("rồi báo")
        self.show(rows[1])

        test = tn("Test cũ", GREEN, w=2.4, size=0.34).move_to([3.4, 0.9, 0])
        ok = icon_check(0.3).next_to(test, RIGHT, buff=0.2)
        a = arrow(term, test, "mở code")
        self.at("bạn mở code")
        draw(self, a)
        self.show(test, ok)

        c1 = chip("tính năng mới làm hỏng test", RED, 0.28).move_to([3.4, -0.1, 0])
        c2 = chip("sửa lỗi này sinh lỗi khác", RED, 0.28).move_to([3.4, -0.75, 0])
        c3 = chip("không hẳn thứ bạn yêu cầu", RED, 0.28).move_to([3.4, -1.4, 0])
        bad = icon_cross(0.3).move_to(ok)
        self.at("nhưng test cũ đỏ")
        self.play(recolor(test, RED), FadeOut(ok), FadeIn(bad), FadeIn(c1, shift=UP * 0.08), run_time=0.5)
        self.at("một lỗi được sửa")
        self.show(c2)
        self.at("và kết quả cuối cùng")
        self.show(c3)

        swap = tn("Đổi sang mô hình đắt hơn?", CYAN, size=0.34).move_to([-3.4, -2.3, 0])
        self.at("phản xạ đầu tiên")
        self.show(swap)
        self.at("khoan đã")
        wait_ = text("Khoan đã: xem từng bước", 0.36, CYAN).move_to([3.0, -2.3, 0])
        self.play(swap.animate.set_opacity(0.35), FadeIn(wait_, shift=UP * 0.08), run_time=0.5)
        self.fill()


class S02BenchmarkGap(Seg):
    key, sec = "s02-benchmark-gap", "Khoảng cách năng lực"

    def construct(self):
        base, full, bw, bx = -2.0, 4.0, 1.3, -5.0
        ghost = Rectangle(width=bw, height=full, stroke_color="#5A5A5A", stroke_width=2).move_to([bx, base + full / 2, 0])
        bar = Rectangle(width=bw, height=full * 0.772, fill_color=CYAN, fill_opacity=1, stroke_width=0)
        bar.move_to([bx, base + full * 0.772 / 2, 0])
        pct = text("77,2%", 0.5, CYAN).next_to(ghost, UP, buff=0.12)
        l1 = text("SWE-bench Verified", 0.28).next_to(ghost, DOWN, buff=0.15)
        l2 = text("Claude Sonnet 4.5", 0.24, MUTE, NORMAL).next_to(l1, DOWN, buff=0.08)
        s = src("Anthropic, 29/09/2025")
        self.show(ghost, l2, s)
        self.at("đạt 77,2")
        self.play(GrowFromEdge(bar, DOWN), FadeIn(pct), FadeIn(l1), run_time=0.9)

        x1, x2 = -0.7, 4.5
        ys = [1.1, 0.25, -0.6]
        h1 = text("Benchmark", 0.34, CYAN).move_to([x1, 1.95, 0])
        h2 = text("Việc thật", 0.34, RED).move_to([x2, 1.95, 0])
        b = [tn(t, CYAN, w=3.2).move_to([x1, y, 0]) for t, y in zip(("mô tả vấn đề rõ", "có sẵn test", "môi trường sẵn sàng"), ys)]
        r = [tn(t, RED, w=3.6).move_to([x2, y, 0]) for t, y in zip(("yêu cầu mơ hồ", "không có test", "quy tắc ẩn trong code"), ys)]
        self.at("nhưng các bài trong benchmark")
        self.show(h1, b[0])
        self.at("và có sẵn test")
        self.show(b[1], b[2], lag=0.5, rt=0.8)
        self.at("việc hằng ngày")
        self.show(h2)
        self.at("yêu cầu mơ hồ")
        self.show(r[0])
        self.at("không có test")
        self.show(r[1])
        self.at("quy tắc nghiệp vụ")
        self.show(r[2])

        y = -1.55
        gap = VGroup(Line([x1, y, 0], [x2, y, 0], color=INK, stroke_width=3),
                     Line([x1, y - 0.14, 0], [x1, y + 0.14, 0], color=INK, stroke_width=3),
                     Line([x2, y - 0.14, 0], [x2, y + 0.14, 0], color=INK, stroke_width=3))
        gl = text("Khoảng cách năng lực", 0.4, CYAN).move_to([(x1 + x2) / 2, y - 0.45, 0])
        self.at("khoảng chênh giữa")
        self.play(Create(gap[0]), FadeIn(gap[1]), FadeIn(gap[2]), run_time=0.7)
        self.at("được gọi là khoảng cách")
        self.show(gl)
        note = tn("phần lớn không nằm trong mô hình", PURPLE, size=0.32).move_to([(x1 + x2) / 2, -2.85, 0])
        self.at("và phần lớn")
        self.show(note)
        self.fill()


class S03SameHorse(Seg):
    key, sec = "s03-same-horse", "Cùng mô hình, khác harness"

    def construct(self):
        yt, yb = 1.5, -1.55
        prompt = chip("trình tạo game retro 2D", YELLOW, 0.24).move_to([-5.55, 0.0, 0])
        pl = text("cùng một prompt", 0.24, MUTE, NORMAL).next_to(prompt, DOWN, buff=0.1)
        s = src("Anthropic, bài harness-design-long-running-apps")
        self.show(s)
        self.at("cùng một prompt")
        self.show(prompt, pl)

        m1 = node("Opus 4.5", CYAN, w=1.8).move_to([-1.9, yt, 0])
        m2 = node("Opus 4.5", CYAN, w=1.8).move_to([-1.9, -1.1, 0])
        px = prompt.get_x()
        e1 = elbow([[px, prompt.get_top()[1] + 0.08, 0], [px, yt, 0], [m1.get_left()[0] - 0.1, yt, 0]])
        self.at("cùng một mô hình")
        self.show(m1, m2)

        bare = text("chạy trần", 0.26, MUTE, NORMAL).next_to(m1, DOWN, buff=0.12)
        r1 = tn("thực thể không phản hồi input", RED, w=4.6, size=0.28).move_to([4.3, yt, 0])
        c1 = text("20 phút · 9 đô la", 0.32).next_to(r1, UP, buff=0.14)
        a1 = arrow(m1, r1)
        self.at("lần đầu chạy trần")
        draw(self, e1)
        self.show(bare)
        self.at("mất hai mươi phút")
        draw(self, a1)
        self.show(c1)
        self.at("ứng dụng mở được")
        self.show(r1)

        agents = VGroup(*[tn(t, PURPLE, w=1.4, size=0.25, h=0.5) for t in ("planner", "generator", "evaluator")])
        agents.arrange(RIGHT, buff=0.12).move_to([-1.9, -2.0, 0])
        hz = frame(4.9, 1.95, [-1.9, -1.55, 0], "harness", PURPLE, PURPLE)
        e2 = elbow([[px, pl.get_bottom()[1] - 0.08, 0], [px, yb, 0], [-4.45, yb, 0]])
        self.at("lần hai chạy trong harness")
        self.bring_to_back(hz)
        self.play(FadeIn(hz), run_time=0.5)
        self.bring_to_back(hz)
        draw(self, e2)
        self.at("lập kế hoạch")
        self.play(LaggedStart(*[FadeIn(x, shift=UP * 0.08) for x in agents], lag_ratio=0.6), run_time=1.6)

        r2 = box2(["di chuyển được, vật lý còn thô,", "chưa hoàn thành"], YELLOW, 4.6).move_to([4.3, yb, 0])
        c2 = text("6 giờ · 200 đô la", 0.32).next_to(r2, UP, buff=0.14)
        a2 = arrow(hz[0], r2)
        self.at("mất sáu giờ")
        draw(self, a2)
        self.show(c2)
        self.at("lần này lối chơi")
        self.show(r2)

        self.at("mô hình không đổi")
        self.play(m1[0].animate.set_stroke(INK, 5), m2[0].animate.set_stroke(INK, 5), run_time=0.4)
        self.at("thứ thay đổi là harness")
        self.play(hz[1].animate.set_stroke(CYAN, 4), hz[2].animate.set_color(CYAN),
                  m1[0].animate.set_stroke(CYAN, 3), m2[0].animate.set_stroke(CYAN, 3), run_time=0.5)
        self.fill()


class S04WhatIsHarness(Seg):
    key, sec = "s04-what-is-harness", "Harness là gì?"

    def construct(self):
        model = node("Trọng số mô hình", CYAN, w=3.3, size=0.36).move_to([0, 0.05, 0])
        self.show(model)
        hz = frame(12.6, 4.0, [0, 0.0, 0], "Harness = mọi thứ bên ngoài", PURPLE, PURPLE)
        self.at("đó là toàn bộ")
        self.bring_to_back(hz)
        self.play(FadeIn(hz), run_time=0.6)
        self.bring_to_back(hz)

        def card(ic, label, pos):
            g = VGroup(ic, tn(label, PURPLE, size=0.3)).arrange(RIGHT, buff=0.18)
            return g.move_to(pos)

        cards = [
            card(icon_doc(0.5, PURPLE), "Hướng dẫn", [-3.9, 1.25, 0]),
            card(icon_gear(0.5, PURPLE), "Công cụ", [3.9, 1.25, 0]),
            card(icon_server(0.5, PURPLE), "Môi trường", [-3.9, -1.2, 0]),
            card(icon_db(0.42, PURPLE), "Quản lý trạng thái", [0, -1.35, 0]),
            card(icon_check(0.36, PURPLE), "Phản hồi xác minh", [3.9, -1.2, 0]),
        ]
        for c, q in zip(cards, ("hướng dẫn bạn đưa", "công cụ nó được dùng", "môi trường nó chạy", "cách lưu trạng thái", "và tín hiệu")):
            self.at(q)
            self.show(c)
        self.at("cái gì không phải")
        self.play(model[0].animate.set_stroke(INK, 5), run_time=0.4)
        self.play(model[0].animate.set_stroke(CYAN, 3), run_time=0.4)

        bad = tn("không đáng tin cậy", RED, w=3.0).move_to([-3.6, -2.95, 0])
        good = tn("đáng tin cậy", GREEN, w=3.0).move_to([3.6, -2.95, 0])
        a = arrow(bad, good, "Codex + harness tốt")
        s = src("OpenAI, Harness engineering")
        self.at("theo openai")
        self.show(s, bad)
        self.at("sang đáng tin cậy")
        draw(self, a)
        self.show(good)
        self.at("mà đổi hẳn về chất")
        self.run_pulse(a, rt=0.7)
        self.fill()


class S05FailureModes(Seg):
    key, sec = "s05-failure-modes", "Năm chỗ agent bị kẹt"

    def construct(self):
        doc = icon_doc(0.55, RED).set_opacity(0.45)
        data = [
            (icon_question(0.5), "Yêu cầu mơ hồ → agent đoán", "“thêm tìm kiếm”: tìm gì? có phân trang không?", "một, yêu cầu mơ hồ", "bạn nói thêm tìm kiếm"),
            (doc, "Quy ước không viết ra", "nhóm dùng SQLAlchemy 2.0, agent viết kiểu 1.x", "hai, quy ước", "cả nhóm dùng"),
            (icon_gear(0.5, RED), "Môi trường thiếu → sửa môi trường", "đốt ngữ cảnh vào lỗi cài gói", "ba, môi trường", "agent đốt ngữ cảnh"),
            (icon_check(0.36, RED), "Không cách xác minh → tự cho là xong", "không test, không lint", "bốn, không có cách", "không test, không lint"),
            (icon_sessions(0.6), "Mất trạng thái giữa các phiên", "mỗi phiên mới khám phá dự án từ đầu", "năm, mất trạng thái", "mỗi phiên mới"),
        ]
        for i, (ic, label, detail, q1, q2) in enumerate(data):
            y = 2.05 - i * 1.08
            b = badge(i + 1).move_to([-6.35, y, 0])
            ic.move_to([-5.6, y, 0])
            n = tn(label, RED, w=5.6, size=0.29)
            n.move_to([-2.1, y, 0])
            d = text(detail, 0.26, MUTE, NORMAL)
            d.move_to([1.1 + d.width / 2, y, 0])
            self.at(q1)
            self.show(b, ic, n)
            self.at(q2)
            self.show(d)
        self.fill()


class S06VerificationGap(Seg):
    key, sec = "s06-verification-gap", "Khoảng cách xác minh"

    def construct(self):
        base, bw = -0.75, 1.1
        xa, xb = -4.6, -2.7
        ha, hb = 2.9, 1.4
        ba = Rectangle(width=bw, height=ha, fill_color=CYAN, fill_opacity=1, stroke_width=0).move_to([xa, base + ha / 2, 0])
        bb = Rectangle(width=bw, height=hb, fill_color=GREEN, fill_opacity=1, stroke_width=0).move_to([xb, base + hb / 2, 0])
        la = text("Agent tự tin", 0.27).move_to([xa, base - 0.25, 0])
        lb = text("Đúng thực tế", 0.27).move_to([xb, base - 0.25, 0])
        self.at("khoảng chênh giữa")
        self.play(GrowFromEdge(ba, DOWN), FadeIn(la), run_time=0.7)
        self.at("độ đúng thật")
        self.play(GrowFromEdge(bb, DOWN), FadeIn(lb), run_time=0.7)
        gap = Rectangle(width=bw, height=ha - hb, fill_color=RED, fill_opacity=0.35, stroke_color=RED, stroke_width=2.5)
        gap.move_to([xb, base + hb + (ha - hb) / 2, 0])
        gl = text("Khoảng cách xác minh", 0.36, RED)
        gl.move_to([xb + bw / 2 + 0.25 + gl.width / 2, gap.get_y(), 0])
        self.at("được gọi là khoảng cách")
        self.play(FadeIn(gap), FadeIn(gl, shift=UP * 0.08), run_time=0.5)

        ag = icon_agent(0.7).move_to([3.3, 1.75, 0])
        say = chip("Tôi xong rồi!", GREEN, 0.3).next_to(ag, RIGHT, buff=0.3)
        x = icon_cross(0.3).next_to(say, RIGHT, buff=0.2)
        why = text("chưa xong: thất bại phổ biến nhất", 0.26, RED).move_to([4.3, 0.95, 0])
        self.at("agent nói tôi xong rồi")
        self.show(ag, say)
        self.at("khi chưa xong")
        self.show(x, why)

        tw, tx, ty = 6.0, -2.15, -2.3
        tube = RoundedRectangle(corner_radius=0.1, width=tw, height=0.46, stroke_color=INK, stroke_width=2.5).move_to([tx, ty, 0])
        fillr = Rectangle(width=tw - 0.12, height=0.34, fill_color=CYAN, fill_opacity=1, stroke_width=0).move_to(tube)
        tl = text("Ngữ cảnh còn lại", 0.27).next_to(tube, UP, buff=0.12).align_to(tube, LEFT)
        self.at("anthropic còn thấy")
        self.show(tube, fillr, tl)
        self.at("ngữ cảnh sắp cạn")
        self.play(fillr.animate.stretch(0.14, 0, about_edge=LEFT).set_fill(RED), run_time=2.0)
        ca = chip("context anxiety: bỏ qua xác minh", RED, 0.27)
        ca.move_to([tube.get_right()[0] + 0.35 + ca.width / 2, ty, 0])
        self.at("họ gọi đó là context anxiety")
        self.show(ca)
        done = tn("Điều kiện hoàn thành = chạy được bằng lệnh", GREEN, size=0.3).move_to([0, -3.2, 0])
        self.at("nếu không có điều kiện")
        self.show(done)
        self.fill()


class S07DiagnosticLoop(Seg):
    key, sec = "s07-diagnostic-loop", "Vòng lặp chẩn đoán"

    def construct(self):
        p1 = VGroup(badge(1), node("Kiểm tra harness", PURPLE, size=0.36)).arrange(RIGHT, buff=0.18)
        p2 = VGroup(badge(2), tn("Đổi mô hình", CYAN, size=0.36)).arrange(RIGHT, buff=0.18)
        p1.move_to([-3.0, 0.5, 0])
        p2.move_to([3.0, 0.5, 0])
        pa = arrow(p1, p2, "rồi mới")
        self.at("kiểm tra harness trước")
        self.show(p1)
        self.at("đổi mô hình sau")
        draw(self, pa)
        self.show(p2)
        dflt = text("mặc định: lỗi ở harness", 0.34, PURPLE).move_to([0, -0.7, 0])
        self.at("hãy mặc định")
        self.show(dflt)
        self.at("cách làm là vòng lặp")
        self.play(FadeOut(VGroup(p1, p2, pa, dflt)), run_time=0.4)

        xl, xr, yt, yb = -5.6, -1.9, 1.5, -0.3
        run = node("Chạy", CYAN, w=1.6).move_to([xl, yt, 0])
        obs = tn("Quan sát lỗi", CYAN, w=2.3).move_to([xr, yt, 0])
        cls = tn("Quy về một lớp", CYAN, w=2.6).move_to([xr, yb, 0])
        fix = tn("Sửa lớp đó", CYAN, w=2.2).move_to([xl, yb, 0])
        loop = icon_loop(0.8).move_to([(xl + xr) / 2 - 0.1, (yt + yb) / 2, 0])
        a1, a2, a3, a4 = arrow(run, obs), arrow(obs, cls), arrow(cls, fix), arrow(fix, run)
        self.show(loop)
        self.at("chạy agent")
        self.show(run)
        self.at("quan sát lỗi")
        draw(self, a1, rt=0.35)
        self.show(obs, rt=0.35)
        self.at("quy lỗi về")
        draw(self, a2, rt=0.35)
        self.show(cls, rt=0.35)

        lx = 3.4
        names = ("Đặc tả tác vụ", "Ngữ cảnh", "Môi trường", "Xác minh", "Trạng thái")
        layers = [tn(t, PURPLE, w=2.8, h=0.56).move_to([lx, 1.8 - i * 0.7, 0]) for i, t in enumerate(names)]
        lf = frame(3.4, 3.8, [lx, 0.4, 0], "5 lớp")
        al = elbow([[cls.get_right()[0] + 0.1, yb, 0], [lx - 1.75, yb, 0]], "lớp nào?", label_at=0)
        self.at("một trong năm lớp")
        self.bring_to_back(lf)
        self.play(FadeIn(lf), run_time=0.4)
        self.bring_to_back(lf)
        draw(self, al, rt=0.4)
        for l, q in zip(layers, ("đặc tả tác vụ", "ngữ cảnh, môi trường", "môi trường, xác minh", "xác minh, hoặc", "hoặc trạng thái")):
            self.at(q)
            self.show(l, rt=0.3)
        self.at("sửa đúng lớp đó")
        self.play(recolor(layers[3], CYAN), run_time=0.3)
        draw(self, a3, rt=0.35)
        self.show(fix, rt=0.35)
        self.at("rồi chạy lại")
        draw(self, a4, rt=0.4)
        self.run_pulse(a4, rt=0.4)

        doc = labeled(icon_doc(0.6, YELLOW), "nhật ký", YELLOW, 0.26).move_to([-6.0, -2.55, 0])

        def row(ic, label, color):
            return VGroup(ic, tn(label, color, size=0.26, h=0.54)).arrange(RIGHT, buff=0.14)

        rows = VGroup(row(icon_check(0.28), "việc 1 · đạt", GREEN),
                      row(icon_cross(0.26), "việc 2 · hỏng · Xác minh", RED),
                      row(icon_cross(0.26), "việc 3 · hỏng · Xác minh", RED)).arrange(RIGHT, buff=0.35)
        rows.move_to([0.6, -2.55, 0])
        self.at("ghi một cuốn nhật ký")
        self.show(doc)
        for r, q in zip(rows, ("việc nào đạt", "việc nào hỏng", "hỏng ở lớp nào")):
            self.at(q)
            self.show(r, rt=0.35)
        neck = text("điểm nghẽn", 0.28, RED)
        neck.move_to([layers[3].get_right()[0] + 0.25 + neck.width / 2, layers[3].get_y(), 0])
        self.at("sau vài vòng")
        self.play(recolor(layers[3], RED), FadeIn(neck), run_time=0.5)
        self.fill()


class S08OpenAIExperiment(Seg):
    key, sec = "s08-openai-experiment", "Thí nghiệm của OpenAI"

    def construct(self):
        y, x0, x1 = 0.9, -4.3, 4.3
        d0 = Dot([x0, y, 0], radius=0.11, color=INK)
        d1 = Dot([x1, y, 0], radius=0.11, color=CYAN)
        t0 = text("08/2025", 0.38).move_to([x0, y + 0.5, 0])
        users = VGroup(*[icon_user(0.42) for _ in range(3)]).arrange(RIGHT, buff=0.14).move_to([x0, y - 0.6, 0])
        s0 = text("repo trống · 3 kỹ sư", 0.28).move_to([x0, y - 1.15, 0])
        s = src("OpenAI, Harness engineering")
        self.show(s, d0, t0)
        self.at("ba kỹ sư openai")
        self.show(users, s0)
        rule = VGroup(icon_agent(0.5), tn("chỉ Codex viết code", CYAN, size=0.3)).arrange(RIGHT, buff=0.18).move_to([0, y + 0.85, 0])
        self.at("với một quy tắc")
        self.show(rule)

        line = Arrow([x0, y, 0], [x1, y, 0], buff=0.18, stroke_width=3, color=INK, tip_length=0.16,
                     max_tip_length_to_length_ratio=0.2, max_stroke_width_to_length_ratio=10)
        t1 = text("5 tháng sau", 0.38, CYAN).move_to([x1, y + 0.5, 0])
        s1 = text("khoảng 1 triệu dòng code", 0.3).move_to([x1, y - 0.55, 0])
        self.at("năm tháng sau")
        self.play(Create(line), run_time=0.8)
        self.show(d1, t1)
        self.at("repo có khoảng")
        self.show(s1)

        cs = VGroup(tn("7 kỹ sư", YELLOW, size=0.32), tn("khoảng 1.500 PR", GREEN, size=0.32),
                    tn("3,5 PR / kỹ sư / ngày", GREEN, size=0.32)).arrange(RIGHT, buff=0.4).move_to([0, -1.35, 0])
        for c, q in zip(cs, ("nhóm lên bảy kỹ sư", "và đã gộp", "trung bình ba phẩy năm")):
            self.at(q)
            self.show(c)

        lack = tn("lúc đầu chậm: thiếu công cụ và cấu trúc", RED, size=0.28).move_to([-3.2, -2.65, 0])
        ask = node("agent đang thiếu năng lực gì?", CYAN, size=0.3).move_to([3.6, -2.65, 0])
        a = arrow(lack, ask)
        self.at("lúc đầu tiến độ")
        self.show(lack)
        self.at("mà hỏi agent đang thiếu")
        draw(self, a)
        self.show(ask)
        self.fill()


class S09SmallerExample(Seg):
    key, sec = "s09-smaller-example", "Ví dụ: nhóm FastAPI"

    def construct(self):
        fl = frame(6.4, 4.5, [-3.45, -0.2, 0], "Trước")
        fr = frame(6.4, 4.5, [3.45, -0.2, 0], "Sau")
        s = src("ví dụ trong bài giảng")
        self.add(fl, s)
        prompt = chip("thêm endpoint tùy chọn người dùng", YELLOW, 0.25)
        prompt.move_to([-6.35 + prompt.width / 2, 1.35, 0])
        ag = icon_agent(0.55).move_to([-0.95, 1.4, 0])
        a = arrow(prompt, ag)
        self.at("một nhóm nhờ agent")
        self.show(ag)
        self.at("chỉ bằng một câu")
        self.show(prompt)
        draw(self, a, rt=0.4)
        bad = [tn(t, RED, w=5.6, size=0.28).move_to([-3.45, yy, 0]) for t, yy in
               zip(("khám phá repo cả phiên", "sai mẫu xử lý lỗi, SQLAlchemy cũ", "báo xong nhưng lỗi runtime"), (0.2, -0.7, -1.6))]
        for b, q in zip(bad, ("agent mất gần cả phiên", "viết code sai mẫu", "rồi báo xong")):
            self.at(q)
            self.show(b)

        self.at("sau đó nhóm thêm")
        self.play(FadeIn(fr), run_time=0.4)
        doc = icon_doc(0.6, YELLOW).move_to([1.0, 1.35, 0])
        name = mono("AGENTS.md", 0.32, YELLOW).next_to(doc, RIGHT, buff=0.2)
        desc = text("kiến trúc · phiên bản công nghệ", 0.24, MUTE, NORMAL).next_to(name, RIGHT, buff=0.25)
        self.show(doc, name)
        self.at("mô tả kiến trúc")
        self.show(desc)
        term = terminal(["$ pytest tests/api/v2/ && python -m mypy src/"], title="xác minh", size=0.25)
        term.move_to([3.45, -0.1, 0])
        self.at("thêm lệnh xác minh")
        self.show(term)
        good = tn("theo quy ước, tự kiểm bằng lệnh", GREEN, w=5.6, size=0.28).move_to([3.45, -1.6, 0])
        ok = icon_check(0.3).next_to(good[1], LEFT, buff=0.2)
        self.at("cùng mô hình đó giờ")
        self.show(good, ok)
        end = text("Không đổi mô hình, đổi harness", 0.38, CYAN).move_to([1.2, -3.2, 0])
        self.at("họ không đổi mô hình")
        self.play(FadeIn(end, shift=UP * 0.08), fr[1].animate.set_stroke(PURPLE, 3.5), fr[2].animate.set_color(PURPLE), run_time=0.5)
        self.fill()


class S10DoNow(Seg):
    key, sec = "s10-do-now", "Làm ngay hôm nay"

    def construct(self):
        tree = VGroup(mono("repo/", 0.28), mono("├─ AGENTS.md", 0.28, YELLOW), mono("├─ src/", 0.28, MUTE), mono("└─ tests/", 0.28, MUTE))
        tree.arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([-5.3, 1.75, 0])
        self.show(tree[0], tree[2], tree[3])
        self.at("tạo một file agents")
        self.show(tree[1])

        cx = -3.6
        card = RoundedRectangle(corner_radius=0.16, width=5.6, height=3.3, fill_color=TERM_BG, fill_opacity=1,
                                stroke_color=YELLOW, stroke_width=2.5).move_to([cx, -1.05, 0])
        head = VGroup(icon_doc(0.5, YELLOW), mono("AGENTS.md", 0.32, YELLOW)).arrange(RIGHT, buff=0.2)
        head.move_to([cx, 0.2, 0]).align_to(card, LEFT).shift(RIGHT * 0.35)
        self.show(VGroup(card, head))
        items = [VGroup(badge(i + 1), tn(t, YELLOW, w=4.2, size=0.3, h=0.58)).arrange(RIGHT, buff=0.18).move_to([cx, -0.55 - i * 0.75, 0])
                 for i, t in enumerate(("Tech stack + phiên bản", "Quy ước kiến trúc", "Lệnh xác minh"))]
        for it, q in zip(items, ("công nghệ và phiên bản", "các quy ước kiến trúc", "và lệnh xác minh")):
            self.at(q)
            self.show(it)

        vague = chip("thêm tìm kiếm", YELLOW, 0.3).move_to([2.2, 2.2, 0])
        vx = icon_cross(0.3).next_to(vague, RIGHT, buff=0.2)
        self.at("đừng chỉ viết")
        self.show(vague, vx)
        term = terminal(["GET /api/search?q=xxx", "phân trang, mặc định 20 mục", "đoạn trích được tô sáng", "pytest vượt qua",
                         "mypy --strict vượt qua"], title="Tiêu chí hoàn thành", width=5.8, size=0.3)
        term.move_to([3.3, 0.35, 0])
        rows = term[3]
        self.at("hãy viết tiêu chí")
        self.show(VGroup(term[0], term[1], term[2]))
        self.at("endpoint nào")
        self.show(rows[0], rt=0.35)
        self.at("phân trang mặc định")
        self.show(rows[1], rows[2], rt=0.7, lag=0.6)
        self.at("test và kiểm tra kiểu")
        self.show(rows[3], rows[4], rt=0.7, lag=0.6)
        ck = VGroup(*[icon_check(0.2).move_to([term[0].get_right()[0] - 0.4, r.get_y(), 0]) for r in rows])
        self.play(LaggedStart(*[FadeIn(c) for c in ck], lag_ratio=0.2), run_time=0.8)

        best = chip("bước có lợi tức cao nhất", GREEN, 0.28).move_to([cx, -3.1, 0])
        self.at("bài giảng coi đây")
        self.show(best)

        bg = RoundedRectangle(corner_radius=0.08, width=4.2, height=1.2, fill_color=MINT, fill_opacity=1, stroke_width=0).move_to([3.9, -2.75, 0])
        bar = Rectangle(width=4.2, height=0.4, fill_color="#111111", fill_opacity=1, stroke_width=0).move_to(bg).align_to(bg, UP)
        code = text("P0-02", 0.26, "#FFFFFF").move_to(bar)
        nt = text("Harness thật sự là gì?", 0.32, DARK).move_to(bg).shift(DOWN * 0.2)
        nl = text("Video tiếp theo", 0.26, MUTE, NORMAL).next_to(bg, LEFT, buff=0.25)
        self.at("video tiếp theo")
        self.show(nl, VGroup(bg, bar, code, nt))
        self.fill()


class Thumbnail(Scene):
    def construct(self):
        self.add(thumb_frame("Mô hình mạnh vẫn thất bại"))
        K = "#111111"
        cards = VGroup(
            thumb_card(icon_agent(1.1, K), "Agent mạnh", w=3.3, h=2.7),
            thumb_card(icon_cross(0.8, "#DC2626"), "Vẫn thất bại", w=3.3, h=2.7),
            thumb_card(icon_plugin(1.1, K), "Cần harness", w=3.3, h=2.7),
        ).arrange(RIGHT, buff=0.45).move_to([0, -0.35, 0])
        for c, col in zip(cards, ("#BFDBFE", "#FECACA", "#DDD6FE")):
            c[0].set_fill(col)
        tag = Text("Vì sao cần harness?", font=FONT, weight=BOLD, color=K).scale(0.85).next_to(cards, DOWN, buff=0.4)
        self.add(cards, tag)
