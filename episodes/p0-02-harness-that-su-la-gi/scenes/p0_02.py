"""P0-02 · Harness thật sự là gì? Mọi thứ ngoài trọng số mô hình.
Mỗi class S<NN>... ứng với một đoạn `## sNN-...` trong script.md và dài đúng durations.json[key].
Mốc thời gian lấy theo vị trí cụm từ trong lời đọc (tỷ lệ ký tự x thời lượng audio).
"""
import json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "templates"))
from harness import *  # noqa
from manim import (  # noqa
    Scene, FadeIn, FadeOut, Create, GrowFromEdge, MoveAlongPath, VGroup, VMobject, Rectangle, RoundedRectangle,
    Line, Dot, Circle, Text, Arrow, UP, DOWN, LEFT, RIGHT, ORIGIN, linear,
)
from bbg import _tint
import numpy as np

DUR = json.loads((HERE / "durations.json").read_text(encoding="utf-8"))
TITLE = "Harness thật sự là gì?"
DIM = "#8A8A8A"

# màu cố định của năm hệ thống con trong cả video
SUBS = [("Hướng dẫn", BLUE), ("Công cụ", PURPLE), ("Môi trường", PURPLE), ("Trạng thái", YELLOW), ("Phản hồi", GREEN)]


def _narration():
    out, key = {}, None
    for line in (HERE.parent / "script.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"## (s\d\d-\S+)", line)
        if m:
            key = m.group(1)
            out[key] = ""
        elif key and line.strip() and not line.startswith(">"):
            out[key] += line.strip() + " "
    return out


NARR = _narration()


class Seg:
    key = ""
    sec = ""

    def setup(self):
        self.add(header(TITLE, self.sec))

    def at(self, t):
        if t > self.time:
            self.wait(t - self.time)

    def cue(self, phrase, off=0.0):
        """Chờ tới lúc lời đọc nói tới `phrase`."""
        txt = NARR[self.key]
        i = txt.find(phrase)
        assert i >= 0, f"{self.key}: không thấy '{phrase}'"
        self.at(i / len(txt) * DUR[self.key] + off)

    def fill(self):
        left = DUR[self.key] - self.time
        assert left > -0.05, f"{self.key}: dài quá {-left:.2f} s"
        if left > 0:
            self.wait(left)


def mono(s, size=0.24, color=INK):
    return Text(s, font=MONO, color=color).scale(size)


def card(lines, color, style="tint", w=4.0, h=1.2, size=0.3):
    r = RoundedRectangle(corner_radius=0.18, width=w, height=h, fill_color=color if style == "solid" else _tint(color),
                         fill_opacity=1, stroke_color=color, stroke_width=3)
    t = VGroup(*[text(l, size, DARK if style == "solid" else INK) for l in lines]).arrange(DOWN, buff=0.1).move_to(r)
    return VGroup(r, t)


def strike(m):
    return Line(m.get_left() + RIGHT * 0.15, m.get_right() + LEFT * 0.15, color=RED, stroke_width=5)


def source(s):
    return text(s, 0.22, MUTE, weight="NORMAL").to_corner([-1, -1, 0], buff=0.35)


def sub_card(title, sub, color, w=2.7):
    n = node(title, color, "tint", w=w, h=0.6, size=0.32)
    return VGroup(n, mono(sub, 0.2, MUTE).next_to(n, DOWN, buff=0.1))


# ---------------------------------------------------------------- s01
class S01Hook(Seg, Scene):
    key, sec = "s01-hook", "Agent báo xong, nhưng sai"

    def construct(self):
        term = terminal(["$ npm install", "lockfile: yarn.lock", "# test: không tìm thấy lệnh", "Xong rồi!"], "agent", width=6.2, size=0.32)
        term.move_to([-3.0, 0.2, 0])
        box, rows = VGroup(term[0], term[1], term[2]), term[3]
        rows[1].set_color(RED)
        rows[3].set_color(CYAN)
        agent = labeled(icon_agent(1.1), "Agent").move_to([3.4, 0.5, 0])
        reveal(self, box, agent, rt=0.6)

        self.cue("Nó cài thư viện")
        reveal(self, rows[0], rt=0.4)
        self.cue("trong khi cả nhóm")
        reveal(self, rows[1], rt=0.4)

        self.cue("Rồi nó báo xong", -0.2)
        bubble = node("Xong!", CYAN, "tint", w=1.5, h=0.6).move_to([5.1, 1.6, 0])
        reveal(self, rows[3], bubble, rt=0.5)

        self.cue("dù chưa chạy")
        ver = text("đã kiểm chứng", 0.34, MUTE).move_to([3.4, -1.1, 0])
        reveal(self, rows[2], ver, rt=0.5)
        x = icon_cross(0.4).next_to(ver, LEFT, buff=0.2)
        self.play(FadeIn(x, scale=1.4), run_time=0.35)

        self.cue("Phản xạ đầu tiên", 0.3)
        swap = node("Đổi sang mô hình mạnh hơn?", YELLOW, "tint", h=0.7).move_to([0, -2.7, 0])
        reveal(self, swap, rt=0.5)
        self.cue("Nhưng vấn đề")
        self.play(swap[0].animate.set_stroke(DIM).set_fill(_tint(DIM)), swap[1].animate.set_color(DIM), run_time=0.5)
        self.fill()


# ---------------------------------------------------------------- s02
class S02NotAPrompt(Seg, Scene):
    key, sec = "s02-not-a-prompt", "Harness không phải file prompt"

    def construct(self):
        doc = VGroup(icon_doc(1.3), mono("prompt.md", 0.32)).arrange(DOWN, buff=0.2).move_to([0, -0.1, 0])
        q = text("Harness?", 0.5, PURPLE).next_to(doc, UP, buff=0.35)
        self.cue("nhiều người dùng", -0.6)
        reveal(self, doc, q, rt=0.6, lag=0.4)
        self.cue("Một file prompt chưa phải")
        x = icon_cross(1.1).move_to(doc[0])
        self.play(FadeIn(x, scale=1.4), run_time=0.4)

        self.cue("Khóa Learn Harness", -0.5)
        self.play(FadeOut(doc), FadeOut(q), FadeOut(x), run_time=0.4)
        c = Circle(radius=0.85, fill_color=CYAN, fill_opacity=1, stroke_color=CYAN, stroke_width=3).move_to([0, -0.4, 0])
        model = VGroup(c, text("Mô hình", 0.36, DARK).move_to(c))
        w = text("trọng số", 0.24, MUTE).next_to(c, DOWN, buff=0.12)
        reveal(self, model, w, rt=0.5)

        self.cue("harness là toàn bộ")
        area = Rectangle(width=9.6, height=3.3).move_to([0, -0.4, 0])
        g = group(area, "Harness = mọi thứ còn lại", pad=0.1)
        g[2].set_color(PURPLE)
        self.add(g, model, w)
        self.play(FadeIn(g), run_time=0.6)

        parts = [("File hướng dẫn", "File hướng dẫn", [-3.2, 0.5, 0]), ("công cụ", "Công cụ", [3.2, 0.5, 0]),
                 ("môi trường chạy", "Môi trường chạy", [-3.2, -1.3, 0]), ("các bước kiểm tra", "Bước kiểm tra", [3.2, -1.3, 0])]
        nodes = []
        for ph, lab, pos in parts:
            n = node(lab, PURPLE, "tint", w=2.8).move_to(pos)
            self.cue(ph, -0.2)
            reveal(self, n, rt=0.35)
            nodes.append(n)

        self.cue("Và phần bao quanh")
        arrs = []
        for n in nodes:
            st = n.get_right() if n.get_x() < 0 else n.get_left()
            u = (c.get_center() - st) / np.linalg.norm(c.get_center() - st)
            arrs.append(VGroup(Arrow(st + u * 0.12, c.get_center() - u * 1.0, buff=0, stroke_width=3, color=PURPLE, tip_length=0.16,
                                     max_tip_length_to_length_ratio=0.3)))
        draw(self, *arrs, rt=0.6)
        concl = text("Phần bao quanh quyết định mô hình phát huy được bao nhiêu", 0.32, CYAN).move_to([0, -3.1, 0])
        reveal(self, concl, rt=0.5)
        self.fill()


# ---------------------------------------------------------------- s03
class S03NewEngineer(Seg, Scene):
    key, sec = "s03-new-engineer", "Kỹ sư mới và agent"

    def construct(self):
        user = labeled(icon_user(0.95), "Kỹ sư mới").move_to([-5.75, 0.2, 0])
        docs = VGroup(*[node(l, DIM, "tint", w=3.1, h=0.6, size=0.3) for l in ("README", "hướng dẫn chạy test", "cấu hình CI")])
        docs.arrange(DOWN, buff=0.22).move_to([-2.85, 0.2, 0])
        proj = group(docs, "Dự án không tài liệu", pad=0.3)
        reveal(self, user, proj, rt=0.7, lag=0.4)
        reveal(self, *docs, rt=0.6, lag=0.3)

        self.cue("Không có README")
        s = [strike(d) for d in docs]
        self.play(Create(s[0]), run_time=0.35)
        self.cue("không ai chỉ cách")
        self.play(Create(s[1]), run_time=0.35)
        self.play(Create(s[2]), run_time=0.35)

        self.cue("đoán xem")
        qs = VGroup(*[text("?", sz, YELLOW) for sz in (0.5, 0.7, 0.5)]).arrange(RIGHT, buff=0.12).next_to(user, UP, buff=0.2)
        reveal(self, *qs, rt=0.6, lag=0.3)

        # agent
        self.cue("Agent còn khổ hơn", -0.3)
        cells = VGroup()
        for r in range(3):
            for c in range(2):
                cells.add(RoundedRectangle(corner_radius=0.1, width=2.3, height=0.55, fill_color="#181818", fill_opacity=1,
                                           stroke_color="#444444", stroke_width=2).move_to([2.2 + c * 2.5, -0.1 - r * 0.7, 0]))
        agent = icon_agent(0.8).move_to([3.45, 1.0, 0])
        world = group(VGroup(cells, agent), "Thế giới của agent", pad=0.3)
        reveal(self, world, agent, rt=0.6)
        reveal(self, *cells, rt=0.5, lag=0.1)

        self.cue("Bạn có thể hỏi")
        ask = node("Bạn: hỏi được đồng nghiệp", YELLOW, "tint", size=0.3).move_to([-3.6, -2.6, 0])
        reveal(self, ask, rt=0.4)

        self.cue("chỉ thấy những file", -0.2)
        lit1 = node("file được đưa", CYAN, "tint", w=2.3, h=0.55, size=0.28).move_to(cells[0])
        reveal(self, lit1, rt=0.4)
        self.cue("chỉ chạy được những lệnh", -0.2)
        lit2 = node("lệnh được phép", CYAN, "tint", w=2.3, h=0.55, size=0.28).move_to(cells[1])
        reveal(self, lit2, rt=0.4)

        self.cue("Thứ gì không có")
        no = node("Không có trong repo = không tồn tại", RED, "tint", size=0.3).move_to([3.45, -2.6, 0])
        reveal(self, no, rt=0.5)
        self.fill()


# ---------------------------------------------------------------- s04
class S04TwoCompanies(Seg, Scene):
    key, sec = "s04-two-companies", "OpenAI và Anthropic"

    def construct(self):
        def col(labels, color, x):
            ns = VGroup(*[node(l, color, "tint", w=3.5, h=0.6, size=0.28) for l in labels]).arrange(DOWN, buff=0.22).move_to([x, -0.2, 0])
            return ns

        oa = col(["repo là spec", "thiết kế môi trường", "diễn đạt ý định", "vòng phản hồi"], BLUE, -4.55)
        an = col(["trạng thái liên tục", "đường phục hồi", "theo dõi tiến độ", "Agent SDK = harness đa năng"], ORANGE, 4.55)
        g1, g2 = group(oa, "OpenAI", pad=0.25), group(an, "Anthropic", pad=0.25)
        reveal(self, g1, g2, rt=0.7, lag=0.4)
        src = source("L02, Learn Harness Engineering")
        reveal(self, src, rt=0.3)

        for ph, n in (("OpenAI coi repo", oa[0]), ("thiết kế môi trường", oa[1]), ("diễn đạt ý định", oa[2]), ("xây vòng phản hồi", oa[3]),
                      ("Anthropic thì nhấn", an[0]), ("đường phục hồi", an[1]), ("theo dõi tiến độ", an[2]), ("Họ còn gọi thẳng", an[3])):
            self.cue(ph, -0.2)
            reveal(self, n, rt=0.4)

        self.at(DUR[self.key] - 3.2)
        mid = card(["Ngoài mô hình quyết định", "năng lực thực tế"], CYAN, "solid", w=3.5, h=1.3, size=0.3).move_to([0, -0.2, 0])
        a1 = arrow(g1[0], mid, buff=0.1)
        a2 = arrow(g2[0], mid, buff=0.1)
        draw(self, a1, a2, rt=0.6)
        reveal(self, mid, rt=0.5)
        self.fill()


# ---------------------------------------------------------------- s05
class S05RealTools(Seg, Scene):
    key, sec = "s05-real-tools", "Bốn công cụ, bốn harness"

    def construct(self):
        W, H, Y = 3.0, 3.9, -0.5
        xs = [-4.9, -1.635, 1.635, 4.9]

        def panel(title, x, color=INK):
            r = RoundedRectangle(corner_radius=0.2, width=W, height=H, fill_color=PANEL, fill_opacity=0.45,
                                 stroke_color="#D4D4D4", stroke_width=2.5).move_to([x, Y, 0])
            t = text(title, 0.36, color).move_to([x, Y + H / 2 - 0.4, 0])
            return VGroup(r, t)

        def docrow(name, x, y):
            return VGroup(icon_doc(0.5), mono(name, 0.26)).arrange(RIGHT, buff=0.18).move_to([x, y, 0])

        def note(lines, color, x, y):
            return VGroup(*[text(l, 0.25, color) for l in lines]).arrange(DOWN, buff=0.08).move_to([x, y, 0])

        # Claude Code
        x = xs[0]
        p = panel("Claude Code", x)
        d = docrow("CLAUDE.md", x, 0.45)
        sh = node("shell", PURPLE, "tint", w=1.2, h=0.48, size=0.27).move_to([x - 0.68, -0.4, 0])
        te = node("test", GREEN, "tint", w=1.2, h=0.48, size=0.27).move_to([x + 0.68, -0.4, 0])
        reveal(self, p, d, rt=0.6, lag=0.4)
        self.cue("chạy được lệnh shell", -0.2)
        reveal(self, sh, te, rt=0.6, lag=0.5)
        self.cue("Nhưng nếu bạn không")
        n = note(["chưa ghi lệnh test:", "không tự kiểm tra được"], RED, x, -1.5)
        self.play(te[0].animate.set_stroke(RED).set_fill(_tint(RED)), FadeIn(n, shift=UP * 0.08), run_time=0.5)

        # Cursor
        x = xs[1]
        self.cue("Cursor lấy hướng dẫn", -0.2)
        p = panel("Cursor", x)
        d = docrow(".cursorrules", x, 0.45)
        tm = node("terminal", PURPLE, "tint", w=1.7, h=0.48, size=0.27).move_to([x, -0.4, 0])
        reveal(self, p, d, tm, rt=0.7, lag=0.3)
        self.cue("đóng IDE mở lại")
        dot = Dot(radius=0.09, color=RED).move_to([x, -1.1, 0])
        n = note(["mất ngữ cảnh", "khi mở lại"], RED, x, -1.65)
        reveal(self, dot, n, rt=0.5)

        # Codex
        x = xs[2]
        self.cue("Codex tách mỗi", -0.2)
        p = panel("Codex", x)
        wt = node("git worktree", PURPLE, "tint", w=2.4, h=0.48, size=0.27).move_to([x, 0.45, 0])
        reveal(self, p, wt, rt=0.6, lag=0.4)
        self.cue("kèm log")
        lg = node("logs / metrics / traces", PURPLE, "tint", w=2.7, h=0.48, size=0.23).move_to([x, -0.4, 0])
        reveal(self, lg, rt=0.4)
        self.cue("nên mỗi thay đổi")
        ck = icon_check(0.35).move_to([x, -1.1, 0])
        n = note(["kiểm chứng trong", "môi trường độc lập"], GREEN, x, -1.7)
        reveal(self, ck, n, rt=0.5)

        # AutoGPT
        x = xs[3]
        self.cue("Còn AutoGPT", -0.2)
        p = panel("AutoGPT", x)
        loop = icon_loop(1.5, RED).move_to([x, 0.0, 0])
        center = [x, 0.0, 0]
        reveal(self, p, loop, rt=0.6, lag=0.4)
        loop.add_updater(lambda m, dt: m.rotate(-2.4 * dt, about_point=center))
        self.cue("Ngữ cảnh phình mãi")
        n1 = note(["ngữ cảnh phình mãi"], RED, x, -1.25)
        reveal(self, n1, rt=0.4)
        self.cue("thứ không chạy được là harness")
        n2 = note(["không chạy được:", "harness của nó"], INK, x, -1.9)
        n2[1].set_color(PURPLE)
        reveal(self, n2, rt=0.5)
        self.fill()


# ---------------------------------------------------------------- s06
class S06FiveSubsystems(Seg, Scene):
    key, sec = "s06-five-subsystems", "Năm hệ thống con"

    def construct(self):
        ag_icon = icon_agent(0.9).move_to([-2.5, 0, 0])
        ag_lab = text("Agent", 0.3, CYAN).next_to(ag_icon, DOWN, buff=0.14)
        guide = sub_card("Hướng dẫn", "AGENTS.md / CLAUDE.md", BLUE)
        guide.shift([-5.3, 0, 0] - guide[0].get_center())
        tools = sub_card("Công cụ", "shell / files / tests", PURPLE)
        tools.shift([0.3, 0, 0] - tools[0].get_center())
        env = sub_card("Môi trường", "deps / services / versions", PURPLE)
        env.shift([4.2, 0, 0] - env[0].get_center())
        state = sub_card("Trạng thái", "PROGRESS.md / commits", YELLOW)
        state.shift([-2.5, 2.15, 0] - state[0].get_center())
        fb = sub_card("Phản hồi", "test / lint / build", GREEN)
        fb.shift([4.2, -2.1, 0] - fb[0].get_center())

        def bdg(n, c):
            return badge(n).scale(0.85).move_to(c[0].get_corner([-1, 1, 0]))

        cap_pos = [0, -3.35, 0]
        caps = ["Hướng dẫn: dự án làm gì, công nghệ, lệnh chạy lần đầu, ràng buộc",
                "Công cụ: đủ quyền để làm việc, theo nguyên tắc quyền tối thiểu",
                "Môi trường: khóa phiên bản, Docker hoặc devcontainer để dựng lại được",
                "Trạng thái: việc đã xong, đang làm, đang bị chặn",
                "Phản hồi: test, kiểm tra kiểu, lint, build"]
        cur = [None]

        def caption(s, color=INK):
            t = text(s, 0.3, color).move_to(cap_pos)
            if cur[0] is None:
                self.play(FadeIn(t, shift=UP * 0.08), run_time=0.4)
            else:
                self.play(FadeOut(cur[0]), FadeIn(t, shift=UP * 0.08), run_time=0.4)
            cur[0] = t

        reveal(self, ag_icon, ag_lab, rt=0.6)

        self.cue("Một là hướng dẫn", -0.2)
        reveal(self, guide, bdg(1, guide), rt=0.5)
        a1 = arrow(guide[0], ag_icon, "đọc")
        draw(self, a1, rt=0.5)
        caption(caps[0])

        self.cue("Hai là công cụ", -0.2)
        reveal(self, tools, bdg(2, tools), rt=0.5)
        a2 = arrow(ag_icon, tools[0], "gọi")
        draw(self, a2, rt=0.5)
        caption(caps[1])

        self.cue("Ba là môi trường", -0.2)
        reveal(self, env, bdg(3, env), rt=0.5)
        a3 = arrow(tools[0], env[0], "chạy")
        draw(self, a3, rt=0.5)
        caption(caps[2])

        self.cue("Bốn là trạng thái", -0.2)
        reveal(self, state, bdg(4, state), rt=0.5)
        a4 = arrow(state, ag_icon, "nhớ lại", side=RIGHT)
        draw(self, a4, rt=0.5)
        caption(caps[3])

        self.cue("Năm là phản hồi", -0.2)
        reveal(self, fb, bdg(5, fb), rt=0.5)
        a5 = arrow(env, fb[0], "kết quả", side=RIGHT)
        back_end = ag_lab.get_bottom() + DOWN * 0.12
        a6 = elbow([fb[0].get_left() + LEFT * 0.1, [-2.5, -2.1, 0], back_end], "sửa tiếp", label_at=0)
        draw(self, a5, rt=0.5)
        draw(self, a6, rt=0.7)
        caption(caps[4])

        self.cue("Thiếu một trong năm", -1.6)
        path = VMobject().set_points_as_corners([
            ag_icon.get_right(), tools[0].get_left(), tools[0].get_right(), env[0].get_left(), env[0].get_center(),
            fb[0].get_center(), fb[0].get_left(), [-2.5, -2.1, 0], back_end])
        d = Dot(radius=0.09, color=CYAN).move_to(ag_icon.get_right())
        self.add(d)
        self.play(MoveAlongPath(d, path, rate_func=linear), run_time=2.6)
        self.remove(d)
        caption("Thiếu một trong năm phần, agent làm việc rất gượng gạo", CYAN)
        self.fill()


# ---------------------------------------------------------------- s07
class S07TeamStory(Seg, Scene):
    key, sec = "s07-team-story", "Câu chuyện một nhóm"

    def construct(self):
        y0, H, ax_x = -2.0, 3.0, -5.3
        info = text("React + TypeScript · khoảng 20.000 dòng code", 0.26, MUTE).move_to([0, 2.3, 0]).to_edge(LEFT, buff=0.35)
        gpt = node("GPT-4o · không đổi", CYAN, "solid", size=0.3).move_to([4.95, 2.3, 0])
        axis = VGroup(Line([ax_x, y0, 0], [ax_x, y0 + H + 0.25, 0], color=INK, stroke_width=3),
                      Line([ax_x, y0, 0], [5.0, y0, 0], color=INK, stroke_width=3))
        ticks = VGroup()
        for p in (0, 50, 100):
            y = y0 + H * p / 100
            ticks.add(Line([ax_x - 0.1, y, 0], [ax_x, y, 0], color=INK, stroke_width=3))
            ticks.add(text(f"{p}%", 0.24, MUTE).next_to([ax_x - 0.1, y, 0], LEFT, buff=0.1))
        ylab = text("tỷ lệ thành công", 0.24, MUTE).next_to(axis[0], UP, buff=0.1).align_to(ticks, LEFT)
        src = source("Câu chuyện tham khảo trong L02")
        reveal(self, info, gpt, rt=0.6, lag=0.5)
        reveal(self, axis, ticks, ylab, rt=0.6)
        self.cue("Bài giảng không kèm")
        reveal(self, src, rt=0.4)

        xs = [-3.6, -1.2, 1.2, 3.6]
        spec = [("GĐ1", "README sơ sài", 20, RED, "20%"), ("GĐ2", "+ AGENTS.md", 60, CYAN, "60%"),
                ("GĐ3", "+ lệnh kiểm chứng", 80, CYAN, "80%"), ("GĐ4", "+ file tiến độ", 80, GREEN, "80–100%")]
        cues = ["Lúc đầu chỉ có README", "Thêm file AGENTS", "Ghi thêm lệnh kiểm chứng", "Cuối cùng thêm file tiến độ"]
        pcue = ["năm lần chạy", "tỷ lệ lên sáu mươi", "lên tám mươi phần trăm", "kết quả ổn định"]
        descs = []
        for i, (x, (gd, desc, pct, col, lab)) in enumerate(zip(xs, spec)):
            self.cue(cues[i], -0.2)
            g = text(gd, 0.28).move_to([x, y0 - 0.3, 0])
            dsc = text(desc, 0.24, MUTE).move_to([x, y0 - 0.66, 0])
            descs.append(dsc)
            reveal(self, g, dsc, rt=0.4)
            if i == 2:
                term = terminal(["yarn test && yarn lint && yarn build"], "lệnh kiểm chứng", size=0.24).move_to([0.5, 2.15, 0])
                reveal(self, term, rt=0.5)
            self.cue(pcue[i], -0.2)
            bar = Rectangle(width=1.3, height=H * pct / 100, fill_color=col, fill_opacity=1, stroke_width=0).move_to([x, y0, 0], aligned_edge=DOWN)
            top = bar.get_top()
            anims = [GrowFromEdge(bar, DOWN)]
            if i == 3:
                ext = Rectangle(width=1.3, height=H * 0.2, fill_color=col, fill_opacity=0.35, stroke_color=col, stroke_width=2).move_to(top, aligned_edge=DOWN)
                top = ext.get_top()
            self.play(*anims, run_time=0.6)
            if i == 3:
                self.play(GrowFromEdge(ext, DOWN), run_time=0.4)
            pl = text(lab, 0.32, col).next_to(top, UP, buff=0.12)
            reveal(self, pl, rt=0.3)
            if i == 2:
                lk = arrow(term, pl, buff=0.08)
                draw(self, lk, rt=0.4)

        self.cue("Mô hình không đổi", -0.1)
        ring = RoundedRectangle(corner_radius=0.24, width=gpt.width + 0.2, height=gpt.height + 0.2, stroke_color=INK, stroke_width=3).move_to(gpt)
        self.play(Create(ring), run_time=0.5)
        self.cue("Thứ thay đổi là harness", -0.1)
        self.play(*[d.animate.set_color(PURPLE) for d in descs[1:]], run_time=0.5)
        self.fill()


# ---------------------------------------------------------------- s08
class S08Ablation(Seg, Scene):
    key, sec = "s08-ablation", "Thí nghiệm gỡ bỏ"

    def construct(self):
        blocks = VGroup(*[node(n, c, "tint", w=1.36, h=0.6, size=0.25) for n, c in SUBS]).arrange(RIGHT, buff=0.14)
        blocks.move_to([-2.85, 2.05, 0])
        HB, yb = 2.2, -1.25
        levels = [0.7, 0.6, 0.75, 0.55, 0.3]
        outl, fills = VGroup(), VGroup()
        for b in blocks:
            o = Rectangle(width=0.7, height=HB, stroke_color="#666666", stroke_width=2).move_to([b.get_x(), yb, 0], aligned_edge=DOWN)
            f = Rectangle(width=0.7, height=HB, fill_color=CYAN, fill_opacity=1, stroke_width=0).move_to(o)
            outl.add(o)
            fills.add(f)
        cap = text("hiệu suất khi gỡ từng phần", 0.26, MUTE).move_to([-2.85, 1.35, 0])
        keep = node("Mô hình giữ nguyên", CYAN, "solid", size=0.28, h=0.55).move_to([-2.85, -2.1, 0])
        src = source("ví dụ giả định")

        self.cue("Bài giảng gợi ý", -0.3)
        reveal(self, *blocks, rt=0.9, lag=0.25)
        self.cue("Giữ nguyên mô hình", -0.2)
        reveal(self, keep, cap, outl, fills, src, rt=0.6, lag=0.1)

        self.cue("mỗi lần gỡ đúng", -0.2)
        for i, b in enumerate(blocks):
            self.play(b.animate.set_opacity(0.2), fills[i].animate.stretch_to_fit_height(HB * levels[i], about_edge=DOWN), run_time=0.55)
            self.wait(0.25)
            self.play(b.animate.set_opacity(1), run_time=0.25)

        self.cue("Phần đó đang đóng góp", -0.3)
        hi = RoundedRectangle(corner_radius=0.1, width=1.5, height=HB + 1.75, stroke_color=ORANGE, stroke_width=3)
        hi.move_to([blocks[4].get_x(), (blocks[4].get_top()[1] + yb) / 2, 0])
        orange = card(["Mức giảm lớn nhất", "= giá trị biên lớn nhất"], ORANGE, "solid", w=4.6, h=1.25, size=0.3).move_to([4.2, 1.75, 0])
        self.play(Create(hi), fills[4].animate.set_fill(ORANGE), run_time=0.5)
        reveal(self, orange, rt=0.5)

        self.cue("Nhưng cần cẩn thận")
        red = card(["Chưa phải điểm nghẽn:", "cần nhật ký lỗi"], RED, "tint", w=4.0, h=1.05, size=0.28).move_to([4.2, 0.3, 0])
        reveal(self, red, rt=0.5)
        causes = VGroup(*[node(l, RED, "tint", w=3.0, h=0.46, size=0.25) for l in ("tác vụ mơ hồ", "thiếu ngữ cảnh", "thiếu kiểm chứng")])
        causes.arrange(DOWN, buff=0.14).move_to([4.2, -1.3, 0])
        for ph, c in zip(("tác vụ mơ hồ", "thiếu ngữ cảnh", "hay thiếu kiểm chứng"), causes):
            self.cue(ph, -0.2)
            reveal(self, c, rt=0.3)

        self.cue("Và harness cũng mục dần")
        rot = VGroup(icon_loop(0.5, PURPLE), text("Harness cũng mục dần: rà lại định kỳ", 0.28, PURPLE)).arrange(RIGHT, buff=0.2).move_to([1.6, -3.05, 0])
        reveal(self, rot, rt=0.5)
        self.fill()


# ---------------------------------------------------------------- s09
class S09DoItNow(Seg, Scene):
    key, sec = "s09-do-it-now", "Làm ngay hôm nay"

    def construct(self):
        best = node("Phản hồi: rẻ nhất, lợi nhiều nhất", GREEN, "tint", size=0.3).move_to([-3.4, 2.2, 0])
        reveal(self, best, rt=0.5)

        term = terminal(["## Lệnh xác minh", "- Test: <lệnh test của bạn>", "- Lint: <lệnh lint>", "- Build: <lệnh build>",
                         "- Đầy đủ: <một lệnh chạy tất cả>"], "AGENTS.md", width=5.6, size=0.3).move_to([-3.4, 0.0, 0])
        box, rows = VGroup(term[0], term[1], term[2]), term[3]
        rows[0].set_color(INK)
        self.cue("mở file AGENTS", -0.3)
        reveal(self, box, rt=0.5)
        self.cue("thêm một mục tên là", -0.2)
        reveal(self, rows[0], rt=0.4)
        self.cue("ghi đúng lệnh chạy test", -0.2)
        reveal(self, rows[1], rows[2], rows[3], rt=1.4, lag=0.5)
        self.cue("một lệnh chạy tất cả", -0.3)
        reveal(self, rows[4], rt=0.4)

        # bảng tự chấm
        self.cue("Sau đó tự chấm", -0.2)
        head = text("Tự chấm 1–5", 0.32).move_to([3.7, 2.2, 0])
        note = text("(ví dụ giả định)", 0.22, MUTE, weight="NORMAL").next_to(head, RIGHT, buff=0.15)
        scores = [3, 4, 3, 2, 3]
        tab = VGroup()
        for i, ((name, col), sc) in enumerate(zip(SUBS, scores)):
            y = 1.45 - i * 0.62
            lab = text(name, 0.28).move_to([2.0, y, 0], aligned_edge=LEFT)
            dots = VGroup(*[Circle(radius=0.12, stroke_color=DIM, stroke_width=2, fill_color=DIM, fill_opacity=1 if k < sc else 0) for k in range(5)])
            dots.arrange(RIGHT, buff=0.14).move_to([4.75, y, 0])
            tab.add(VGroup(lab, dots))
        reveal(self, head, note, rt=0.4)
        reveal(self, *tab, rt=1.2, lag=0.3)

        self.cue("chọn phần thấp điểm nhất", -0.2)
        low = tab[3]
        ring = RoundedRectangle(corner_radius=0.14, width=4.3, height=0.54, stroke_color=CYAN, stroke_width=3).move_to([3.75, low.get_y(), 0])
        self.play(Create(ring), low[0].animate.set_color(CYAN),
                  *[d.animate.set_stroke(CYAN).set_fill(CYAN) for d in low[1]], run_time=0.5)
        self.cue("ba mươi phút", -0.2)
        t30 = chip("30 phút", CYAN, 0.28).next_to(ring, DOWN, buff=0.75).set_x(3.75)
        reveal(self, t30, rt=0.4)

        self.cue("Video tiếp theo", -0.2)
        nxt = VGroup(text("Video kế:", 0.3, MUTE), text("Cài DeepSeek Harness (dsh) trên Windows và macOS", 0.32)).arrange(RIGHT, buff=0.2)
        r = RoundedRectangle(corner_radius=0.18, width=nxt.width + 0.8, height=0.8, fill_color=_tint(PURPLE), fill_opacity=1,
                             stroke_color=PURPLE, stroke_width=3)
        nx = VGroup(r, nxt).move_to([0, -3.0, 0])
        reveal(self, nx, rt=0.6)
        self.fill()


# ---------------------------------------------------------------- thumbnail
class Thumbnail(Scene):
    def construct(self):
        self.add(thumb_frame("Harness thật sự là gì?"))
        K = "#111111"
        cards = VGroup(
            thumb_card(icon_doc(1.0, K), "Hướng dẫn"),
            thumb_card(icon_gear(1.0, K), "Công cụ"),
            thumb_card(icon_server(0.95, K), "Môi trường"),
            thumb_card(icon_db(0.8, K), "Trạng thái"),
            thumb_card(icon_check(0.9, K), "Phản hồi"),
        ).arrange(RIGHT, buff=0.25).move_to([0, -0.45, 0])
        for c, col in zip(cards, ("#BFDBFE", "#DDD6FE", "#FBCFE8", "#FDE68A", "#BBF7D0")):
            c[0].set_fill(col)
        tag = Text("Mọi thứ ngoài mô hình", font=FONT, weight=BOLD, color=K).scale(0.9).next_to(cards, DOWN, buff=0.4)
        self.add(cards, tag)
