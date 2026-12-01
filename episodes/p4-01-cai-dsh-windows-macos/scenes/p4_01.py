"""P4-01 · Cài DeepSeek Harness (dsh) trên Windows và macOS. Hoạt hình theo STYLE_GUIDE.md (templates/harness.py).
Mỗi Scene ứng với một đoạn `## sNN-...` của script.md và dài đúng durations.json."""
import json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "templates"))
import harness  # noqa: E402
from harness import *  # noqa: E402,F401,F403
from bbg import _tint  # noqa: E402
from manim import (Scene, Wait, FadeIn, FadeOut, Create, VGroup, Dot, Line, Circle, RoundedRectangle, Rectangle,  # noqa: E402
                   UP, DOWN, LEFT, RIGHT, ORIGIN, Text, BOLD, Arrow, DashedVMobject, Polygon, Ellipse, ArcBetweenPoints,
                   PI, GrowFromEdge, LaggedStart, linear, config)

# Image Docker manim không có JetBrains Mono; dùng font đơn cách có sẵn để khối terminal thẳng cột.
harness.MONO = MONO = "Noto Sans Mono"

DUR = json.loads((HERE / "durations.json").read_text(encoding="utf-8"))
TITLE = "Cài DeepSeek Harness (dsh) trên Windows và macOS"


def _narration():
    out, key = {}, None
    for line in (HERE.parent / "script.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"^## (s\d+\S*)", line)
        if m:
            key = m.group(1)
            out[key] = ""
        elif key and line.strip() and not line.startswith(">"):
            out[key] += line.strip() + " "
    return out


NARR = _narration()


def cue(key, phrase, off=0.0):
    """Mốc thời gian (giây) ước lượng lúc lời đọc tới `phrase`, theo vị trí ký tự trong đoạn."""
    s = NARR[key]
    i = s.find(phrase)
    assert i >= 0, (key, phrase)
    return DUR[key] * i / len(s) + off


class Seg:
    """Đồng hồ theo số khung hình: tổng độ dài cảnh không trôi so với audio."""
    key = ""
    clock = 0.0

    def play(self, *anims, run_time=1.0, **kw):
        fps = config.frame_rate
        n = max(1, round(run_time * fps))
        super().play(*anims, run_time=(n - 0.5) / fps, **kw)
        self.clock += n / fps

    def wait(self, duration=1.0, **kw):
        fps = config.frame_rate
        n = round(duration * fps)
        if n < 1:
            return
        super().play(Wait(run_time=n / fps))
        self.clock += n / fps

    def at(self, phrase, off=0.0):
        t = phrase if isinstance(phrase, (int, float)) else cue(self.key, phrase, off)
        if t > self.clock + 1e-3:
            self.wait(t - self.clock)

    def fill(self):
        fps = config.frame_rate
        n = int((DUR[self.key] - self.clock) * fps + 1e-6)
        if n >= 1:
            self.wait(n / fps)

    def show(self, *mobs, rt=0.5, lag=0.15):
        reveal(self, *mobs, rt=rt, lag=lag)


# ---------- tiện ích riêng của tập ----------
def P(x, y):
    return np.array([x, y, 0.0])


def mono(s, size=0.27, color=INK):
    return Text(s, font=MONO, color=color).scale(size)


def pa(p, q, label="", color=INK, dashed=False, side=UP, lc=None):
    p, q = np.array(p, dtype=float), np.array(q, dtype=float)
    ar = Arrow(p, q, buff=0, stroke_width=3, color=color, tip_length=0.16, max_tip_length_to_length_ratio=0.5,
               max_stroke_width_to_length_ratio=10)
    body = ar
    if dashed:
        n = max(3, int(np.linalg.norm(q - p) * 4))
        body = VGroup(DashedVMobject(Line(p, ar.get_end(), stroke_width=3, color=color), num_dashes=n), ar.tip.copy())
    g = VGroup(body)
    if label:
        g.add(text(label, 0.27, lc or color).next_to((p + q) / 2, side, buff=0.1))
    return g


def fdoc(name, color=INK, s=0.7, size=0.26):
    return VGroup(icon_doc(s, color), mono(name, size, color)).arrange(DOWN, buff=0.14)


def icon_folder(s=0.8, color=YELLOW):
    pts = [(-.5, -.36), (-.5, .36), (-.14, .36), (-.02, .22), (.5, .22), (.5, -.36)]
    return Polygon(*[P(x * s, y * s) for x, y in pts], color=color, stroke_width=SW)


def icon_cloud(s=0.9, color=BLUE):
    a, b, c, d = P(-.5 * s, -.22 * s), P(-.22 * s, .1 * s), P(.2 * s, .08 * s), P(.5 * s, -.22 * s)
    return VGroup(ArcBetweenPoints(a, b, angle=-PI * 0.9, color=color, stroke_width=SW),
                  ArcBetweenPoints(b, c, angle=-PI * 0.9, color=color, stroke_width=SW),
                  ArcBetweenPoints(c, d, angle=-PI * 0.9, color=color, stroke_width=SW),
                  Line(a, d, color=color, stroke_width=SW))


def icon_key(s=0.7, color=YELLOW):
    ring = Circle(radius=s * 0.2, color=color, stroke_width=SW).shift(LEFT * s * 0.3)
    shaft = Line(P(-s * 0.1, 0), P(s * 0.5, 0), color=color, stroke_width=SW)
    teeth = VGroup(Line(P(s * 0.3, 0), P(s * 0.3, -s * 0.16), color=color, stroke_width=SW),
                   Line(P(s * 0.46, 0), P(s * 0.46, -s * 0.16), color=color, stroke_width=SW))
    return VGroup(ring, shaft, teeth)


def icon_globe(s=0.6, color=BLUE):
    return VGroup(Circle(radius=s / 2, color=color, stroke_width=SW),
                  Ellipse(width=s * 0.45, height=s, color=color, stroke_width=SW * 0.8),
                  Line(LEFT * s / 2, RIGHT * s / 2, color=color, stroke_width=SW * 0.8))


def icon_pin(s=0.3, color=CYAN):
    head = Circle(radius=s * 0.3, color=color, fill_color=color, fill_opacity=1, stroke_width=0).shift(UP * s * 0.25)
    return VGroup(head, Line(P(0, s * 0.0), P(0, -s * 0.55), color=color, stroke_width=SW))


def tag(label, color=MUTE, size=0.28, w=None, h=0.52):
    return node(label, color, "tint", w=w, h=h, size=size)


def keycap(label):
    t = mono(label, 0.27)
    r = RoundedRectangle(corner_radius=0.08, width=t.width + 0.4, height=0.5, fill_color="#2E2E2E", fill_opacity=1,
                         stroke_color=INK, stroke_width=2)
    return VGroup(r, t.move_to(r))


def source_line(s):
    return text(s, 0.22, MUTE, weight="NORMAL").to_corner([-1, -1, 0], buff=0.35)


def progress(w=4.4):
    frame = RoundedRectangle(corner_radius=0.1, width=w, height=0.3, stroke_color=INK, stroke_width=2.5)
    bar = Rectangle(width=w - 0.12, height=0.18, fill_color=CYAN, fill_opacity=1, stroke_width=0).move_to(frame)
    return frame, bar


def dim(*mobs, o=0.25):
    return [m.animate.set_opacity(o) for m in mobs]


def check_row(label, size=0.3):
    return VGroup(icon_check(0.3), text(label, size)).arrange(RIGHT, buff=0.22)


def fit(m, w):
    if m.width > w:
        m.scale_to_fit_width(w)
    return m


# ---------- s01 ----------
class S01Hook(Seg, Scene):
    key = "s01-hook"

    def construct(self):
        self.add(header(TITLE, "Mở đầu"))
        lap = icon_laptop(2.8, YELLOW).move_to(P(0, 0.55))
        prompt = mono("$ _", 0.5, MUTE).move_to(lap[0])
        cc = P(5.5, 1.75)
        ring = Circle(radius=0.42, color=INK, stroke_width=SW).move_to(cc)
        hand = Line(cc, cc + UP * 0.3, color=CYAN, stroke_width=SW)
        hour = Line(cc, cc + RIGHT * 0.2, color=INK, stroke_width=SW)
        clk_lb = text("cả buổi trôi qua", 0.27, MUTE).next_to(ring, DOWN, buff=0.14)
        self.show(lap, prompt, rt=0.6)
        self.at("Cả buổi trôi qua")
        self.show(VGroup(ring, hand, hour), clk_lb)
        hand.add_updater(lambda m, dt: m.rotate(-2.2 * dt, about_point=cc))

        def err(label, pos):
            t = VGroup(icon_cross(0.2), text(label, 0.3)).arrange(RIGHT, buff=0.2)
            r = RoundedRectangle(corner_radius=0.16, width=t.width + 0.6, height=0.66, fill_color=_tint(RED), fill_opacity=1,
                                 stroke_color=RED, stroke_width=3)
            return VGroup(r, t.move_to(r)).move_to(pos)

        e1 = err("thiếu Git", P(-4.4, 0.9))
        e2 = err("Node.js sai phiên bản", P(4.6, -0.35))
        e3 = err("dự án nằm trong thư mục OneDrive", P(0, -2.55))
        self.at("máy thiếu Git")
        self.show(e1)
        self.at("Node.js sai phiên bản")
        self.show(e2)
        self.at("còn thư mục dự án")
        self.show(e3)
        self.at("Video này đi từ")
        hand.clear_updaters()
        self.play(*dim(e1, e2, e3, ring, hand, hour, clk_lb, o=0.22), run_time=0.6)
        self.at("DeepSeek Harness, gọi tắt")
        dsh = node("dsh", CYAN, "solid", w=1.7, h=0.8, size=0.5).move_to(lap[0])
        self.play(FadeOut(prompt), FadeIn(dsh, shift=UP * 0.08), run_time=0.5)
        self.at("chủ yếu chỉ với một dòng lệnh")
        one = text("một lệnh", 0.4, CYAN).next_to(lap, DOWN, buff=0.28)
        self.show(one)
        self.fill()


# ---------- s02 ----------
class S02DshLaGi(Seg, Scene):
    key = "s02-dsh-la-gi"

    def construct(self):
        self.add(header(TITLE, "dsh là gì"))
        src = source_line("deepseek-ai/deepseek-harness, README")
        dsh = node("dsh", CYAN, "solid", w=2.4, h=1.0, size=0.6).move_to(P(0, 0.9))
        oss = tag("agent harness mã nguồn mở · DeepSeek", CYAN).move_to(P(0, 2.3))
        self.show(dsh, rt=0.6)
        self.at("là một agent harness", 0.3)
        self.show(oss, src)
        plugs, wires = VGroup(), VGroup()
        for sx in (-1, 1):
            for y in (1.9, 0.9, -0.1):
                p = VGroup(icon_plugin(0.34), text("plugin", 0.28)).arrange(RIGHT, buff=0.18)
                r = RoundedRectangle(corner_radius=0.16, width=p.width + 0.5, height=0.6, fill_color=_tint(PURPLE), fill_opacity=1,
                                     stroke_color=PURPLE, stroke_width=3)
                c = VGroup(r, p.move_to(r)).move_to(P(sx * 4.2, y))
                plugs.add(c)
                a = c.get_critical_point(P(-sx, 0)[0] * RIGHT)
                b = P(sx * 1.2, 0.9 + (y - 0.9) * 0.3)
                wires.add(Line(a, b, color=PURPLE, stroke_width=3))
        self.at("mọi thứ đều là plugin")
        self.play(LaggedStart(*[FadeIn(VGroup(p, w), shift=UP * 0.08) for p, w in zip(plugs, wires)], lag_ratio=0.2), run_time=1.6)
        self.at("thư viện tên là Cordis")
        lb = text("everything is a plugin · Cordis", 0.36).move_to(P(0, -0.95))
        self.show(lb)
        self.at("dsh đang ở giai đoạn developer preview")
        ban = node("developer preview: sẽ có thay đổi phá vỡ tương thích", RED, "tint", h=0.8, size=0.34).move_to(P(0, -2.3))
        self.show(ban)
        self.at("thay đổi rất nhanh")
        self.play(ban[0].animate.set_stroke(width=6), run_time=0.4)
        self.fill()


# ---------- s03 ----------
class S03HaiCachCai(Seg, Scene):
    key = "s03-hai-cach-cai"

    def construct(self):
        self.add(header(TITLE, "Hai cách cài"))
        div = DashedVMobject(Line(P(0, 2.6), P(0, -2.2), color=MUTE, stroke_width=2), num_dashes=24)
        self.play(Create(div), run_time=0.6)
        # trái: cách chính thức
        lx = -3.6
        t1 = text("Cách chính thức", 0.4).move_to(P(lx, 2.35))
        need = chip("cần Node.js trước", YELLOW).move_to(P(lx, 1.45))
        b1 = badge(1).next_to(need, LEFT, buff=0.2)
        term = terminal(["$ npx @deepseek-ai/dsh web"], title="bash", size=0.34).move_to(P(lx, 0.15))
        b2 = badge(2).next_to(term, LEFT, buff=0.2)
        web = VGroup(icon_browser(0.7), text("giao diện web", 0.28)).arrange(RIGHT, buff=0.2).move_to(P(lx, -1.75))
        a_web = pa(term.get_bottom() + DOWN * 0.08, P(lx, -1.25), "tải gói dsh, mở", side=RIGHT)
        self.at("Đường chính thức")
        self.show(t1)
        self.at("là cài Node.js trước")
        self.show(need, b1)
        self.at("rồi chạy lệnh n p x")
        self.show(term, b2)
        self.at("tải gói dsh và mở")
        draw(self, a_web)
        self.show(web, rt=0.4)
        # phải: bộ cài khóa học
        rx = 3.6
        t2 = text("Bộ cài khóa học", 0.4).move_to(P(rx, 2.35))
        inst = fdoc("dsh-installer", PURPLE, s=0.75).move_to(P(1.7, 1.25))
        g1 = tag("một bước · Windows và macOS", PURPLE, 0.26).move_to(P(4.75, 1.6))
        g2 = tag("không cần cài Node.js trước", PURPLE, 0.26).move_to(P(4.75, 0.95))
        box = RoundedRectangle(corner_radius=0.2, width=6.0, height=1.9, fill_color=_tint(PURPLE, 0.14), fill_opacity=1,
                               stroke_color=PURPLE, stroke_width=3).move_to(P(rx, -1.05))
        a_in = pa(P(1.7, 0.6), P(1.7, -0.05), "cài", side=RIGHT)
        row1 = VGroup(chip("Node.js", TEAL), chip("pnpm", TEAL), chip("Git", TEAL)).arrange(RIGHT, buff=0.35).move_to(P(rx, -0.65))
        row2 = VGroup(chip("dsh", CYAN), chip("Harness Flow", PURPLE), chip("Harness Map", PURPLE)).arrange(RIGHT, buff=0.35).move_to(P(rx, -1.45))
        self.at("Đường thứ hai")
        self.play(*dim(t1, need, b1, term, b2, web, a_web, o=0.4), FadeIn(t2, shift=UP * 0.08), run_time=0.5)
        self.at("là bộ cài dsh-installer")
        self.show(inst)
        self.at("Nó cài một bước")
        self.show(g1)
        self.at("không cần cài Node.js trước")
        self.show(g2)
        self.at("Bộ cài tự đặt")
        self.play(FadeIn(box), run_time=0.4)
        draw(self, a_in, rt=0.4)

        def drop(*cs):
            self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.4) for c in cs], lag_ratio=0.3), run_time=0.6)

        self.at("một bản Node.js và pnpm riêng")
        drop(row1[0], row1[1])
        self.at("thêm Git nếu máy")
        drop(row1[2])
        self.at("build dsh từ mã nguồn")
        drop(row2[0])
        pin_lb = text("commit đã ghim", 0.24, CYAN).next_to(row2[0], DOWN, buff=0.08)
        self.show(pin_lb, rt=0.3)
        self.at("hai plugin của khóa học")
        drop(row2[1], row2[2])
        self.at("Đánh đổi")
        tr1 = tag("luôn lấy bản mới", CYAN, 0.32, h=0.62).move_to(P(lx, -2.95))
        tr2 = tag("cùng một môi trường đã thử", GREEN, 0.32, h=0.62).move_to(P(rx, -2.95))
        self.play(*[m.animate.set_opacity(1) for m in (t1, term[3])], run_time=0.3)
        self.at("cách chính thức luôn lấy")
        self.show(tr1)
        self.at("còn bộ cài cho mọi người")
        self.show(tr2)
        self.fill()


# ---------- s04 / s05 dùng chung cột phải ----------
RX = 3.9


def right_col(folder_name):
    plb = text("khoảng 5–10 phút", 0.3, MUTE).move_to(P(RX, 2.35))
    frame, bar = progress(4.6)
    VGroup(frame, bar).move_to(P(RX, 1.85))
    done = mono("DONE", 0.5, GREEN).move_to(P(RX, 1.2))
    fol = VGroup(icon_folder(0.95, YELLOW), mono(folder_name, 0.34, YELLOW)).arrange(DOWN, buff=0.14).move_to(P(RX, -0.35))
    a = pa(P(RX, 0.9), P(RX, 0.32), "cài vào", side=RIGHT)
    return plb, frame, bar, done, a, fol


class S04Windows(Seg, Scene):
    key = "s04-windows"

    def construct(self):
        self.add(header(TITLE, "Windows"))
        tx = -3.0
        keys = VGroup(keycap("Win"), text("→", 0.3), text("gõ", 0.28, MUTE), keycap("PowerShell"), text("→", 0.3), keycap("Enter")).arrange(RIGHT, buff=0.18)
        keys.move_to(P(tx, 2.4))
        self.at(0.4)
        self.play(LaggedStart(*[FadeIn(k, shift=UP * 0.08) for k in keys], lag_ratio=0.3), run_time=2.4)
        term = terminal(["$ irm https://raw.githubusercontent.com/",
                         "nguyenquocan0101/dsh-installer/main/",
                         "install-dsh.cmd -OutFile",
                         "\"$env:TEMP\\install-dsh.cmd\";",
                         "& \"$env:TEMP\\install-dsh.cmd\""], title="PowerShell", size=0.3)
        fit(term, 6.3).move_to(P(tx, 0.55))
        note = text("một dòng lệnh liền, không xuống dòng", 0.24, MUTE).next_to(term, DOWN, buff=0.12)
        self.at("Dán dòng lệnh")
        self.show(term, note)
        plb, frame, bar, done, a, fol = right_col("C:\\dsh")
        self.at("Bạn chờ khoảng")
        self.show(frame, plb, rt=0.4)
        t_done = cue(self.key, "DONE")
        self.play(GrowFromEdge(bar, LEFT), run_time=max(1.0, t_done - self.clock), rate_func=linear)
        self.show(done, rt=0.4)
        # cách khác: nhấp đúp file
        y = -2.65
        alt = text("Cách khác", 0.28, MUTE).move_to(P(-6.0, y + 0.05))
        f = fdoc("install-dsh.cmd", INK, s=0.6, size=0.24).move_to(P(-4.3, y))
        warn = tag("cảnh báo Windows", ORANGE, 0.27).move_to(P(-1.0, y))
        mi = keycap("More info").next_to(warn, RIGHT, buff=0.55)
        ra = keycap("Run anyway").next_to(mi, RIGHT, buff=0.55)
        a1 = pa(f.get_right() + RIGHT * 0.1, warn.get_left() + LEFT * 0.08, "nhấp đúp")
        a1[0].shift(UP * (y - a1[0].get_center()[1]))
        a1[1].shift(UP * (y + 0.25 - a1[1].get_center()[1]))
        a2 = pa(warn.get_right() + RIGHT * 0.06, mi.get_left() + LEFT * 0.06)
        a3 = pa(mi.get_right() + RIGHT * 0.06, ra.get_left() + LEFT * 0.06)
        self.at("Nếu không muốn dùng PowerShell")
        self.play(*dim(term, note, keys, o=0.45), FadeIn(alt), FadeIn(f, shift=UP * 0.08), run_time=0.5)
        self.at("và nhấp đúp")
        draw(self, a1, rt=0.4)
        self.at("Khi Windows hiện cảnh báo")
        self.show(warn)
        self.at("bấm More info")
        draw(self, a2, rt=0.3)
        self.show(mi, rt=0.3)
        self.at("rồi Run anyway")
        draw(self, a3, rt=0.3)
        self.show(ra, rt=0.3)
        self.at("Mọi thứ được cài vào")
        draw(self, a, rt=0.4)
        self.show(fol)
        self.at("Nếu máy chưa có Git")
        git = chip("+ Git riêng (nếu máy chưa có)", TEAL, 0.27).move_to(P(RX, -1.45))
        self.show(git)
        self.fill()


class S05MacOS(Seg, Scene):
    key = "s05-macos"

    def construct(self):
        self.add(header(TITLE, "macOS"))
        tx = -3.0
        keys = VGroup(keycap("Command"), text("+", 0.3), keycap("Space"), text("→", 0.3), text("gõ", 0.28, MUTE), keycap("Terminal"),
                      text("→", 0.3), keycap("Return")).arrange(RIGHT, buff=0.16)
        keys.move_to(P(tx, 2.4))
        self.at(0.4)
        self.play(LaggedStart(*[FadeIn(k, shift=UP * 0.08) for k in keys], lag_ratio=0.3), run_time=2.6)
        term = terminal(["$ curl -fsSL https://raw.githubusercontent.com/",
                         "nguyenquocan0101/dsh-installer/main/",
                         "install-dsh.sh | bash"], title="Terminal", size=0.3)
        fit(term, 6.3).move_to(P(tx, 0.95))
        note = text("một dòng lệnh liền, không xuống dòng", 0.24, MUTE).next_to(term, DOWN, buff=0.12).align_to(term, RIGHT)
        self.at("Dán dòng lệnh curl")
        self.show(term, note)
        # hộp thoại Command Line Tools
        dlg_box = RoundedRectangle(corner_radius=0.16, width=3.9, height=1.3, fill_color=_tint(YELLOW), fill_opacity=1,
                                   stroke_color=YELLOW, stroke_width=3).move_to(P(-2.2, -2.05))
        d_t = text("Command Line Tools", 0.3).move_to(dlg_box).shift(UP * 0.3)
        d_s = text("gói cần cho Git", 0.24, MUTE).next_to(d_t, DOWN, buff=0.08)
        btn = chip("Install", YELLOW, 0.28).move_to(dlg_box).shift(DOWN * 0.36 + RIGHT * 1.1)
        d_s.move_to(dlg_box).shift(DOWN * 0.36 + LEFT * 0.75)
        dlg = VGroup(dlg_box, d_t, d_s, btn)
        tb = term.get_bottom()[1]
        a_q = pa(P(-1.2, tb - 0.5), P(-1.2, dlg_box.get_top()[1] + 0.06), "lần đầu có thể hỏi", side=RIGHT)
        self.at("Lần đầu, macOS có thể hỏi")
        draw(self, a_q, rt=0.4)
        self.show(dlg)
        self.at("Bấm Install")
        self.play(btn[0].animate.set_fill(CYAN), run_time=0.4)
        lx = term.get_left()[0] + 0.5
        loop = elbow([dlg_box.get_left(), P(lx, dlg_box.get_left()[1]), P(lx, tb - 0.06)], "chạy lại lệnh", CYAN, label_at=1)
        self.at("rồi chạy lại đúng dòng lệnh")
        draw(self, loop, rt=0.7)
        plb, frame, bar, done, a, fol = right_col("~/dsh")
        self.at("Cũng chờ khoảng")
        self.show(frame, plb, rt=0.4)
        t_done = cue(self.key, "đến khi thấy chữ DONE", 0.8)
        self.play(GrowFromEdge(bar, LEFT), run_time=max(1.0, t_done - self.clock), rate_func=linear)
        self.show(done, rt=0.4)
        self.at("Lần này mọi thứ nằm")
        draw(self, a, rt=0.4)
        self.show(fol)
        self.at("Trên cả hai hệ điều hành")
        hd = text("Cả hai hệ điều hành", 0.3).move_to(P(RX, -1.3))
        reqs = VGroup(tag("không cần quyền quản trị", GREEN, 0.27, w=3.9), tag("kết nối Internet", BLUE, 0.27, w=3.9),
                      tag("khoảng 4 GB trống", YELLOW, 0.27, w=3.9)).arrange(DOWN, buff=0.12).next_to(hd, DOWN, buff=0.16)
        self.play(*dim(dlg, loop, a_q, o=0.45), FadeIn(hd), run_time=0.4)
        self.at("bạn không cần quyền quản trị")
        self.show(reqs[0], rt=0.4)
        self.at("chỉ cần kết nối Internet")
        self.show(reqs[1], rt=0.4)
        self.at("khoảng bốn gigabyte")
        self.show(reqs[2], rt=0.4)
        self.fill()


# ---------- s06 ----------
class S06ChayLanDau(Seg, Scene):
    key = "s06-chay-lan-dau"

    def construct(self):
        self.add(header(TITLE, "Chạy lần đầu"))
        dx = -4.9

        def launcher(os_name, path, y):
            return VGroup(text(os_name, 0.3), icon_doc(0.7, INK), mono(path, 0.25)).arrange(DOWN, buff=0.13).move_to(P(dx, y))

        w = launcher("Windows", "C:\\dsh\\run-dsh.cmd", 1.45)
        m = launcher("macOS", "~/dsh/run-dsh.command", -0.75)
        bx, by, bw, bh = 3.3, -0.2, 6.4, 4.3
        win = RoundedRectangle(corner_radius=0.14, width=bw, height=bh, color=BLUE, stroke_width=SW, fill_color="#1C1C1C", fill_opacity=1).move_to(P(bx, by))
        bar = Line(win.get_corner([-1, 1, 0]) + DOWN * 0.42, win.get_corner([1, 1, 0]) + DOWN * 0.42, color=BLUE, stroke_width=SW)
        dots = VGroup(*[Dot(radius=0.05, color=BLUE) for _ in range(3)]).arrange(RIGHT, buff=0.08).move_to(win.get_corner([-1, 1, 0]) + RIGHT * 0.4 + DOWN * 0.21)
        ttl = text("giao diện dsh", 0.25, BLUE).move_to(P(bx, win.get_top()[1] - 0.21))
        browser = VGroup(win, bar, dots, ttl)
        left = win.get_left()[0]
        a1 = pa(P(-3.3, 1.3), P(left - 0.08, 1.3), "nhấp đúp")
        a2 = pa(P(-3.3, -0.9), P(left - 0.08, -0.9), "nhấp đúp")
        self.at("trên Windows bạn nhấp đúp")
        self.show(w)
        self.at("Trên macOS, nhấp đúp")
        self.show(m)
        self.at("Trình duyệt sẽ mở")
        draw(self, a1, a2, rt=0.6)
        self.show(browser)
        key_in = node("DeepSeek API key", YELLOW, "tint", w=4.2, h=0.7, size=0.32).move_to(P(bx, 0.1))
        kic = icon_key(0.5, YELLOW).next_to(key_in[1], LEFT, buff=0.2)
        key_in[1].shift(RIGHT * 0.3)
        kic.next_to(key_in[1], LEFT, buff=0.2)
        own = text("của chính bạn, nhập ngay trên trang", 0.26, MUTE).next_to(key_in, DOWN, buff=0.16)
        self.at("Lần đầu, bạn nhập")
        self.show(VGroup(key_in, kic), own)
        self.at("Bộ cài không chứa")
        no_key = tag("bộ cài không chứa sẵn API key", MUTE, 0.26).move_to(P(dx + 0.3, -2.45))
        self.show(no_key)
        self.at("Từ đây")
        kg = VGroup(key_in, kic)
        self.play(FadeOut(own), kg.animate.scale(0.7).move_to(P(bx, 1.05)), run_time=0.5)
        flow = RoundedRectangle(corner_radius=0.14, width=3.9, height=2.5, fill_color=_tint(CYAN), fill_opacity=1, stroke_color=CYAN, stroke_width=3).move_to(P(bx - 1.05, -0.85))
        f_lb = VGroup(text("Harness Flow", 0.34, CYAN), text("(mặc định)", 0.28)).arrange(DOWN, buff=0.1).move_to(flow)
        mp = RoundedRectangle(corner_radius=0.14, width=1.95, height=2.5, fill_color=_tint(PURPLE), fill_opacity=1, stroke_color=PURPLE, stroke_width=3).move_to(P(bx + 2.05, -0.85))
        m_lb = VGroup(text("Harness", 0.3, PURPLE), text("Map", 0.3, PURPLE)).arrange(DOWN, buff=0.08).move_to(mp)
        self.at("phiên làm việc mới mặc định")
        self.show(VGroup(flow, f_lb))
        self.at("còn Harness Map")
        self.show(VGroup(mp, m_lb))
        self.at("Muốn dừng dsh")
        stop = VGroup(text("Dừng dsh:", 0.3, RED), text("đóng cửa sổ dòng lệnh", 0.3), text("·", 0.3), text("macOS:", 0.3, MUTE), keycap("Control"), text("+", 0.3), keycap("C")).arrange(RIGHT, buff=0.16)
        stop.move_to(P(0, -3.2))
        self.show(stop)
        self.fill()


# ---------- s07 ----------
class S07Starter(Seg, Scene):
    key = "s07-starter"

    def construct(self):
        self.add(header(TITLE, "Dự án khởi đầu"))
        area = Rectangle(width=6.0, height=2.6).move_to(P(-3.1, 0.75))
        grp = group(area, "", pad=0.2)
        g_lb = VGroup(icon_folder(0.4, INK), mono("default-workspace", 0.3)).arrange(RIGHT, buff=0.16).next_to(grp, UP, buff=0.14)
        ht = fdoc("harness-tool", PURPLE, s=0.8).move_to(P(-5.1, 0.75))
        self.at(0.3)
        self.show(grp, g_lb)
        self.at("một dự án khởi đầu tên là harness-tool")
        ht.shift(LEFT * 3)
        self.play(ht.animate.shift(RIGHT * 3), run_time=0.9)
        self.at("dự án này là workspace mặc định")
        dflt = chip("workspace mặc định", CYAN, 0.27).next_to(g_lb, RIGHT, buff=0.3)
        self.show(dflt)
        self.at("cố ý không chọn sẵn")
        q = tag("ngôn ngữ ?   framework ?", MUTE, 0.3, h=0.62).move_to(P(3.9, 1.75))
        self.show(q)
        self.at("Bạn tự chọn công nghệ")
        you = VGroup(icon_user(0.5), text("bạn tự chọn trong bài thực hành", 0.27, YELLOW)).arrange(RIGHT, buff=0.18).next_to(q, DOWN, buff=0.22)
        fit(you, 5.3)
        self.show(you)
        ag = fdoc("AGENTS.md", YELLOW, s=0.9, size=0.28).move_to(P(-3.3, 0.75))
        a = pa(ht[0].get_right() + RIGHT * 0.12, ag[0].get_left() + LEFT * 0.12)
        rows = VGroup(*[mono(s, 0.28, YELLOW) for s in ("cài đặt:   ____", "chạy:      ____", "kiểm chứng: ____")]).arrange(DOWN, aligned_edge=LEFT, buff=0.26)
        rows.next_to(ag[0], RIGHT, buff=0.45)
        self.at("rồi ghi lại lệnh cài đặt")
        draw(self, a, rt=0.3)
        self.show(ag, rt=0.4)
        self.show(rows[0], rt=0.3)
        self.at("lệnh chạy và lệnh kiểm chứng")
        self.show(rows[1], rt=0.3)
        self.at("lệnh kiểm chứng vào file")
        self.show(rows[2], rt=0.3)
        self.at("Lưu ý")
        only = chip("chỉ tạo khi cài mới", MUTE, 0.28).move_to(P(3.9, -0.35))
        self.show(only)
        self.at("Nếu bạn đã dùng dsh trước đó")
        old = text("đã dùng dsh trước đó? tự thêm thư mục này:", 0.27).move_to(P(0, -1.45))
        self.show(old)
        self.at("hãy tự thêm thư mục default-workspace")
        paths = terminal(["C:\\dsh\\deepseek-harness\\default-workspace", "~/dsh/deepseek-harness/default-workspace"], title="workspace", size=0.3)
        paths.move_to(P(0, -2.6))
        self.show(paths)
        self.fill()


# ---------- s08 ----------
class S08ViSaoGhim(Seg, Scene):
    key = "s08-vi-sao-ghim"

    def construct(self):
        self.add(header(TITLE, "Vì sao ghim phiên bản"))
        self.add(source_line("dsh-installer README"))
        items = [("Node.js 24.22.3", TEAL), ("pnpm 11.28.5", TEAL), ("dsh 0.2.3-alpha.3 (commit ghim)", CYAN),
                 ("Harness Flow 8c395eb", PURPLE), ("Harness Map 2e2fc4b", PURPLE)]
        rows = VGroup()
        for i, (s, c) in enumerate(items):
            r = RoundedRectangle(corner_radius=0.16, width=5.3, height=0.6, fill_color=_tint(c), fill_opacity=1, stroke_color=c, stroke_width=3)
            r.move_to(P(-3.85, 2.3 - i * 0.75))
            pin = icon_pin(0.36, c).move_to(r.get_left() + RIGHT * 0.35)
            t = text(s, 0.29).next_to(pin, RIGHT, buff=0.22)
            rows.add(VGroup(r, pin, t))
        self.at(0.4)
        self.play(LaggedStart(*[FadeIn(r, shift=UP * 0.08) for r in rows], lag_ratio=0.35), run_time=3.2)
        self.at("Plugin được ghim theo commit")
        self.play(rows[3][0].animate.set_stroke(width=6), rows[4][0].animate.set_stroke(width=6), run_time=0.4)
        # workspace không nằm trong thư mục đồng bộ
        ws = VGroup(icon_folder(0.9, YELLOW), text("workspace", 0.3), text("trong thư mục cài đặt", 0.24, MUTE)).arrange(DOWN, buff=0.1).move_to(P(1.5, 1.75))
        cl = VGroup(icon_cloud(1.0, BLUE), text("OneDrive / iCloud", 0.3)).arrange(DOWN, buff=0.14).move_to(P(5.4, 1.85))
        y = ws[0].get_center()[1]
        cl.shift(UP * (y - cl[0].get_center()[1]))
        a = pa(P(2.2, y), P(4.6, y), "đồng bộ", RED, side=UP)
        x = icon_cross(0.3).move_to(P(3.4, y))
        self.at("Bộ cài cũng đặt thư mục workspace")
        self.show(ws)
        self.at("để dự án không bị")
        self.show(cl, rt=0.4)
        draw(self, a, rt=0.4)
        self.show(x, rt=0.3)
        # cài hỏng
        fail = mono("INSTALL FAILED", 0.32, RED)
        fb = RoundedRectangle(corner_radius=0.12, width=fail.width + 0.5, height=0.62, fill_color=harness.TERM_BG, fill_opacity=1, stroke_color=RED, stroke_width=2.5)
        failg = VGroup(fb, fail.move_to(fb)).move_to(P(1.6, -0.1))
        retry = tag("sửa lỗi, chạy lại", ORANGE, 0.28).move_to(P(5.3, -0.1))
        a2 = pa(failg.get_right() + RIGHT * 0.08, retry.get_left() + LEFT * 0.08)
        skip = VGroup(icon_check(0.24), text("bước đã xong được bỏ qua", 0.27, GREEN)).arrange(RIGHT, buff=0.18).move_to(P(3.5, -0.8))
        self.at("Nếu cài hỏng")
        self.show(failg)
        self.at("sửa lỗi, rồi chạy lại")
        draw(self, a2, rt=0.3)
        self.show(retry, rt=0.4)
        self.at("Những bước đã xong")
        self.show(skip)
        self.at("Khi cần bản mới hơn")
        env = tag("bản mới hơn: đặt commit khác qua biến môi trường", PURPLE, 0.26).move_to(P(3.5, -1.6))
        fit(env, 6.3)
        self.show(env)
        self.at("Đánh đổi ở đây")
        t1 = tag("môi trường ổn định cho khóa học", GREEN, 0.3, h=0.62).move_to(P(-3.3, -2.7))
        t2 = tag("không tự động có bản dsh mới nhất", RED, 0.3, h=0.62).move_to(P(3.3, -2.7))
        self.at("bạn có một môi trường ổn định")
        self.show(t1)
        self.at("nhưng không tự động")
        self.show(t2)
        self.fill()


# ---------- s09 ----------
class S09AnToan(Seg, Scene):
    key = "s09-an-toan"

    def construct(self):
        self.add(header(TITLE, "An toàn"))
        src = source_line("deepseek-harness, SAFETY.md")
        dsh = node("dsh", CYAN, "solid", w=1.6, h=0.8, size=0.5).move_to(P(-5.7, 1.1))
        self.show(dsh, src)
        ban = node("phần mềm thử nghiệm · chưa được kiểm toán bảo mật", RED, "tint", w=6.5, h=0.72, size=0.29).move_to(P(-3.4, -1.45))
        self.at("Đây là phần mềm thử nghiệm")
        self.show(ban)
        specs = [(mono(">_", 0.36, CYAN), "mã và lệnh do mô hình sinh ra", 2.3), (icon_plugin(0.42), "plugin bên thứ ba", 1.5),
                 (icon_globe(0.42), "mạng", 0.7), (icon_folder(0.46), "file", -0.1), (icon_key(0.5), "thông tin đăng nhập", -0.75)]
        ix, items, wires = -3.6, [], []
        xm = -4.45
        for ic, lb, y in specs:
            ic.move_to(P(ix, y))
            t = text(lb, 0.27).next_to(P(ix + 0.4, y), RIGHT, buff=0)
            items.append(VGroup(ic, t))
            wires.append(elbow([P(-4.9, 1.1), P(xm, 1.1), P(xm, y), P(ix - 0.38, y)]) if abs(y - 1.1) > 0.05 else pa(P(-4.9, 1.1), P(ix - 0.38, y)))
        ban.move_to(P(-3.4, -1.75))
        cues = ["Nó có thể chạy mã", "nạp plugin bên thứ ba", "truy cập mạng", "file và thông tin", "thông tin đăng nhập mà bạn cho phép"]
        for it, wr, c in zip(items, wires, cues):
            self.at(c)
            draw(self, wr, rt=0.3)
            self.show(it, rt=0.3)
        self.at("Sandbox và hộp thoại xin phép")
        sb = tag("sandbox, hộp thoại xin phép: giảm rủi ro, không bảo đảm cô lập", ORANGE, 0.25, h=0.6).move_to(P(-3.4, -2.6))
        fit(sb, 6.5)
        self.show(sb)
        # khuyến nghị
        cx = 1.1
        hd = text("Nhóm phát triển khuyên", 0.36, CYAN).move_to(P(cx, 2.35), aligned_edge=LEFT)
        labels = ["quyền tối thiểu", "máy ảo / container / môi trường riêng", "sao lưu file", "không lộ thông tin đăng nhập", "đọc lệnh trước khi cho chạy"]
        checks = VGroup(*[check_row(s, 0.29) for s in labels]).arrange(DOWN, aligned_edge=LEFT, buff=0.42)
        checks.next_to(hd, DOWN, buff=0.45, aligned_edge=LEFT)
        self.at("Vì vậy nhóm phát triển khuyên")
        self.show(hd)
        for row, c in zip(checks, ["chạy với quyền tối thiểu", "ưu tiên máy ảo", "giữ bản sao lưu", "không đưa thông tin đăng nhập", "và xem kỹ plugin"]):
            self.at(c)
            self.show(row, rt=0.4)
        self.fill()


# ---------- s10 ----------
class S10ViecLamNgay(Seg, Scene):
    key = "s10-viec-lam-ngay"

    def construct(self):
        self.add(header(TITLE, "Việc làm ngay"))
        term = terminal(["$ git status", "$ git add -A", "$ git commit -m \"truoc khi chay agent\""], title="bash", size=0.32)
        fit(term, 6.4).move_to(P(-3.3, 1.2))
        frame, rows = VGroup(*term[:3]), term[3]
        self.at("mở repo của bạn")
        self.show(frame, rt=0.4)
        self.show(rows[0], rt=0.3)
        self.at("thêm mọi thay đổi đang dở")
        self.show(rows[1], rt=0.3)
        self.at("rồi commit để có điểm quay lại")
        self.show(rows[2], rt=0.3)
        back = VGroup(icon_check(0.26), text("điểm quay lại", 0.3, GREEN)).arrange(RIGHT, buff=0.18).next_to(term, DOWN, buff=0.25)
        self.show(back, rt=0.4)
        ag = fdoc("AGENTS.md", YELLOW, s=1.0, size=0.3).move_to(P(2.2, 1.35))
        root = text("ở thư mục gốc repo", 0.24, MUTE).next_to(ag, DOWN, buff=0.12)
        a = pa(term.get_right() + RIGHT * 0.1, P(ag.get_left()[0] - 0.15, term.get_right()[1]), "rồi tạo")
        lines = VGroup(*[mono(s, 0.3, YELLOW) for s in ("cài đặt: ...", "chạy: ...", "kiểm chứng: ...")]).arrange(DOWN, aligned_edge=LEFT, buff=0.28)
        lines.next_to(ag[0], RIGHT, buff=0.5)
        self.at("rồi tạo file AGENTS")
        draw(self, a, rt=0.4)
        self.show(ag, root)
        self.at("Viết vào đó ba dòng")
        self.show(lines[0], rt=0.3)
        self.at("lệnh chạy và lệnh kiểm chứng của dự án")
        self.show(lines[1], rt=0.3)
        self.at("lệnh kiểm chứng của dự án")
        self.show(lines[2], rt=0.3)
        self.at("cả bạn lẫn agent đều đọc được")
        readers = VGroup(VGroup(icon_user(0.55), text("bạn", 0.28)).arrange(RIGHT, buff=0.14),
                         VGroup(icon_agent(0.5), text("agent", 0.28)).arrange(RIGHT, buff=0.14),
                         text("đều đọc được", 0.28, GREEN)).arrange(RIGHT, buff=0.4).move_to(P(3.6, -0.75))
        self.show(readers)
        self.at("Nhưng vì sao mọi thứ agent cần")
        ask = text("Vì sao mọi thứ agent cần phải nằm trong repo?", 0.34, CYAN).move_to(P(0, -1.75))
        self.show(ask)
        self.at("Video tiếp theo sẽ trả lời")
        nt = VGroup(text("Video tiếp theo", 0.28, CYAN), text("P0-03 · Repo phải là nguồn sự thật duy nhất của agent", 0.36)).arrange(DOWN, buff=0.14)
        card = RoundedRectangle(corner_radius=0.18, width=nt.width + 0.9, height=nt.height + 0.5, fill_color=_tint(CYAN, 0.16), fill_opacity=1, stroke_color=CYAN, stroke_width=3)
        nxt = VGroup(card, nt.move_to(card)).move_to(P(0, -2.85))
        self.show(nxt)
        self.fill()


# ---------- thumbnail ----------
class Thumbnail(Scene):
    def construct(self):
        self.add(thumb_frame("Cài dsh: Windows và macOS"))
        K = "#111111"
        cards = VGroup()
        l1, l2 = icon_laptop(1.7, K), icon_laptop(1.7, K)
        pr = Text(">_", font=MONO, color=K, weight=BOLD).scale(1.5)
        for ic, lb, col in ((l1, "Windows", "#BFDBFE"), (pr, "một lệnh", "#FDE68A"), (l2, "macOS", "#DDD6FE")):
            if ic is not pr:
                ic.set_stroke(width=8)
            c = thumb_card(ic, lb, w=3.5, h=3.1)
            c[0].set_fill(col)
            ic.move_to(c[0]).shift(UP * 0.4)
            c[2].scale(1.4).move_to(c[0]).shift(DOWN * 1.0)
            cards.add(c)
        cards.arrange(RIGHT, buff=0.75).move_to([0, -0.2, 0])
        ars = VGroup()
        for a, b in ((cards[1], cards[0]), (cards[1], cards[2])):
            s = a[0].get_left() if b is cards[0] else a[0].get_right()
            e = b[0].get_right() if b is cards[0] else b[0].get_left()
            ars.add(Arrow(s, e, buff=0.08, stroke_width=9, color=K, tip_length=0.28, max_tip_length_to_length_ratio=0.6, max_stroke_width_to_length_ratio=20))
        tagl = Text("DeepSeek Harness", font=FONT, weight=BOLD, color=K).scale(0.85).next_to(cards, DOWN, buff=0.4)
        self.add(cards, ars, tagl)
