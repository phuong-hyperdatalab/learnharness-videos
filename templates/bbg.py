"""Bộ nhận diện v2 theo STYLE_GUIDE.md: nền than tối, header cố định, icon nét, khối pill, nhóm viền đứt,
mũi tên trắng mảnh có nhãn, số bước khoanh tròn. Thay cho templates/brand.py (v1 nền sáng, đã bỏ).
"""
import numpy as np
from manim import (
    BOLD, DOWN, UP, RIGHT, LEFT, UL, UR, ORIGIN, PI, TAU,
    Arc, Arrow, Circle, DashedVMobject, Dot, Ellipse, Line, MoveAlongPath, Polygon, Rectangle, RoundedRectangle,
    Text, VGroup, VMobject, config, linear, FadeIn, Create, GrowArrow, AnimationGroup, LaggedStart,
)

# ---------- màu ----------
BG = "#232323"        # than tối, phẳng
PANEL = "#3A3A3A"     # nền nhóm (mờ)
INK = "#F5F5F5"       # chữ chính, mũi tên
MUTE = "#A3A3A3"      # chữ phụ
DARK = "#111111"      # chữ trên khối màu đặc
CYAN = "#22B8CF"      # màu nhận diện: tên phần, điểm nhấn chính
YELLOW = "#F5C518"
ORANGE = "#F59E0B"
RED = "#EF5350"       # lỗi, từ chối, đường trả lỗi
GREEN = "#22C55E"     # thành công, dữ liệu
TEAL = "#14B8A6"
PURPLE = "#A78BFA"
BLUE = "#60A5FA"
FONT = "Noto Sans"
CHANNEL = "Kiến trúc phần mềm hiện đại"

config.background_color = BG


def _tint(hex_color, a=0.22):
    """Trộn màu với nền để làm nền khối kiểu 'tint'."""
    c = np.array([int(hex_color[i:i + 2], 16) for i in (1, 3, 5)])
    b = np.array([int(BG[i:i + 2], 16) for i in (1, 3, 5)])
    m = (c * a + b * (1 - a)).astype(int)
    return "#%02X%02X%02X" % tuple(m)


def text(s, size=0.36, color=INK, weight=BOLD):
    return Text(s, font=FONT, color=color, weight=weight).scale(size)


# ---------- khung cố định ----------
def header(title, section=""):
    """Tiêu đề video (trắng) + tên phần hiện tại (cyan) ở góc trên trái; tên kênh góc trên phải."""
    t = text(title, 0.34).to_corner(UL, buff=0.35)
    g = VGroup(t)
    if section:
        g.add(text(section, 0.34, CYAN).next_to(t, DOWN, buff=0.08, aligned_edge=LEFT))
    logo = VGroup(icon_layers(0.22, INK), text(CHANNEL, 0.27)).arrange(RIGHT, buff=0.12).to_corner(UR, buff=0.35)
    return VGroup(g, logo)


def section(title, sec):
    """Header mới khi sang phần khác: chỉ dòng cyan thay đổi."""
    return header(title, sec)


# ---------- khối ----------
def node(label, color=CYAN, style="solid", w=None, h=0.62, size=0.34):
    """solid: nền màu đặc + chữ tối (thực thể chính). tint: nền tối pha màu + viền màu + chữ trắng (thành phần phụ)."""
    t = text(label, size, DARK if style == "solid" else INK)
    w = w or max(t.width + 0.6, 1.4)
    fill = color if style == "solid" else _tint(color)
    r = RoundedRectangle(corner_radius=min(0.18, h / 2), width=w, height=h, fill_color=fill, fill_opacity=1,
                         stroke_color=color, stroke_width=3)
    t.move_to(r)
    return VGroup(r, t)


def chip(label, color=YELLOW, size=0.3):
    """Ô nhỏ (message, item trong hàng đợi, số thứ tự)."""
    t = text(label, size, DARK)
    r = RoundedRectangle(corner_radius=0.1, width=max(t.width + 0.25, 0.42), height=0.42, fill_color=color, fill_opacity=1, stroke_width=0)
    return VGroup(r, t.move_to(r))


def group(mobs, label="", pad=0.35, fill=True):
    """Nhóm: khung bo góc viền đứt trắng, nền xám mờ, nhãn đậm phía trên."""
    box = RoundedRectangle(corner_radius=0.2, width=mobs.width + 2 * pad, height=mobs.height + 2 * pad,
                           stroke_color="#D4D4D4", stroke_width=2.5, fill_color=PANEL, fill_opacity=0.45 if fill else 0)
    box.move_to(mobs)
    dashed = DashedVMobject(box, num_dashes=int((box.width + box.height) * 5), dashed_ratio=0.55)
    bg = box.copy().set_stroke(width=0)
    g = VGroup(bg, dashed)
    if label:
        g.add(text(label, 0.36).next_to(box, UP, buff=0.12))
    return g


def labeled(icon, label, color=INK, size=0.3):
    return VGroup(icon, text(label, size, color)).arrange(DOWN, buff=0.14)


def badge(n, color=INK):
    """Số bước: vòng tròn trắng, số tối."""
    c = Circle(radius=0.2, fill_color=color, fill_opacity=1, stroke_width=0)
    return VGroup(c, text(str(n), 0.32, DARK).move_to(c))


# ---------- mũi tên ----------
def _edge(m, d):
    return m.get_critical_point(d)


def arrow(a, b, label="", color=INK, dashed=False, side=UP, buff=0.12, label_color=None):
    """Mũi tên thẳng mảnh từ cạnh a tới cạnh b, nhãn chữ nhỏ ở giữa."""
    d = b.get_center() - a.get_center()
    if abs(d[0]) >= abs(d[1]):
        s, e = _edge(a, RIGHT if d[0] > 0 else LEFT), _edge(b, LEFT if d[0] > 0 else RIGHT)
        s[1] = e[1] = (s[1] + e[1]) / 2 if abs(s[1] - e[1]) < 0.3 else s[1]
    else:
        s, e = _edge(a, UP if d[1] > 0 else DOWN), _edge(b, DOWN if d[1] > 0 else UP)
    ar = Arrow(s, e, buff=buff, stroke_width=3, color=color, tip_length=0.16, max_tip_length_to_length_ratio=0.2,
               max_stroke_width_to_length_ratio=10)
    if dashed:
        ar = VGroup(DashedVMobject(Line(ar.get_start(), ar.get_end(), stroke_width=3, color=color), num_dashes=12), ar.tip.copy())
    g = VGroup(ar)
    if label:
        g.add(text(label, 0.28, label_color or color).next_to(ar, side, buff=0.08))
    return g


def elbow(points, label="", color=INK, label_at=1, dashed=False):
    """Mũi tên gấp khúc vuông góc qua các điểm; nhãn đặt cạnh đoạn label_at."""
    pts = [np.array(p, dtype=float) for p in points]
    segs = VGroup(*[Line(pts[i], pts[i + 1], stroke_width=3, color=color) for i in range(len(pts) - 2)])
    last = Arrow(pts[-2], pts[-1], buff=0, stroke_width=3, color=color, tip_length=0.16, max_tip_length_to_length_ratio=0.5,
                 max_stroke_width_to_length_ratio=10)
    body = VGroup(*segs, last)
    if dashed:
        body = VGroup(*[DashedVMobject(s, num_dashes=8) for s in segs], last)
    g = VGroup(body)
    if label:
        a, b = pts[label_at], pts[label_at + 1] if label_at + 1 < len(pts) else pts[label_at]
        mid = (a + b) / 2
        horiz = abs(a[1] - b[1]) < 1e-3
        g.add(text(label, 0.28, color).next_to(mid, UP if horiz else RIGHT, buff=0.1))
    return g


def pulse(path_mob, color=CYAN, run_time=0.7):
    """Chấm sáng chạy theo đường (dùng cho luồng dữ liệu đang diễn ra)."""
    line = path_mob[0] if isinstance(path_mob, VGroup) else path_mob
    src = line[0] if isinstance(line, VGroup) else line
    d = Dot(radius=0.07, color=color).move_to(src.get_start())
    return d, MoveAlongPath(d, Line(src.get_start(), (line[-1] if isinstance(line, VGroup) else line).get_end()), rate_func=linear, run_time=run_time)


# ---------- icon nét (vẽ tay bằng hình cơ bản, một màu) ----------
SW = 3.5


def icon_db(s=0.55, color=GREEN):
    w, h = s, s * 1.1
    top = Ellipse(width=w, height=w * 0.32, color=color, stroke_width=SW).shift(UP * h / 2)
    mids = [Arc(radius=1, start_angle=PI, angle=PI, color=color, stroke_width=SW).stretch(w / 2, 0).stretch(w * 0.16, 1).shift(UP * y)
            for y in (h / 6, -h / 6, -h / 2)]
    sides = VGroup(Line([-w / 2, h / 2, 0], [-w / 2, -h / 2, 0], color=color, stroke_width=SW),
                   Line([w / 2, h / 2, 0], [w / 2, -h / 2, 0], color=color, stroke_width=SW))
    return VGroup(top, *mids, sides)


def icon_server(s=0.6, color=INK, n=3):
    rows = VGroup()
    for i in range(n):
        r = RoundedRectangle(corner_radius=0.05, width=s, height=s * 0.28, color=color, stroke_width=SW)
        r.add(Dot(radius=0.03, color=color).move_to(r.get_right() + LEFT * s * 0.15))
        rows.add(r)
    return rows.arrange(DOWN, buff=s * 0.06)


def icon_user(s=0.6, color=YELLOW):
    head = Circle(radius=s * 0.2, color=color, stroke_width=SW).shift(UP * s * 0.2)
    body = Arc(radius=s * 0.38, start_angle=0, angle=PI, color=color, stroke_width=SW).shift(DOWN * s * 0.38)
    return VGroup(head, body)


def icon_phone(s=0.6, color=YELLOW):
    r = RoundedRectangle(corner_radius=0.06, width=s * 0.5, height=s, color=color, stroke_width=SW)
    return VGroup(r, Line(r.get_bottom() + UP * 0.08 + LEFT * 0.05, r.get_bottom() + UP * 0.08 + RIGHT * 0.05, color=color, stroke_width=SW))


def icon_laptop(s=0.7, color=YELLOW):
    screen = RoundedRectangle(corner_radius=0.04, width=s, height=s * 0.62, color=color, stroke_width=SW)
    base = Line(screen.get_corner([-1, -1, 0]) + LEFT * 0.1 + DOWN * 0.06, screen.get_corner([1, -1, 0]) + RIGHT * 0.1 + DOWN * 0.06, color=color, stroke_width=SW)
    return VGroup(screen, base)


def icon_browser(s=0.75, color=BLUE):
    w = RoundedRectangle(corner_radius=0.05, width=s, height=s * 0.7, color=color, stroke_width=SW)
    bar = Line(w.get_corner([-1, 1, 0]) + DOWN * 0.14, w.get_corner([1, 1, 0]) + DOWN * 0.14, color=color, stroke_width=SW)
    dots = VGroup(*[Dot(radius=0.025, color=color) for _ in range(3)]).arrange(RIGHT, buff=0.04).move_to(w.get_corner([-1, 1, 0]) + RIGHT * 0.12 + DOWN * 0.07)
    return VGroup(w, bar, dots)


def icon_queue(s=0.8, color=YELLOW, n=4):
    return VGroup(*[RoundedRectangle(corner_radius=0.03, width=s / (n + 1), height=s * 0.42, color=color, stroke_width=SW) for _ in range(n)]).arrange(RIGHT, buff=s * 0.04)


def icon_layers(s=0.6, color=CYAN):
    def diamond(y):
        return Polygon([-s / 2, y, 0], [0, y + s * 0.18, 0], [s / 2, y, 0], [0, y - s * 0.18, 0], color=color, stroke_width=SW * 0.8)
    return VGroup(diamond(s * 0.18), diamond(0), diamond(-s * 0.18))


def icon_gear(s=0.55, color=TEAL):
    c = Circle(radius=s * 0.18, color=color, stroke_width=SW)
    ring = Circle(radius=s * 0.34, color=color, stroke_width=SW)
    teeth = VGroup(*[Line(ORIGIN, RIGHT * s * 0.12, color=color, stroke_width=SW * 1.6).shift(RIGHT * s * 0.36).rotate(a, about_point=ORIGIN) for a in np.arange(0, TAU, TAU / 8)])
    return VGroup(ring, c, teeth)


def icon_check(s=0.4, color=GREEN):
    return VGroup(Line([-s / 2, 0, 0], [-s / 8, -s / 2.5, 0], color=color, stroke_width=SW * 1.6),
                  Line([-s / 8, -s / 2.5, 0], [s / 2, s / 2.5, 0], color=color, stroke_width=SW * 1.6))


def icon_cross(s=0.36, color=RED):
    return VGroup(Line([-s / 2, -s / 2, 0], [s / 2, s / 2, 0], color=color, stroke_width=SW * 1.6),
                  Line([-s / 2, s / 2, 0], [s / 2, -s / 2, 0], color=color, stroke_width=SW * 1.6))


def icon_doc(s=0.6, color=INK):
    r = RoundedRectangle(corner_radius=0.04, width=s * 0.75, height=s, color=color, stroke_width=SW)
    lines = VGroup(*[Line(LEFT * s * 0.22, RIGHT * s * 0.22, color=color, stroke_width=SW * 0.8) for _ in range(3)]).arrange(DOWN, buff=s * 0.14).move_to(r)
    return VGroup(r, lines)


# ---------- nhịp dựng ----------
def reveal(scene, *mobs, rt=0.5, lag=0.15):
    """Hiện lần lượt (fade + nhích lên rất nhẹ), đúng nhịp lời đọc."""
    scene.play(LaggedStart(*[FadeIn(m, shift=UP * 0.08) for m in mobs], lag_ratio=lag), run_time=rt)


def draw(scene, *arrows, rt=0.5):
    """Vẽ mũi tên từ gốc tới ngọn, nhãn hiện cùng lúc."""
    anims = []
    for a in arrows:
        anims.append(Create(a[0]))
        anims += [FadeIn(x) for x in a[1:]]
    scene.play(*anims, run_time=rt)


# ---------- thumbnail (khác video: nền bạc hà, thanh tiêu đề đen) ----------
MINT = "#7EDCC0"
THUMB_ACCENT = "#2DD4A7"


def thumb_frame(title):
    bar = Rectangle(width=config.frame_width, height=1.45, fill_color="#111111", fill_opacity=1, stroke_width=0).to_edge(UP, buff=0)
    acc = RoundedRectangle(corner_radius=0.06, width=0.16, height=0.9, fill_color=THUMB_ACCENT, fill_opacity=1, stroke_width=0).move_to(bar).to_edge(LEFT, buff=0.4)
    t = Text(title, font=FONT, weight=BOLD, color="#FFFFFF").scale(0.95)
    if t.width > config.frame_width - 1.6:
        t.scale_to_fit_width(config.frame_width - 1.6)
    t.next_to(acc, RIGHT, buff=0.3)
    bg = Rectangle(width=config.frame_width, height=config.frame_height, fill_color=MINT, fill_opacity=1, stroke_width=0)
    return VGroup(bg, bar, acc, t)


def thumb_card(content, label="", w=2.4, h=2.2):
    """Thẻ trắng viền đen dày, icon đậm ở giữa, nhãn đen đậm."""
    r = RoundedRectangle(corner_radius=0.18, width=w, height=h, fill_color="#FFFFFF", fill_opacity=1, stroke_color="#111111", stroke_width=6)
    g = VGroup(r, content.move_to(r).shift(UP * 0.2 if label else 0))
    if label:
        g.add(Text(label, font=FONT, weight=BOLD, color="#111111").scale(0.42).next_to(content, DOWN, buff=0.18))
    return g
