"""Generate the LexiQuest-Thesis FigCraft design matching 2026 Master UI Revision 2 quality,
strictly scoped to the 18 undergraduate thesis frames (UC-01..UC-10, Figures 4-1..4-21).

Visual System (Exact Master UI Revision 2 Tokens):
- Primary:   #5046E5 (Calm Royal Violet-Indigo) | Soft: #EEF0FF
- Mastery:   #0D766E (Deep Emerald-Teal)        | Soft: #E3F5F2
- Momentum:  #D98516 (Warm Amber)               | Soft: #FFF3DA
- Surface:   #F5F6FA (Porcelain Canvas)         | Card: #FFFFFF
- Ink:       #1D2238 (Deep Navy)                | Muted: #646B84 | Border: #E4E7F2
- Alignment: True mathematically centered headings, forms, quiz words, score, and profile!
"""
from __future__ import annotations

import base64
import functools
import html
import json
import shutil
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageFont

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[1]
FONT_PATH = ROOT / "assets" / "fonts" / "NotoSansThai-Variable.ttf"
CLI = shutil.which("figcraft-cli") or r"C:\Program Files\ArtCraft\FigCraft\figcraft-cli.exe"

W, H = 390, 844

# --- Exact LexiQuest 2026 Master UI Revision 2 Tokens ---
SURFACE = "#F5F6FA"
WHITE = "#FFFFFF"
INK = "#1D2238"
MUTED = "#646B84"
SUBTLE = "#949BB0"
BORDER = "#E4E7F2"

PRIMARY = "#5046E5"
PRIMARY_SOFT = "#EEF0FF"
PRIMARY_DARK = "#3B32C2"

MASTERY = "#0D766E"
MASTERY_SOFT = "#E3F5F2"

MOMENTUM = "#D98516"
MOMENTUM_SOFT = "#FFF3DA"

ERROR = "#DC2626"
ERROR_SOFT = "#FEE2E2"

# Exact 4-Tab Order matching Thesis Chapter 4 Figures (4-5, 4-6, 4-19, 4-20)
TABS = [
    ("หมวดหมู่", "06_categories", "library"),
    ("เรียนรู้", "05_home_learn", "learn"),
    ("ร้านค้า", "17_shop_wallpapers", "shop"),
    ("ตั้งค่า", "18_settings_profile", "settings"),
]

SCALE_NAMES = {
    12: "Caption",
    13: "Footnote",
    15: "Subhead",
    17: "Body",
    20: "Title3",
    22: "Title2",
    28: "LargeTitle",
    36: "Display",
}


@functools.lru_cache(None)
def load_font(size: int, bold: bool) -> ImageFont.FreeTypeFont:
    f = ImageFont.truetype(str(FONT_PATH), size)
    try:
        f.set_variation_by_name("Bold" if bold else "Regular")
    except Exception:
        pass
    return f


def rgba(hex_color: str, alpha: float = 1.0) -> dict:
    h = hex_color.lstrip("#")
    return {
        "r": int(h[0:2], 16) / 255.0,
        "g": int(h[2:4], 16) / 255.0,
        "b": int(h[4:6], 16) / 255.0,
        "a": alpha,
    }


def solid_paint(hex_color: str | None, alpha: float = 1.0) -> list:
    if not hex_color:
        return []
    return [{"type": "solid", "color": rgba(hex_color, 1.0), "opacity": alpha, "visible": True, "blend": "normal"}]


def grad_paint(stops: list[tuple[float, str, float]], start=(0.0, 0.0), end=(1.0, 1.0)) -> list:
    return [{
        "type": "gradient",
        "kind": "linear",
        "from": list(start),
        "to": list(end),
        "width": [-1.0, 1.0],
        "opacity": 1.0,
        "visible": True,
        "blend": "normal",
        "stops": [{"position": pos, "color": rgba(col, a)} for pos, col, a in stops],
    }]


def drop_shadow(y: float = 4.0, radius: float = 14.0, spread: float = -3.0,
                color_hex: str = "#1D2238", alpha: float = 0.07, x: float = 0.0) -> dict:
    return {
        "type": "dropShadow",
        "blend": "normal",
        "color": rgba(color_hex, alpha),
        "offset": [x, y],
        "radius": radius,
        "spread": spread,
        "show_behind": False,
        "visible": True,
    }


def bg_blur(radius: float = 20.0) -> dict:
    return {
        "type": "backgroundBlur",
        "blur_type": "uniform",
        "radius": radius,
        "start_radius": 0.0,
        "start": [0.5, 0.0],
        "end": [0.5, 1.0],
        "visible": True,
    }


def stroke_spec(weight: float = 1.0, align: str = "inside") -> dict:
    return {
        "align": align,
        "cap_end": "none",
        "cap_start": "none",
        "dashes": [],
        "join": "miter",
        "miter_limit": 4.0,
        "sides": None,
        "weight": weight,
    }


def run_cli(*args: str | Path) -> str:
    res = subprocess.run([CLI, *map(str, args)], capture_output=True, encoding="utf-8")
    if res.returncode != 0:
        raise RuntimeError(f"figcraft-cli failed: {res.stderr}\n{res.stdout[-1200:]}")
    return res.stdout


class ThesisFigCraftBuilder:
    def __init__(self) -> None:
        self.nodes: dict[int, dict] = {
            1: {
                "id": 1,
                "type": "page",
                "name": "LexiQuest-Thesis · Master UI Revision 2 Style (18 Frames)",
                "width": 0,
                "height": 0,
                "children": [],
                "flows": [],
                "background": rgba("#E2E6F0"),
            }
        }
        self.styles: dict[tuple[int, bool], dict] = {}
        self.ids: dict[str, int] = {}
        self.links: dict[str, list[tuple[int, str, str, float, float, float, float]]] = {}
        self.frame_titles: dict[str, str] = {}
        self.current_key = ""
        self.current_frame = 0

    def _new_id(self) -> int:
        return max(self.nodes.keys()) + 1

    def add_node(self, parent: int, typ: str, name: str, x: float, y: float, w: float, h: float,
                 fills: list | None = None, **extra) -> int:
        nid = self._new_id()
        self.nodes[nid] = {
            "id": nid,
            "parent": parent,
            "type": typ,
            "name": name,
            "transform": [1, 0, 0, 1, round(x, 2), round(y, 2)],
            "width": round(w, 2),
            "height": round(h, 2),
            "fills": fills if fills is not None else [],
            **extra,
        }
        self.nodes[parent]["children"].append(nid)
        return nid

    def create_frame(self, key: str, title: str, col: int, row: int, note: str, bg: str = SURFACE) -> None:
        gx = col * 450
        gy = row * 930
        fid = self.add_node(
            1, "frame", f"{key} · {title}", gx, gy, W, H,
            fills=solid_paint(bg), children=[], clip=True, description=note,
        )
        self.ids[key] = fid
        self.links[key] = []
        self.frame_titles[key] = title

    def use_frame(self, key: str) -> None:
        self.current_key = key
        self.current_frame = self.ids[key]

    def box(self, x: float, y: float, w: float, h: float, fill: str | None = None, r: float = 0,
            parent: int | None = None, name: str = "Box", alpha: float = 1.0, typ: str = "frame",
            fills: list | None = None, stroke_hex: str | None = None, stroke_alpha: float = 1.0,
            stroke_w: float = 1.0, effects: list | None = None, clip: bool = False) -> int:
        actual_type = "frame" if typ in ("frame", "rectangle", "ellipse") else typ
        radius = min(w, h) / 2.0 if typ == "ellipse" else r
        extra: dict = {"children": [], "clip": clip}
        if radius > 0:
            extra["corners"] = {"radii": [radius] * 4, "smoothing": 0.0 if typ == "ellipse" else 0.7}
        if stroke_hex:
            extra["strokes"] = solid_paint(stroke_hex, stroke_alpha)
            extra["stroke"] = stroke_spec(stroke_w)
        if effects:
            extra["effects"] = effects
        resolved_fills = fills if fills is not None else solid_paint(fill, alpha)
        return self.add_node(parent or self.current_frame, actual_type, name, x, y, w, h, fills=resolved_fills, **extra)

    def card(self, x: float, y: float, w: float, h: float, r: float = 18,
             fill: str = WHITE, border: str = BORDER, border_w: float = 1.0,
             parent: int | None = None, name: str = "Card", shadow: bool = False,
             alpha: float = 1.0, blur: float = 0.0, clip: bool = False) -> int:
        effects = []
        if shadow:
            effects.append(drop_shadow(y=6, radius=18, spread=-4, alpha=0.08))
        if blur > 0:
            effects.append(bg_blur(blur))
        return self.box(
            x, y, w, h, fill=fill, alpha=alpha, r=r, parent=parent, name=name,
            stroke_hex=border, stroke_w=border_w, effects=effects or None, clip=clip,
        )

    def snap_size(self, sz: int) -> int:
        for s in sorted(SCALE_NAMES.keys()):
            if sz <= s:
                return s
        return 36

    def text(self, x: float, y: float, content: str, sz: int = 15, color_hex: str = INK,
             bold: bool = False, w: float = 342, parent: int | None = None) -> int:
        s = str(content)
        sz = self.snap_size(sz)
        scales = sorted(SCALE_NAMES.keys())
        while sz > 12 and load_font(sz, bold).getlength(s) > w - 2:
            sz = max(k for k in scales if k < sz)
        nid = self.add_node(
            parent or self.current_frame, "text", s[:40], x, y, w, round(sz * 1.55),
            fills=solid_paint(color_hex, 1.0), characters=s,
            style={
                "font_family": "Noto Sans Thai",
                "font_size": sz,
                "font_style": "Bold" if bold else "Regular",
                "line_height": {"unit": "auto"},
                "letter_spacing": {"unit": "percent", "value": 0},
                "case": "original",
                "decoration": "none",
            },
        )
        tok = (sz, bold)
        if tok not in self.styles:
            sid = f"S:{len(self.styles) + 1}"
            self.styles[tok] = {
                "id": sid,
                "name": f"M2/{SCALE_NAMES[sz]}/{'Bold' if bold else 'Regular'}",
                "type": "text",
                "style": self.nodes[nid]["style"],
            }
        self.nodes[nid]["styles"] = {"text": self.styles[tok]["id"]}
        return nid

    def center_text(self, y: float, content: str, sz: int = 15, color_hex: str = INK,
                    bold: bool = False, container_w: float = W, pad: float = 24,
                    parent: int | None = None) -> int:
        """True mathematical horizontal centering inside any frame/card."""
        s = str(content)
        sz = self.snap_size(sz)
        max_w = container_w - pad * 2
        scales = sorted(SCALE_NAMES.keys())
        while sz > 12 and load_font(sz, bold).getlength(s) > max_w - 2:
            sz = max(k for k in scales if k < sz)
        tw = load_font(sz, bold).getlength(s)
        x = max(pad, (container_w - tw) / 2.0)
        return self.text(x, y, s, sz, color_hex, bold, tw + 8, parent=parent)

    def hotspot(self, x: float, y: float, w: float, h: float, label: str, target: str,
                fill: str | None = None, alpha: float = 1.0, fills: list | None = None,
                r: float = 16, stroke_hex: str | None = None, stroke_alpha: float = 1.0,
                stroke_w: float = 1.0, effects: list | None = None, clip: bool = False) -> int:
        assert target == "@back" or target in self.ids, f"Unknown target {target} from {self.current_key}"
        assert w >= 48 and h >= 44, f"Touch target too small: {self.current_key} -> {label} ({w}x{h})"
        action = [{"type": "back"}] if target == "@back" else (
            [] if target == self.current_key else [{"type": "navigate", "dest": self.ids[target]}]
        )
        extra: dict = {
            "children": [],
            "clip": clip,
            "interactions": [{
                "trigger": {"type": "onClick"},
                "actions": action,
                "transition": {"type": "instant"},
                "duration_ms": 0,
                "easing": "linear",
            }],
        }
        if r > 0:
            extra["corners"] = {"radii": [r] * 4, "smoothing": 0.7}
        if stroke_hex:
            extra["strokes"] = solid_paint(stroke_hex, stroke_alpha)
            extra["stroke"] = stroke_spec(stroke_w)
        if effects:
            extra["effects"] = effects
        resolved_fills = fills if fills is not None else solid_paint(fill, alpha)
        nid = self.add_node(self.current_frame, "frame", label, x, y, w, h, fills=resolved_fills, **extra)
        self.links[self.current_key].append((nid, label, target, x, y, w, h))
        return nid

    # --- Master UI Revision 2 Components ---
    def ios_status_bar(self) -> None:
        self.text(26, 14, "9:41", 13, INK, True, 48)
        self.box(137, 11, 116, 26, "#161925", 13, name="Dynamic Island")
        for i, bh in enumerate([5, 8, 11, 13]):
            self.box(312 + i * 5, 29 - bh, 3, bh, INK, 1)
        self.box(340, 17, 24, 12, INK, 3, alpha=0.30)
        self.box(342, 19, 18, 8, INK, 2)

    def ios_home_indicator(self) -> None:
        self.box(128, 831, 134, 5, INK, 2.5, alpha=0.20)

    def centered_back_header(self, title: str, back_to: str, right_pill: tuple[str, str] | None = None,
                             right_badge: str | None = None) -> float:
        """Exact Master UI Revision 2 Header: Circular < button left, mathematically centered title, optional pill right."""
        self.ios_status_bar()
        b = self.hotspot(20, 48, 48, 44, "ย้อนกลับ", back_to, fill=WHITE, r=22, stroke_hex=BORDER)
        self.center_text(6, "‹", 22, INK, True, container_w=48, pad=4, parent=b)
        self.center_text(57, title, 17, INK, True, container_w=W, pad=82)
        if right_pill:
            rlabel, rdest = right_pill
            rp = self.hotspot(286, 48, 84, 44, rlabel, rdest, fill=PRIMARY_SOFT, r=22)
            self.center_text(11, rlabel, 13, PRIMARY, True, container_w=84, pad=6, parent=rp)
        elif right_badge:
            bw = max(58, round(load_font(12, True).getlength(right_badge) + 22))
            rb = self.box(W - 20 - bw, 56, bw, 28, PRIMARY_SOFT, 14)
            self.center_text(5, right_badge, 12, PRIMARY, True, container_w=bw, pad=4, parent=rb)
        return 108

    def primary_button(self, y: float, label: str, target: str, color_hex: str = PRIMARY,
                       x: float = 24, w: float = 342, h: float = 52) -> int:
        btn = self.hotspot(
            x, y, w, h, label, target, fill=color_hex, r=16,
            effects=[drop_shadow(y=6, radius=16, spread=-4, color_hex=color_hex, alpha=0.26)],
        )
        self.center_text((h - 24) / 2, label, 15, WHITE, True, container_w=w, pad=12, parent=btn)
        return btn

    def secondary_button(self, y: float, label: str, target: str, fg: str = PRIMARY,
                         bg: str = WHITE, border: str | None = BORDER,
                         x: float = 24, w: float = 342, h: float = 48) -> int:
        btn = self.hotspot(x, y, w, h, label, target, fill=bg, r=16, stroke_hex=border)
        self.center_text((h - 22) / 2, label, 15, fg, True, container_w=w, pad=12, parent=btn)
        return btn

    def input_box(self, y: float, value: str, placeholder: bool = False, x: float = 24, w: float = 342) -> float:
        c = self.card(x, y, w, 50, r=14, fill=WHITE, border=BORDER)
        self.text(16, 13, value, 15, SUBTLE if placeholder else INK, False, w - 32, parent=c)
        return y + 62

    def tab_bar(self, active_label: str) -> None:
        """Clean Master UI Revision 2 Bottom Bar with crisp active pill."""
        self.box(0, 756, W, 88, WHITE, 0, alpha=0.96, effects=[bg_blur(20)])
        self.box(0, 756, W, 1, BORDER)
        slot_w = 88
        start_x = 11
        for idx, (label, dest, icon_kind) in enumerate(TABS):
            tx = start_x + idx * (slot_w + 5)
            is_active = label == active_label
            tab = self.hotspot(tx, 762, slot_w, 56, f"แท็บ{label}", dest, fill=None, r=14)
            fg = PRIMARY if is_active else MUTED
            cx = slot_w / 2
            if is_active:
                self.box(cx - 24, 2, 48, 28, PRIMARY_SOFT, 14, parent=tab)
            if icon_kind == "library":
                self.box(cx - 9, 9, 8, 14, fg, 2, parent=tab)
                self.box(cx + 1, 9, 8, 14, fg, 2, parent=tab)
            elif icon_kind == "learn":
                self.box(cx - 9, 10, 18, 10, fg, 3, parent=tab)
                self.box(cx - 5, 21, 10, 3, fg, 1.5, parent=tab)
            elif icon_kind == "shop":
                self.box(cx - 8, 11, 16, 12, fg, 3.5, parent=tab)
                self.box(cx - 4, 7, 8, 5, fg, 2.5, parent=tab)
            else:
                self.box(cx - 4.5, 8, 9, 9, fg, 4.5, parent=tab, typ="ellipse")
                self.box(cx - 8.5, 18, 17, 6.5, fg, 3.2, parent=tab)
            self.center_text(33, label, 12, fg, is_active, container_w=slot_w, pad=2, parent=tab)
        self.ios_home_indicator()

    # --- Build All 18 Frames ---
    def build_all(self) -> None:
        specs = [
            ("01_login", "เข้าสู่ระบบ", 0, 0, "lib/screens/LoginScreen.dart"),
            ("02_register", "สร้างบัญชี", 1, 0, "lib/screens/RegisterScreen.dart"),
            ("03_verify_email", "ยืนยันอีเมล", 2, 0, "lib/screens/OTPScreen.dart"),
            ("04_profile_setup", "ตั้งค่าโปรไฟล์", 3, 0, "lib/screens/RegisterFormScreen.dart"),
            ("05_home_learn", "หน้าหลักเรียนรู้", 0, 1, "lib/screens/Home.dart"),
            ("06_categories", "คลังหมวดหมู่", 1, 1, "lib/screens/CategoriesPage.dart"),
            ("07_category_sheet", "จัดการหมวดหมู่", 2, 1, "lib/screens/CategoriesPage.dart"),
            ("08_vocab_list", "รายการคำศัพท์", 3, 1, "lib/screens/vocab_list_screen.dart"),
            ("09_add_edit_vocab", "เพิ่มและแก้ไขคำศัพท์", 4, 1, "lib/screens/add_vocab_screen.dart"),
            ("10_datamuse_batch", "เพิ่มหลายคำ", 5, 1, "lib/screens/AddMultipleWordsScreen.dart"),
            ("11_choose_mode", "เลือกหมวดฝึก", 0, 2, "lib/screens/ChooseModeScreen.dart"),
            ("12_quiz_meaning", "Quiz ความหมาย", 1, 2, "lib/screens/quiz_screen.dart"),
            ("13_speak_practice", "ฝึกออกเสียง", 2, 2, "lib/screens/SpeakToTextScreen.dart"),
            ("14_word_scramble", "เรียงตัวอักษร", 3, 2, "lib/screens/WordScrambleScreen.dart"),
            ("15_sentence_builder", "เรียงประโยค", 4, 2, "lib/screens/FillInTheBlanksScreen.dart"),
            ("16_score_summary", "ผลการเรียน", 5, 2, "lib/screens/score_screen.dart"),
            ("17_shop_wallpapers", "ร้านค้ารางวัล", 0, 3, "lib/screens/Shop_Page.dart"),
            ("18_settings_profile", "โปรไฟล์และตั้งค่า", 1, 3, "lib/screens/SettingScreen.dart"),
        ]
        for key, title, col, row, note in specs:
            self.create_frame(key, title, col, row, note, bg=SURFACE)

        self._render_01_login()
        self._render_02_register()
        self._render_03_verify_email()
        self._render_04_profile_setup()
        self._render_05_home_learn()
        self._render_06_categories()
        self._render_07_category_sheet()
        self._render_08_vocab_list()
        self._render_09_add_edit_vocab()
        self._render_10_datamuse_batch()
        self._render_11_choose_mode()
        self._render_12_quiz_meaning()
        self._render_13_speak_practice()
        self._render_14_word_scramble()
        self._render_15_sentence_builder()
        self._render_16_score_summary()
        self._render_17_shop_wallpapers()
        self._render_18_settings_profile()

        for flow_name, start_key in [
            ("1. เข้าสู่ระบบ & สมัครสมาชิก", "01_login"),
            ("2. หน้าหลักเรียนรู้", "05_home_learn"),
            ("3. หมวดหมู่ & คลังคำศัพท์", "06_categories"),
            ("4. ลูปฝึกคำศัพท์ 4 ทักษะ", "11_choose_mode"),
            ("5. ร้านค้ารางวัล & โปรไฟล์", "17_shop_wallpapers"),
        ]:
            self.nodes[1]["flows"].append({"start": self.ids[start_key], "name": flow_name, "description": ""})

    def _render_01_login(self) -> None:
        """Exact Master UI Revision 2 Page 3: Perfectly Centered Login Screen!"""
        self.use_frame("01_login")
        self.ios_status_bar()

        # Centered Soft Lavender Squircle Emblem
        logo = self.box(161, 146, 68, 68, PRIMARY_SOFT, 20)
        self.center_text(18, "LQ", 22, PRIMARY, True, container_w=68, pad=4, parent=logo)

        self.center_text(234, "ยินดีต้อนรับกลับ", 28, INK, True)
        self.center_text(276, "เรียนต่อจากคลังคำศัพท์และแต้มสะสมของคุณได้ทันที", 13, MUTED)

        # Clean centered input fields
        y = 324
        y = self.input_box(y, "natapong@kmutnb.ac.th")
        y = self.input_box(y, "••••••••••••")

        self.primary_button(464, "เข้าสู่ระบบ", "05_home_learn")
        self.secondary_button(530, "ยังไม่มีบัญชี? สร้างบัญชีใหม่", "02_register", fg=PRIMARY, bg=PRIMARY_SOFT, border=None)
        self.secondary_button(590, "ตรวจสอบการยืนยันอีเมล", "03_verify_email", fg=MUTED, bg=SURFACE, border=None)
        self.ios_home_indicator()

    def _render_02_register(self) -> None:
        """Exact Master UI Revision 2 Page 3: Clean Register Screen."""
        self.use_frame("02_register")
        y = self.centered_back_header("สร้างบัญชี", "01_login")

        y = self.input_box(y + 12, "อีเมล (เช่น natapong@kmutnb.ac.th)", placeholder=True)
        y = self.input_box(y, "รหัสผ่านอย่างน้อย 6 ตัวอักษร", placeholder=True)
        y = self.input_box(y, "ยืนยันรหัสผ่านอีกครั้ง", placeholder=True)

        info = self.card(24, y + 8, 342, 66, r=16, fill=PRIMARY_SOFT, border=PRIMARY_SOFT)
        self.text(16, 12, "ระบบจะส่งลิงก์ยืนยันตัวตนไปยังอีเมลของคุณ", 13, INK, True, 310, parent=info)
        self.text(16, 36, "เพื่อความปลอดภัยของบัญชีและประวัติคะแนนสะสม", 12, MUTED, False, 310, parent=info)

        self.primary_button(416, "สร้างบัญชี", "03_verify_email")
        self.secondary_button(482, "มีบัญชีอยู่แล้ว? เข้าสู่ระบบ", "01_login", fg=MUTED, bg=SURFACE, border=None)
        self.ios_home_indicator()

    def _render_03_verify_email(self) -> None:
        """Exact Master UI Revision 2 Page 3: Perfectly Centered Email Verify Screen."""
        self.use_frame("03_verify_email")
        self.centered_back_header("ยืนยันอีเมล", "02_register")

        badge = self.box(163, 174, 64, 34, PRIMARY_SOFT, 17)
        self.center_text(7, "VERIFY", 12, PRIMARY, True, container_w=64, pad=4, parent=badge)

        self.center_text(224, "ตรวจอีเมลของคุณ", 22, INK, True)
        self.center_text(260, "ส่งลิงก์ยืนยันไปที่ natapong@kmutnb.ac.th แล้ว", 13, MUTED)

        ok_card = self.card(24, 310, 342, 114, r=20, fill=MASTERY_SOFT, border="#A7F3D0")
        self.center_text(20, "✓", 22, MASTERY, True, container_w=342, parent=ok_card)
        self.center_text(52, "กดลิงก์ในอีเมลเพื่อยืนยันตัวตน", 15, INK, True, container_w=342, parent=ok_card)
        self.center_text(78, "เมื่อกดลิงก์แล้ว ให้แตะปุ่มด้านล่างเพื่อตั้งค่าโปรไฟล์", 12, MUTED, False, container_w=342, parent=ok_card)

        self.primary_button(456, "ฉันยืนยันอีเมลแล้ว", "04_profile_setup", color_hex=PRIMARY)
        self.secondary_button(522, "ส่งลิงก์อีกครั้ง", "02_register", fg=INK, bg=WHITE, border=BORDER)
        self.secondary_button(582, "กลับหน้าเข้าสู่ระบบ", "01_login", fg=MUTED, bg=SURFACE, border=None)
        self.ios_home_indicator()

    def _render_04_profile_setup(self) -> None:
        self.use_frame("04_profile_setup")
        y = self.centered_back_header("ตั้งค่าโปรไฟล์", "03_verify_email")

        av = self.box(159, y + 8, 72, 72, PRIMARY_SOFT, 36, typ="ellipse")
        self.center_text(18, "ณ", 28, PRIMARY, True, container_w=72, pad=4, parent=av)
        self.center_text(y + 92, "ข้อมูลส่วนตัวของคุณ", 20, INK, True)

        fy = y + 136
        fy = self.input_box(fy, "ณฐพงษ์")
        fy = self.input_box(fy, "มณีรัตน์")
        fy = self.input_box(fy, "อายุ 21 ปี")

        self.primary_button(464, "บันทึกและเริ่มใช้งาน", "05_home_learn")
        self.ios_home_indicator()

    def _render_05_home_learn(self) -> None:
        """Exact Master UI Revision 2 Page 2 & Page 6: Calm, Clear Learning Hub."""
        self.use_frame("05_home_learn")
        self.ios_status_bar()

        # Header + right LQ squircle
        self.text(24, 52, "วันนี้พร้อมไปต่อไหม", 22, INK, True, 270)
        self.text(24, 86, "ต่อเนื่อง 5 วัน · แต้มคงเหลือ 53 แต้ม · 3 ดาว", 12, MUTED, False, 280)
        lq = self.box(322, 54, 44, 44, WHITE, 14, stroke_hex=BORDER)
        self.center_text(10, "LQ", 15, INK, True, container_w=44, pad=4, parent=lq)

        # Signature #5046E5 Hero Card ("แผนวันนี้") with crisp white CTA inside!
        hero = self.box(
            24, 120, 342, 152,
            fills=grad_paint([(0.0, "#5B52F0", 1.0), (1.0, PRIMARY, 1.0)]),
            r=22, effects=[drop_shadow(y=10, radius=22, spread=-6, color_hex=PRIMARY, alpha=0.30)],
        )
        self.text(20, 18, "แผนวันนี้", 20, WHITE, True, 200, parent=hero)
        self.text(20, 50, "ฝึกคำศัพท์ A1 รอบละ 10 คำ · ฝึกครบ 4 ทักษะ", 13, "#E0E4FF", False, 300, parent=hero)
        cta = self.hotspot(44, 202, 302, 48, "เริ่มฝึก 10 คำ", "11_choose_mode", fill=WHITE, r=14)
        self.center_text(12, "เริ่มฝึก 10 คำ", 15, PRIMARY, True, container_w=302, pad=12, parent=cta)

        # Progress Card ("ความก้าวหน้าของคุณ") — Page 2 & Page 6 Master UI!
        self.text(24, 294, "ความก้าวหน้าของคุณ", 15, INK, True)
        prog = self.card(24, 326, 342, 134, r=20, fill=WHITE, border=BORDER)
        self.text(18, 18, "A1 · การท่องเที่ยว (Travel)", 15, INK, True, 230, parent=prog)
        pct = self.box(274, 16, 50, 24, PRIMARY_SOFT, 12, parent=prog)
        self.center_text(4, "60%", 12, PRIMARY, True, container_w=50, pad=2, parent=pct)
        self.box(18, 56, 306, 8, SURFACE, 4, parent=prog)
        self.box(18, 56, 184, 8, PRIMARY, 4, parent=prog)
        self.text(18, 78, "เรียนแล้ว 3 / 5 หมวดหมู่ · คะแนนรวม 128 คะแนน", 13, INK, False, 306, parent=prog)
        self.text(18, 102, "เข้าฝึกทุกวันเพื่อรักษาแต้มสะสมของคุณ", 12, MUTED, False, 306, parent=prog)

        # 2-Column Clean Activity Grid ("เมนูเพิ่มเติม")
        self.text(24, 482, "เมนูเพิ่มเติม", 15, INK, True)
        g1 = self.hotspot(24, 514, 165, 104, "คลังคำศัพท์", "06_categories", fill=WHITE, r=18, stroke_hex=BORDER)
        self.text(16, 18, "คลังคำศัพท์", 15, INK, True, 134, parent=g1)
        self.text(16, 46, "6 หมวดหมู่", 13, PRIMARY, True, 134, parent=g1)
        self.text(16, 70, "เพิ่มและแก้ไขคำเอง", 12, MUTED, False, 134, parent=g1)

        g2 = self.hotspot(201, 514, 165, 104, "ประวัติการฝึก", "16_score_summary", fill=WHITE, r=18, stroke_hex=BORDER)
        self.text(16, 18, "ประวัติการฝึก", 15, INK, True, 134, parent=g2)
        self.text(16, 46, "ฝึกแล้ว 14 ครั้ง", 13, MASTERY, True, 134, parent=g2)
        self.text(16, 70, "ดูคะแนนย้อนหลัง", 12, MUTED, False, 134, parent=g2)

        g3 = self.hotspot(24, 632, 342, 86, "ร้านค้ารางวัล", "17_shop_wallpapers", fill=WHITE, r=18, stroke_hex=BORDER)
        self.text(18, 18, "ร้านค้าแลกวอลเปเปอร์", 15, INK, True, 220, parent=g3)
        self.text(18, 46, "มี 53 แต้ม · 3 ดาวพิเศษ พร้อมแลกพื้นหลังใหม่", 12, MOMENTUM, True, 270, parent=g3)
        self.text(312, 28, "›", 20, MUTED, True, 18, parent=g3)

        self.tab_bar("เรียนรู้")

    def _render_06_categories(self) -> None:
        """Exact Master UI Revision 2 Page 4: Clean Summary Card + 2x2 White Category Grid + FAB!"""
        self.use_frame("06_categories")
        self.ios_status_bar()
        self.text(24, 52, "คลังคำศัพท์", 22, INK, True, 200)
        flt = self.hotspot(236, 46, 130, 44, "กรองที่เรียนแล้ว", "06_categories", fill=WHITE, r=22, stroke_hex=BORDER)
        self.center_text(11, "ทั้งหมด / เรียนแล้ว", 12, PRIMARY, True, container_w=130, pad=6, parent=flt)

        # Soft Lavender Summary Card (Page 4 of Master UI!)
        summary = self.card(24, 106, 342, 92, r=20, fill=PRIMARY_SOFT, border=PRIMARY_SOFT)
        self.text(18, 16, "ทั้งหมด 48 คำ", 20, INK, True, 190, parent=summary)
        self.text(18, 48, "6 หมวดหมู่ · เรียนแล้ว 3 หมวด", 12, MUTED, False, 200, parent=summary)
        add_p = self.hotspot(252, 128, 98, 46, "เพิ่มหมวด", "07_category_sheet", fill=WHITE, r=14)
        self.center_text(12, "+ เพิ่มหมวด", 13, PRIMARY, True, container_w=98, pad=6, parent=add_p)

        self.text(24, 220, "หมวดของฉัน", 15, INK, True)
        cats = [
            ("การท่องเที่ยว", "12 คำ · เรียนแล้ว 80%", 24, 252),
            ("อาหาร", "10 คำ · เรียนแล้ว 60%", 201, 252),
            ("สัตว์", "10 คำ · เรียนแล้ว 40%", 24, 378),
            ("อาชีพ", "8 คำ · ยังไม่เริ่ม", 201, 378),
            ("กีฬา", "8 คำ · ยังไม่เริ่ม", 24, 504),
            ("ศัพท์ไอทีของฉัน", "6 คำ · สร้างเอง", 201, 504),
        ]
        for cname, csub, cx, cy in cats:
            cc = self.hotspot(cx, cy, 165, 112, f"หมวด{cname}", "08_vocab_list", fill=WHITE, r=18, stroke_hex=BORDER)
            self.text(16, 18, cname, 17, INK, True, 134, parent=cc)
            self.text(16, 52, csub, 12, MUTED, False, 134, parent=cc)
            bar_w = 132
            self.box(16, 86, bar_w, 5, SURFACE, 2.5, parent=cc)
            if "80%" in csub:
                self.box(16, 86, round(bar_w * 0.8), 5, MASTERY, 2.5, parent=cc)
            elif "60%" in csub:
                self.box(16, 86, round(bar_w * 0.6), 5, PRIMARY, 2.5, parent=cc)
            elif "40%" in csub:
                self.box(16, 86, round(bar_w * 0.4), 5, MOMENTUM, 2.5, parent=cc)

        # Clean Edit Category Pill + Primary FAB (Page 4 of Master UI!)
        edit_bar = self.hotspot(24, 636, 266, 52, "แก้ไขหรือลบหมวดหมู่", "07_category_sheet", fill=WHITE, r=16, stroke_hex=BORDER)
        self.center_text(14, "แก้ไข / ลบหมวดหมู่", 13, MUTED, True, container_w=266, pad=12, parent=edit_bar)
        fab = self.hotspot(308, 634, 58, 56, "เพิ่มหมวดใหม่", "07_category_sheet", fill=PRIMARY, r=18,
                           effects=[drop_shadow(y=8, radius=18, spread=-4, color_hex=PRIMARY, alpha=0.35)])
        self.center_text(10, "+", 28, WHITE, True, container_w=58, pad=4, parent=fab)

        self.tab_bar("หมวดหมู่")

    def _render_07_category_sheet(self) -> None:
        self.use_frame("07_category_sheet")
        self.ios_status_bar()
        self.box(0, 0, W, H, INK, 0, alpha=0.32, effects=[bg_blur(8)])

        sheet = self.card(16, 268, W - 32, 496, r=28, fill=WHITE, border=WHITE, shadow=True)
        self.box(155, 12, 48, 5, BORDER, 2.5, parent=sheet)
        self.center_text(34, "จัดการหมวดหมู่", 20, INK, True, container_w=W - 32, parent=sheet)
        self.center_text(66, "ตั้งชื่อหมวดหมู่คำศัพท์ที่คุณต้องการเรียนรู้", 13, MUTED, False, container_w=W - 32, parent=sheet)

        inp = self.card(20, 112, W - 72, 52, r=14, fill=SURFACE, border=PRIMARY, border_w=1.5, parent=sheet)
        self.text(16, 14, "ศัพท์ไอทีของฉัน", 15, INK, True, W - 104, parent=inp)

        self.primary_button(466, "บันทึกหมวดหมู่", "06_categories", x=36, w=W - 72)
        self.secondary_button(532, "ลบหมวดหมู่นี้", "06_categories", fg=ERROR, bg=ERROR_SOFT, border=None, x=36, w=W - 72)
        self.secondary_button(592, "ยกเลิก", "@back", fg=MUTED, bg=WHITE, border=BORDER, x=36, w=W - 72)
        self.ios_home_indicator()

    def _render_08_vocab_list(self) -> None:
        """Exact Master UI Revision 2 Page 4: Vocab List Screen."""
        self.use_frame("08_vocab_list")
        y = self.centered_back_header("การท่องเที่ยว", "06_categories", right_pill=("ฝึกหมวดนี้", "12_quiz_meaning"))

        sb = self.card(24, y + 4, 342, 46, r=14, fill=WHITE, border=BORDER)
        self.text(16, 12, "ค้นหาคำศัพท์ หรือความหมายภาษาไทย...", 13, SUBTLE, False, 310, parent=sb)

        # Count pill + Batch Add pill
        cnt = self.box(24, y + 64, 72, 32, MASTERY_SOFT, 16)
        self.center_text(6, "12 คำ", 12, MASTERY, True, container_w=72, pad=4, parent=cnt)
        batch = self.hotspot(214, y + 58, 152, 44, "ดึงชุดคำ A1", "10_datamuse_batch", fill=PRIMARY_SOFT, r=14)
        self.center_text(11, "เพิ่มหลายคำ (API)", 13, PRIMARY, True, container_w=152, pad=8, parent=batch)

        wy = y + 114
        for w_en, w_th, pos in [
            ("airport", "สนามบิน · noun", "แก้ไข"),
            ("platform", "ชานชาลา · noun", "แก้ไข"),
            ("ticket", "ตั๋วโดยสาร · noun", "แก้ไข"),
            ("travel", "เดินทาง · verb", "แก้ไข"),
        ]:
            wc = self.hotspot(24, wy, 342, 84, f"แก้ไข {w_en}", "09_add_edit_vocab", fill=WHITE, r=18, stroke_hex=BORDER)
            self.text(18, 16, w_en, 17, INK, True, 210, parent=wc)
            self.text(18, 46, w_th, 13, MUTED, False, 210, parent=wc)
            badge = self.box(256, 26, 70, 32, PRIMARY_SOFT, 12, parent=wc)
            self.center_text(6, pos, 12, PRIMARY, True, container_w=70, pad=4, parent=badge)
            wy += 96

        # Floating Primary + FAB
        fab = self.hotspot(308, 744, 58, 56, "เพิ่มคำศัพท์ใหม่", "09_add_edit_vocab", fill=PRIMARY, r=18,
                           effects=[drop_shadow(y=8, radius=18, spread=-4, color_hex=PRIMARY, alpha=0.35)])
        self.center_text(10, "+", 28, WHITE, True, container_w=58, pad=4, parent=fab)
        self.ios_home_indicator()

    def _render_09_add_edit_vocab(self) -> None:
        """Exact Master UI Revision 2 Page 5: Add / Edit Word Screen."""
        self.use_frame("09_add_edit_vocab")
        y = self.centered_back_header("เพิ่ม / แก้ไขคำศัพท์", "08_vocab_list")

        y = self.input_box(y + 12, "airport")
        y = self.input_box(y, "สนามบิน")

        # Part of speech clean chips
        cx = 24
        for clabel, active in [("noun", True), ("verb", False), ("adjective", False), ("adverb", False)]:
            cw = 80
            cb = self.box(cx, y + 4, cw, 38, PRIMARY if active else WHITE, 12, stroke_hex=None if active else BORDER)
            self.center_text(9, clabel, 13, WHITE if active else MUTED, active, container_w=cw, pad=4, parent=cb)
            cx += cw + 7

        note = self.card(24, y + 60, 342, 62, r=16, fill=PRIMARY_SOFT, border=PRIMARY_SOFT)
        self.text(16, 12, "ตรวจสอบคำซ้ำในหมวดหมู่อัตโนมัติ", 13, INK, True, 310, parent=note)
        self.text(16, 34, "สามารถกลับมาแก้ไขความหมายและประเภทคำได้ตลอดเวลา", 12, MUTED, False, 310, parent=note)

        self.primary_button(404, "บันทึกคำศัพท์", "08_vocab_list")
        self.secondary_button(470, "ลบคำศัพท์นี้", "08_vocab_list", fg=ERROR, bg=ERROR_SOFT, border=None)
        self.ios_home_indicator()

    def _render_10_datamuse_batch(self) -> None:
        """Exact Master UI Revision 2 Page 5: Batch Add Screen."""
        self.use_frame("10_datamuse_batch")
        y = self.centered_back_header("เพิ่มหลายคำ", "08_vocab_list", right_badge="4 คำ")

        fy = y + 12
        for w_en, w_th in [("passport", "หนังสือเดินทาง · noun"), ("luggage", "กระเป๋าเดินทาง · noun"),
                           ("flight", "เที่ยวบิน · noun"), ("hotel", "โรงแรม · noun")]:
            rc = self.card(24, fy, 342, 74, r=18, fill=WHITE, border=BORDER)
            self.text(18, 14, w_en, 17, INK, True, 240, parent=rc)
            self.text(18, 42, w_th, 13, MUTED, False, 240, parent=rc)
            chk = self.box(294, 23, 28, 28, MASTERY_SOFT, 14, parent=rc, typ="ellipse")
            self.center_text(4, "✓", 13, MASTERY, True, container_w=28, pad=2, parent=chk)
            fy += 86

        self.primary_button(486, "บันทึก 4 คำที่เลือก", "08_vocab_list")
        self.secondary_button(552, "ย้อนกลับ", "@back", fg=MUTED, bg=WHITE, border=BORDER)
        self.ios_home_indicator()

    def _render_11_choose_mode(self) -> None:
        """Exact Master UI Revision 2 Page 6: Mode & Category Selector."""
        self.use_frame("11_choose_mode")
        y = self.centered_back_header("เลือกหมวดฝึก", "05_home_learn")

        a1 = self.hotspot(24, y + 10, 342, 84, "คำศัพท์มาตรฐาน A1", "12_quiz_meaning", fill=PRIMARY_SOFT, r=18)
        self.text(18, 16, "คำศัพท์มาตรฐานในแอป (A1)", 17, INK, True, 240, parent=a1)
        self.text(18, 46, "สุ่ม 10 คำ · ฝึกครบ 4 ทักษะ", 12, MUTED, False, 240, parent=a1)
        rec = self.box(264, 28, 60, 26, PRIMARY, 13, parent=a1)
        self.center_text(4, "แนะนำ", 12, WHITE, True, container_w=60, pad=4, parent=rec)

        cy = y + 112
        for cname, ccnt in [("การท่องเที่ยว", "12 คำ"), ("อาหาร", "10 คำ"), ("สัตว์", "10 คำ"), ("ศัพท์ไอทีของฉัน", "6 คำ")]:
            rc = self.hotspot(24, cy, 342, 74, f"ฝึก {cname}", "12_quiz_meaning", fill=WHITE, r=18, stroke_hex=BORDER)
            self.text(18, 14, cname, 17, INK, True, 250, parent=rc)
            self.text(18, 42, ccnt, 12, MUTED, False, 200, parent=rc)
            self.text(312, 22, "›", 20, MUTED, True, 18, parent=rc)
            cy += 86

        hint = self.card(24, cy + 8, 342, 66, r=16, fill=MOMENTUM_SOFT, border=MOMENTUM_SOFT)
        self.text(16, 12, "หมวดหมู่ที่พร้อมฝึก", 13, INK, True, 300, parent=hint)
        self.text(16, 36, "หมวดหมู่คำศัพท์ที่เพิ่มเองต้องมีอย่างน้อย 5 คำขึ้นไป", 12, MUTED, False, 300, parent=hint)
        self.ios_home_indicator()

    def _render_12_quiz_meaning(self) -> None:
        """Exact Master UI Revision 2 Page 7: Centered Word + Clean Choices + Emerald Feedback Card over Soft Wallpaper!"""
        self.use_frame("12_quiz_meaning")
        # Soft Pastel Wallpaper Backdrop (Refined Sunset Gradient — Fig 4-21!)
        self.box(0, 0, W, H, fills=grad_paint([(0.0, "#EAE8FF", 1.0), (0.55, "#F6F3FF", 1.0), (1.0, "#FCEEE8", 1.0)]))
        y = self.centered_back_header("Quiz ตามหมวด", "11_choose_mode", right_badge="1 / 10")

        # Thin centered progress bar
        self.box(24, y + 2, 342, 5, WHITE, 2.5, alpha=0.8)
        self.box(24, y + 2, 68, 5, PRIMARY, 2.5)

        # Frosted Clean Word Panel (Centered!)
        qcard = self.card(24, y + 22, 342, 136, r=22, fill=WHITE, border=WHITE, alpha=0.88, blur=20, shadow=True)
        self.center_text(22, "Map", 36, INK, True, container_w=342, parent=qcard)
        self.center_text(74, "noun · แตะเพื่อฟังเสียงอ่าน", 13, MUTED, False, container_w=342, parent=qcard)

        # 4 Crisp Choice Cards (Page 7 of Master UI!)
        oy = y + 178
        for label, is_right in [("หนังสือเดินทาง", False), ("แผนที่", True), ("จุดหมายปลายทาง", False), ("กระเป๋าเดินทาง", False)]:
            oc = self.card(
                24, oy, 342, 56, r=16,
                fill=MASTERY_SOFT if is_right else WHITE,
                border=MASTERY if is_right else BORDER,
                border_w=1.5 if is_right else 1.0,
                alpha=0.96 if is_right else 0.90,
            )
            self.text(18, 15, f"✓  {label}" if is_right else label, 15, MASTERY if is_right else INK, is_right, 300, parent=oc)
            oy += 66

        # Persistent Emerald Feedback Card at bottom (Exact Page 7 of Master UI!)
        fb = self.card(24, 574, 342, 168, r=22, fill=MASTERY_SOFT, border="#A7F3D0", shadow=True)
        self.text(18, 16, "ถูกต้อง · บันทึกแล้ว (+1 แต้ม)", 15, MASTERY, True, 306, parent=fb)
        self.text(18, 42, "Map = แผนที่ (noun)", 13, INK, True, 306, parent=fb)
        self.text(18, 64, "ไปต่อเพื่อฝึกออกเสียง เรียงอักษร และเรียงประโยค", 12, MUTED, False, 306, parent=fb)

        self.primary_button(676, "ไปฝึกออกเสียง", "13_speak_practice", color_hex=MASTERY, x=42, w=306, h=48)
        self.secondary_button(754, "ดูสรุปผลรอบนี้", "16_score_summary", fg=PRIMARY, bg=WHITE, border=BORDER)
        self.ios_home_indicator()

    def _render_13_speak_practice(self) -> None:
        self.use_frame("13_speak_practice")
        y = self.centered_back_header("ฝึกออกเสียง", "12_quiz_meaning", right_badge="2 / 4")
        self.box(24, y + 2, 342, 5, BORDER, 2.5)
        self.box(24, y + 2, 171, 5, PRIMARY, 2.5)

        self.center_text(y + 42, "Map", 36, INK, True)
        self.center_text(y + 96, "/mæp/ · แผนที่", 15, MUTED)

        # Centered Mic Card
        mc = self.card(24, y + 148, 342, 234, r=24, fill=WHITE, border=BORDER, shadow=True)
        mic = self.box(131, 30, 80, 80, MASTERY_SOFT, 40, parent=mc, typ="ellipse")
        inner = self.box(14, 14, 52, 52, MASTERY, 26, parent=mic, typ="ellipse")
        self.box(21, 14, 10, 18, WHITE, 5, parent=inner)
        self.box(19, 34, 14, 3, WHITE, 1.5, parent=inner)
        self.center_text(132, "“ map ” · ออกเสียงถูกต้อง", 17, MASTERY, True, container_w=342, parent=mc)
        self.center_text(168, "แตะไอคอนไมโครโฟนเพื่อฝึกพูดซ้ำได้อีกครั้ง", 12, MUTED, False, container_w=342, parent=mc)

        self.primary_button(584, "ไปเรียงตัวอักษร", "14_word_scramble")
        self.secondary_button(650, "ข้ามขั้นตอนนี้", "14_word_scramble", fg=MUTED)
        self.ios_home_indicator()

    def _render_14_word_scramble(self) -> None:
        """Exact Master UI Revision 2 Page 11: Word Scramble Screen."""
        self.use_frame("14_word_scramble")
        y = self.centered_back_header("เรียงตัวอักษร", "13_speak_practice", right_badge="3 / 4")
        self.box(24, y + 2, 342, 5, BORDER, 2.5)
        self.box(24, y + 2, 256, 5, PRIMARY, 2.5)

        self.center_text(y + 34, "สร้างคำที่แปลว่า “แผนที่”", 15, MUTED)
        self.center_text(y + 78, "M   a   p", 36, PRIMARY, True)
        self.box(115, y + 132, 160, 2, BORDER)

        # Clean 2-Column White Tiles (Page 11 of Master UI!)
        tiles = [("M", 24, y + 170), ("a", 201, y + 170), ("p", 24, y + 246), ("ล้าง", 201, y + 246)]
        for tlabel, tx, ty in tiles:
            is_clear = tlabel == "ล้าง"
            tc = self.card(tx, ty, 165, 62, r=16, fill=PRIMARY_SOFT if is_clear else WHITE, border=PRIMARY_SOFT if is_clear else BORDER)
            self.center_text(18, tlabel, 17, PRIMARY if is_clear else INK, True, container_w=165, parent=tc)

        self.primary_button(584, "ตรวจคำตอบ", "15_sentence_builder")
        self.secondary_button(650, "เริ่มเรียงใหม่", "14_word_scramble", fg=MUTED)
        self.ios_home_indicator()

    def _render_15_sentence_builder(self) -> None:
        """Exact Master UI Revision 2 Page 11: Sentence Scramble Screen."""
        self.use_frame("15_sentence_builder")
        y = self.centered_back_header("เรียงประโยค", "14_word_scramble", right_badge="4 / 4")
        self.box(24, y + 2, 342, 5, BORDER, 2.5)
        self.box(24, y + 2, 342, 5, PRIMARY, 2.5)

        self.center_text(y + 28, "เรียงคำให้เป็นประโยคที่ถูกต้อง", 15, MUTED)
        self.center_text(y + 58, "“ ฉันใช้แผนที่สำหรับการเดินทาง ”", 15, INK, True)

        # Soft Lavender Sentence Drop Card (Exact Page 11 of Master UI!)
        drop = self.card(24, y + 104, 342, 120, r=20, fill=PRIMARY_SOFT, border=PRIMARY_SOFT)
        px, py = 18, 18
        for w in ["I", "use", "a", "map", "to", "travel"]:
            ww = max(52, round(load_font(15, True).getlength(w) + 26))
            if px + ww > 322:
                px = 18
                py += 44
            ch = self.box(px, py, ww, 36, WHITE, 10, parent=drop)
            self.center_text(7, w, 15, PRIMARY, True, container_w=ww, pad=4, parent=ch)
            px += ww + 8

        self.text(24, y + 248, "คำที่เหลือ", 13, MUTED, True)
        bx = 24
        for w in ["travel", "map", "I", "a"]:
            bw = 78
            bc = self.card(bx, y + 276, bw, 42, r=12, fill=WHITE, border=BORDER)
            self.center_text(10, w, 13, SUBTLE, True, container_w=bw, pad=4, parent=bc)
            bx += bw + 10

        self.primary_button(584, "ตรวจประโยคและดูผล", "16_score_summary")
        self.secondary_button(650, "ล้างประโยค", "15_sentence_builder", fg=MUTED)
        self.ios_home_indicator()

    def _render_16_score_summary(self) -> None:
        """Exact Master UI Revision 2 Page 7: Centered Big Score + Clean Pills + History."""
        self.use_frame("16_score_summary")
        y = self.centered_back_header("ผลการเรียน", "05_home_learn")

        self.center_text(y + 10, "ทำรอบนี้เสร็จแล้ว · การท่องเที่ยว", 13, MUTED)
        self.center_text(y + 38, "8 / 10", 36, INK, True)

        # Centered Right / Wrong Pills
        p1 = self.box(106, y + 98, 84, 30, MASTERY_SOFT, 15)
        self.center_text(6, "ถูก 8", 12, MASTERY, True, container_w=84, pad=4, parent=p1)
        p2 = self.box(200, y + 98, 84, 30, MOMENTUM_SOFT, 15)
        self.center_text(6, "ผิด 2", 12, MOMENTUM, True, container_w=84, pad=4, parent=p2)

        # History Card (UC-08-03)
        self.text(24, y + 150, "ประวัติการฝึกล่าสุด", 15, INK, True)
        hy = y + 182
        for hcat, hdate, hscore in [
            ("การท่องเที่ยว", "วันนี้ · 11:40 น.", "8/10 (+8 แต้ม)"),
            ("อาหาร", "เมื่อวาน · 19:15 น.", "10/10 (+10 แต้ม)"),
            ("สัตว์", "23 ธ.ค. · 20:05 น.", "7/10 (+7 แต้ม)"),
        ]:
            hc = self.card(24, hy, 342, 66, r=16, fill=WHITE, border=BORDER)
            self.text(16, 12, hcat, 15, INK, True, 170, parent=hc)
            self.text(16, 36, hdate, 12, MUTED, False, 150, parent=hc)
            self.text(212, 22, hscore, 13, MASTERY, True, 118, parent=hc)
            hy += 76

        self.primary_button(584, "ฝึกหมวดนี้อีกครั้ง", "12_quiz_meaning", color_hex=MASTERY)
        self.secondary_button(650, "กลับสู่หน้าหลัก", "05_home_learn", fg=PRIMARY, bg=WHITE, border=BORDER)
        self.ios_home_indicator()

    def _render_17_shop_wallpapers(self) -> None:
        """Exact Master UI Revision 2 Page 16: Refined Pastel Wallpaper Grid + Points Pill."""
        self.use_frame("17_shop_wallpapers")
        self.ios_status_bar()
        self.text(24, 52, "ร้านค้ารางวัล", 22, INK, True, 200)
        pts = self.box(254, 50, 112, 34, MOMENTUM_SOFT, 17)
        self.center_text(7, "53 แต้ม · 3 ดาว", 12, MOMENTUM, True, container_w=112, pad=4, parent=pts)

        # Clean 2x2 Pastel Wallpaper Cards (Exact Page 16 of Master UI!)
        wps = [
            ("Calm Violet", "กำลังใช้งาน", "#E4E2FF", INK, True, 24, 116),
            ("Morning Teal", "เป็นเจ้าของแล้ว", "#D5F2EC", INK, False, 201, 116),
            ("Sunset Dawn", "50 แต้ม", "#FCE8CC", INK, False, 24, 336),
            ("Night Study", "3 ดาวพิเศษ", "#1E2238", WHITE, False, 201, 336),
        ]
        for wname, wstatus, wbg, wfg, equipped, wx, wy in wps:
            wc = self.hotspot(
                wx, wy, 165, 204, f"วอลเปเปอร์ {wname}", "12_quiz_meaning",
                fill=wbg, r=22, stroke_hex=PRIMARY if equipped else BORDER, stroke_w=2.0 if equipped else 1.0,
            )
            self.text(16, 20, wname, 17, wfg, True, 134, parent=wc)
            self.text(16, 50, wstatus, 12, PRIMARY if equipped else (SUBTLE if wfg == WHITE else MUTED), True, 134, parent=wc)
            if equipped:
                chk = self.box(122, 16, 28, 28, PRIMARY, 14, parent=wc, typ="ellipse")
                self.center_text(4, "✓", 13, WHITE, True, container_w=28, pad=2, parent=chk)

        note = self.card(24, 560, 342, 62, r=16, fill=WHITE, border=BORDER)
        self.center_text(12, "แต้มจากการฝึกใช้แลกพื้นหลังตกแต่งหน้า Quiz ได้ทันที", 13, INK, True, container_w=342, parent=note)
        self.center_text(34, "ไม่กระทบคะแนนสะสมรวม (totalPoints) ของคุณ", 12, MUTED, False, container_w=342, parent=note)

        self.primary_button(642, "ดูตัวอย่างบนหน้าฝึกคำศัพท์", "12_quiz_meaning")
        self.tab_bar("ร้านค้า")

    def _render_18_settings_profile(self) -> None:
        """Exact Master UI Revision 2 Page 17: Centered Avatar + 2x2 Stat Bento + Clean Rows."""
        self.use_frame("18_settings_profile")
        self.ios_status_bar()
        self.text(24, 52, "โปรไฟล์", 22, INK, True, 180)

        # Centered Avatar + Name + Email (Exact Page 17 of Master UI!)
        av = self.box(159, 98, 72, 72, PRIMARY_SOFT, 36, typ="ellipse")
        self.center_text(18, "ณ", 28, PRIMARY, True, container_w=72, pad=4, parent=av)
        self.center_text(182, "ณฐพงษ์ มณีรัตน์", 17, INK, True)
        self.center_text(210, "natapong@kmutnb.ac.th · ยืนยันแล้ว", 12, MUTED)

        # Clean 2x2 Stat Bento Grid (Exact Page 17 of Master UI!)
        stats = [
            ("53", "แต้มใช้แลก", 24, 248),
            ("5 วัน", "เข้าฝึกต่อเนื่อง", 201, 248),
            ("128", "คะแนนสะสมรวม", 24, 346),
            ("14 ครั้ง", "จำนวนครั้งที่ฝึก", 201, 346),
        ]
        for val, lbl, sx, sy in stats:
            sc = self.card(sx, sy, 165, 86, r=18, fill=WHITE, border=BORDER)
            self.text(16, 16, val, 22, INK, True, 134, parent=sc)
            self.text(16, 52, lbl, 12, MUTED, False, 134, parent=sc)

        # Clean Management Section
        self.text(24, 456, "จัดการบัญชี", 15, INK, True)
        rows = [
            ("แก้ไขชื่อ-นามสกุล และอายุ", "04_profile_setup"),
            ("เลือกวอลเปเปอร์ส่วนตัว", "17_shop_wallpapers"),
            ("ประวัติการฝึกคำศัพท์", "16_score_summary"),
        ]
        ry = 488
        for rlabel, rdest in rows:
            rc = self.hotspot(24, ry, 342, 56, rlabel, rdest, fill=WHITE, r=16, stroke_hex=BORDER)
            self.text(18, 16, rlabel, 15, INK, True, 280, parent=rc)
            self.text(312, 14, "›", 20, MUTED, True, 18, parent=rc)
            ry += 66

        self.secondary_button(690, "ออกจากระบบ", "01_login", fg=ERROR, bg=ERROR_SOFT, border=None)
        self.tab_bar("ตั้งค่า")

    def to_document(self) -> dict:
        return {
            "format": "figcraft",
            "version": 1,
            "name": "LexiQuest-Thesis · Master UI Revision 2 Style (18 Frames)",
            "current_page": 1,
            "pages": [1],
            "next_id": max(self.nodes.keys()) + 1,
            "nodes": self.nodes,
            "styles": list(self.styles.values()),
            "comments": [],
            "document_colors": [],
            "variables": {"collections": [], "variables": []},
            "imageIndex": [],
        }

    def validate_graph(self) -> int:
        total_links = 0
        for key, llist in self.links.items():
            for i, (_, label1, target1, x1, y1, w1, h1) in enumerate(llist):
                assert 0 <= x1 and 0 <= y1 and x1 + w1 <= W and y1 + h1 <= H, f"{key}:{label1} out of bounds"
                total_links += 1
                for _, label2, _, x2, y2, w2, h2 in llist[:i]:
                    overlap_x = min(x1 + w1, x2 + w2) - max(x1, x2)
                    overlap_y = min(y1 + h1, y2 + h2) - max(y1, y2)
                    assert overlap_x <= 0 or overlap_y <= 0, f"Overlap on {key}: '{label1}' vs '{label2}'"

        seen = set()
        queue = ["01_login"]
        while queue:
            cur = queue.pop(0)
            if cur in seen:
                continue
            seen.add(cur)
            for _, _, tgt, *_ in self.links[cur]:
                if tgt != "@back" and tgt not in seen:
                    queue.append(tgt)
        missing = set(self.ids.keys()) - seen
        assert not missing, f"Unreachable screens from 01_login: {missing}"
        return total_links


def build_showcase_boards(builder: ThesisFigCraftBuilder, frames_dir: Path, out_dir: Path) -> list[Path]:
    groups = [
        ("board_1_auth_onboarding.png", ["01_login", "02_register", "03_verify_email", "04_profile_setup"]),
        ("board_2_hub_and_vocab_crud.png", ["05_home_learn", "06_categories", "07_category_sheet", "08_vocab_list", "09_add_edit_vocab", "10_datamuse_batch"]),
        ("board_3_practice_4_skills.png", ["11_choose_mode", "12_quiz_meaning", "13_speak_practice", "14_word_scramble", "15_sentence_builder", "16_score_summary"]),
        ("board_4_shop_and_settings.png", ["17_shop_wallpapers", "18_settings_profile", "12_quiz_meaning", "05_home_learn"]),
    ]
    saved_boards: list[Path] = []
    for filename, keys in groups:
        cols = 4 if len(keys) == 4 else 3
        rows = (len(keys) + cols - 1) // cols
        card_w, card_h = 312, 675
        pad = 24
        bw = cols * card_w + (cols + 1) * pad
        bh = rows * card_h + (rows + 1) * pad
        board = Image.new("RGB", (bw, bh), "#E2E6F0")
        for idx, k in enumerate(keys):
            img_path = next(frames_dir.glob(f"{k}*.png"))
            with Image.open(img_path) as im:
                resized = im.convert("RGB").resize((card_w, card_h), Image.Resampling.LANCZOS)
                c = idx % cols
                r = idx // cols
                board.paste(resized, (pad + c * (card_w + pad), pad + r * (card_h + pad)))
        dest = out_dir / filename
        board.save(dest, optimize=True)
        saved_boards.append(dest)
    return saved_boards


def build_interactive_html(builder: ThesisFigCraftBuilder, frames_dir: Path, out_html: Path) -> None:
    sections = []
    for key in builder.ids:
        title = html.escape(builder.frame_titles[key], quote=True)
        img_path = next(frames_dir.glob(f"{key}*.png"))
        b64 = base64.b64encode(img_path.read_bytes()).decode("ascii")
        sections.append(f'<section id="{key}" data-title="{title}" hidden>')
        sections.append(f'<img alt="{title}" src="data:image/png;base64,{b64}">')
        for _, label, target, x, y, w, h in builder.links[key]:
            esc_lbl = html.escape(f"{label} -> {target}", quote=True)
            sections.append(
                f'<a href="#{target}" title="{esc_lbl}" aria-label="{esc_lbl}" '
                f'style="left:{x/W*100:.3f}%;top:{y/H*100:.3f}%;width:{w/W*100:.3f}%;height:{h/H*100:.3f}%"></a>'
            )
        sections.append("</section>")

    nav_pills = "".join(
        f'<button onclick="go(\'{k}\')">{html.escape(k[:2] + " " + builder.frame_titles[k])}</button>'
        for k in builder.ids
    )
    doc_html = f"""<!doctype html>
<html lang="th">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>LexiQuest-Thesis · Master UI Revision 2 Prototype</title>
<style>
*{{box-sizing:border-box;font-family:'Noto Sans Thai',system-ui,sans-serif}}
body{{margin:0;background:#E2E6F0;color:#1D2238;min-height:100vh;display:flex;flex-direction:column;align-items:center;padding:18px;gap:14px}}
header{{max-width:980px;width:100%;background:#fff;border:1px solid #E4E7F2;border-radius:18px;padding:12px 16px;display:flex;flex-wrap:wrap;gap:6px;align-items:center}}
header strong{{margin-right:8px;color:#5046E5}}
header button{{border:1px solid #E4E7F2;background:#F5F6FA;color:#1D2238;border-radius:10px;padding:5px 10px;font-size:12px;cursor:pointer}}
header button:hover{{background:#EEF0FF;color:#5046E5;border-color:#5046E5}}
main{{width:390px;max-width:100%;background:#F5F6FA;border-radius:42px;overflow:hidden;box-shadow:0 24px 60px rgba(29,34,56,0.18);border:7px solid #1D2238;position:relative}}
section{{position:relative;aspect-ratio:390/844}}
img{{width:100%;height:100%;display:block}}
a{{position:absolute;border-radius:14px;transition:background .15s}}
a:hover{{background:rgba(80,70,229,0.12);outline:1.5px dashed rgba(80,70,229,0.55)}}
</style>
</head>
<body>
<header><strong>LexiQuest-Thesis · Master UI Revision 2 (18 Screens):</strong>{nav_pills}</header>
<main>{''.join(sections)}</main>
<script>
const stack = ['01_login'];
function render(id) {{
  const el = document.getElementById(id) || document.getElementById('01_login');
  document.querySelectorAll('section').forEach(s => s.hidden = true);
  el.hidden = false;
  document.title = el.dataset.title + ' · LexiQuest-Thesis';
}}
function go(target) {{
  if (target === '@back') {{
    if (stack.length > 1) stack.pop();
    render(stack[stack.length - 1]);
    return;
  }}
  if (stack[stack.length - 1] !== target) stack.push(target);
  render(target);
}}
document.addEventListener('click', e => {{
  const a = e.target.closest('a');
  if (!a) return;
  e.preventDefault();
  go(a.getAttribute('href').slice(1));
}});
const init = location.hash.slice(1) || '01_login';
stack[0] = init;
render(init);
</script>
</body>
</html>"""
    out_html.write_text(doc_html, encoding="utf-8")


def main() -> None:
    builder = ThesisFigCraftBuilder()
    builder.build_all()
    total_links = builder.validate_graph()

    OUT.mkdir(parents=True, exist_ok=True)
    frames_dir = OUT / "frames"
    if frames_dir.exists():
        shutil.rmtree(frames_dir)
    frames_dir.mkdir(parents=True)

    with tempfile.TemporaryDirectory(prefix="lq-thesis-fc-") as td:
        tmp = Path(td)
        json_src = tmp / "source.json"
        native_fc = OUT / "LexiQuest-Thesis.figcraft"
        roundtrip = tmp / "roundtrip.json"

        json_src.write_text(json.dumps(builder.to_document(), ensure_ascii=False, indent=2), encoding="utf-8")
        run_cli("convert", json_src, native_fc)
        run_cli("convert", native_fc, roundtrip)
        info_out = run_cli("info", native_fc)
        run_cli("export", native_fc, "--format", "png", "-o", frames_dir)

    boards = build_showcase_boards(builder, frames_dir, OUT)
    proto_html = OUT / "LexiQuest-Thesis-Prototype.html"
    build_interactive_html(builder, frames_dir, proto_html)

    print("=== FIGCRAFT MASTER UI REV-2 BUILD SUCCESS ===")
    print(info_out.strip())
    print(f"Frames: {len(builder.ids)} | Verified Links: {total_links} | HTML: {proto_html.name}")


if __name__ == "__main__":
    main()
