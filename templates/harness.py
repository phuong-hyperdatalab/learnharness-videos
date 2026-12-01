"""Bổ sung cho kênh DeepSeek Harness Engineering, trên nền templates/bbg.py (bản chép nguyên từ SWD-Videos).

Dùng trong cảnh:  from harness import *
- Đổi tên kênh trên header, giữ nguyên toàn bộ ngữ pháp hình v2.
- terminal(): khối lệnh/đoạn code (STYLE_GUIDE.md mục 9).
- icon_agent(), icon_loop(), icon_plugin(): icon nét cho các khái niệm riêng của kênh.

Không sửa bbg.py ở đây; muốn đổi ngữ pháp hình chung thì sửa ở ../SWD-Videos/templates/bbg.py rồi chép sang.
"""
import bbg
from bbg import *  # noqa: F401,F403
from manim import DOWN, LEFT, RIGHT, UP, Circle, Line, RoundedRectangle, Text, VGroup, Arc, PI, Polygon

bbg.CHANNEL = CHANNEL = "LearnHarness - Làm chủ AI Agent"

MONO = "Noto Sans Mono"  # có trong image manimcommunity/manim; JetBrains Mono thì không
TERM_BG = "#161616"
PROMPT = GREEN
COMMENT = MUTE


def terminal(lines, title="bash", width=None, size=0.3):
    """Khối terminal: thanh tiêu đề 3 chấm + các dòng monospace.
    lines: danh sách chuỗi; dòng bắt đầu bằng '$ ' tô màu dấu nhắc, dòng bắt đầu bằng '#' là chú thích (xám).
    Chữ phải chép đúng từng ký tự từ script.md (reviewer DeepSeek Harness đối chiếu lệnh trên hình)."""
    rows = VGroup()
    for l in lines:
        if l.startswith("$ "):
            row = VGroup(Text("$", font=MONO, color=PROMPT).scale(size), Text(l[2:], font=MONO, color=INK).scale(size)).arrange(RIGHT, buff=0.12)
        else:
            row = Text(l or " ", font=MONO, color=COMMENT if l.startswith("#") else INK).scale(size)
        rows.add(row)
    rows.arrange(DOWN, aligned_edge=LEFT, buff=0.14)
    w = width or max(rows.width + 0.7, 4.0)
    h = rows.height + 0.95
    box = RoundedRectangle(corner_radius=0.16, width=w, height=h, fill_color=TERM_BG, fill_opacity=1, stroke_color="#4A4A4A", stroke_width=2)
    bar = VGroup(*[Circle(radius=0.06, fill_color=c, fill_opacity=1, stroke_width=0) for c in (RED, YELLOW, GREEN)]).arrange(RIGHT, buff=0.1)
    bar.move_to(box.get_corner([-1, 1, 0]) + RIGHT * 0.38 + DOWN * 0.22)
    t = Text(title, font=MONO, color=MUTE).scale(0.24).move_to(box.get_top() + DOWN * 0.22)
    rows.move_to(box).shift(DOWN * 0.18).align_to(box, LEFT).shift(RIGHT * 0.35)
    return VGroup(box, bar, t, rows)


def icon_agent(s=0.6, color=CYAN):
    """Đầu robot: agent / mô hình đang chạy."""
    head = RoundedRectangle(corner_radius=0.08, width=s, height=s * 0.72, color=color, stroke_width=SW)
    eyes = VGroup(*[Circle(radius=s * 0.07, color=color, stroke_width=SW) for _ in range(2)]).arrange(RIGHT, buff=s * 0.22).move_to(head).shift(UP * s * 0.05)
    mouth = Line(LEFT * s * 0.16, RIGHT * s * 0.16, color=color, stroke_width=SW).move_to(head).shift(DOWN * s * 0.17)
    ant = VGroup(Line(head.get_top(), head.get_top() + UP * s * 0.18, color=color, stroke_width=SW),
                 Circle(radius=s * 0.05, color=color, stroke_width=SW).move_to(head.get_top() + UP * s * 0.23))
    return VGroup(head, eyes, mouth, ant)


def icon_loop(s=0.6, color=CYAN):
    """Vòng lặp (loop engineering, retry, maker-checker)."""
    arc = Arc(radius=s * 0.4, start_angle=PI / 2, angle=1.6 * PI, color=color, stroke_width=SW)
    tip_at = arc.get_end()
    tip = Polygon(tip_at + UP * s * 0.12, tip_at + DOWN * s * 0.12, tip_at + RIGHT * s * 0.16, color=color, fill_color=color, fill_opacity=1, stroke_width=0)
    return VGroup(arc, tip)


def icon_plugin(s=0.6, color=PURPLE):
    """Mảnh ghép: plugin Cordis / capability seam."""
    body = RoundedRectangle(corner_radius=0.06, width=s, height=s * 0.7, color=color, stroke_width=SW)
    knob = Circle(radius=s * 0.12, color=color, stroke_width=SW).move_to(body.get_top())
    plug = VGroup(*[Line(UP * 0, DOWN * s * 0.16, color=color, stroke_width=SW * 1.2) for _ in range(2)]).arrange(RIGHT, buff=s * 0.2).next_to(body, DOWN, buff=0)
    return VGroup(body, knob, plug)
