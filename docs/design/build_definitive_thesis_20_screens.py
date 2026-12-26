#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LexiQuest-Thesis · Definitive 20-Screen Modern iOS 18 Widget-First Master Blueprint
Visual Direction: "Porcelain Lumina + iOS 18 Bento Depth"
Rich multi-stop aurora gradients, glowing ambient depth, minimal geometric mascot ("Lexi"),
tactile 3D controls, frosted glassmorphism, and full 2569 SA Architecture (UC-01..UC-14).
Strictly scoped to the 5 Core Thesis Modules & 4-Tab Navigation (หมวดหมู่ · เรียนรู้ · ร้านค้า · ตั้งค่า).
"""
from __future__ import annotations

import base64
import html
import re
import shutil
import subprocess
import tempfile
import xml.sax.saxutils as saxutils
from pathlib import Path

from PIL import Image

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[1]
FONT_PATH = ROOT / "assets" / "fonts" / "NotoSansThai-Variable.ttf"
CLI = shutil.which("figcraft-cli") or r"C:\Program Files\ArtCraft\FigCraft\figcraft-cli.exe"

BOARD_W = 1940
BOARD_H = 4780
XS = [73, 540, 1007, 1474]
YS = [150, 1070, 1990, 2910, 3830]


class LuminaBoard:
    def __init__(self, width: int = BOARD_W, height: int = BOARD_H) -> None:
        self.width = width
        self.height = height
        self.elements: list[str] = []
        self.defs: list[str] = []
        self._init_defs()

    def _init_defs(self) -> None:
        font_b64 = base64.b64encode(FONT_PATH.read_bytes()).decode("ascii")
        self.defs.append(f"""
        <style>
            @font-face {{
                font-family: 'NotoSansThai';
                src: url('data:font/ttf;base64,{font_b64}') format('truetype');
                font-weight: 100 900;
                font-style: normal;
            }}
        </style>
        <filter id="card_shadow" x="-10%" y="-10%" width="120%" height="124%">
            <feDropShadow dx="0" dy="4" stdDeviation="8" flood-color="#1E1B4B" flood-opacity="0.07"/>
        </filter>
        <filter id="glow_shadow" x="-12%" y="-12%" width="124%" height="130%">
            <feDropShadow dx="0" dy="8" stdDeviation="14" flood-color="#3B43C8" flood-opacity="0.22"/>
        </filter>
        <filter id="phone_chassis_shadow" x="-6%" y="-3%" width="112%" height="108%">
            <feDropShadow dx="0" dy="14" stdDeviation="18" flood-color="#1E1B4B" flood-opacity="0.12"/>
        </filter>
        <filter id="dock_shadow" x="-8%" y="-25%" width="116%" height="160%">
            <feDropShadow dx="0" dy="6" stdDeviation="12" flood-color="#1E1B4B" flood-opacity="0.13"/>
        </filter>
        <linearGradient id="aurora_hero" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#3B43C8"/>
            <stop offset="52%" stop-color="#272D8F"/>
            <stop offset="100%" stop-color="#1A1E61"/>
        </linearGradient>
        <linearGradient id="golden_grad" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#FF7A2F"/>
            <stop offset="55%" stop-color="#F59E0B"/>
            <stop offset="100%" stop-color="#FBBF24"/>
        </linearGradient>
        <linearGradient id="violet_grad" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#7C3AED"/>
            <stop offset="100%" stop-color="#4F46E5"/>
        </linearGradient>
        <linearGradient id="teal_grad" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#0D9488"/>
            <stop offset="55%" stop-color="#0E8176"/>
            <stop offset="100%" stop-color="#065F46"/>
        </linearGradient>
        <linearGradient id="coral_grad" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#F43F5E"/>
            <stop offset="100%" stop-color="#E11D48"/>
        </linearGradient>
        <linearGradient id="nebula_dark" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#141833"/>
            <stop offset="58%" stop-color="#1E1B4B"/>
            <stop offset="100%" stop-color="#2E1065"/>
        </linearGradient>
        <linearGradient id="ambient_top" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#E8ECFF"/>
            <stop offset="55%" stop-color="#F5F2FF"/>
            <stop offset="100%" stop-color="#FBFBFE"/>
        </linearGradient>
        <linearGradient id="wp_sunset" x1="0%" y1="0%" x2="40%" y2="100%">
            <stop offset="0%" stop-color="#FDBA74"/>
            <stop offset="48%" stop-color="#FBCFE8"/>
            <stop offset="100%" stop-color="#DDD6FE"/>
        </linearGradient>
        <linearGradient id="wp_cyber" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#0F172A"/>
            <stop offset="52%" stop-color="#312E81"/>
            <stop offset="100%" stop-color="#0D9488"/>
        </linearGradient>
        <linearGradient id="wp_sakura" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#FCE7F3"/>
            <stop offset="52%" stop-color="#EDE9FE"/>
            <stop offset="100%" stop-color="#E0F2FE"/>
        </linearGradient>
        <linearGradient id="wp_starlight" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#1E1B4B"/>
            <stop offset="55%" stop-color="#4338CA"/>
            <stop offset="100%" stop-color="#B45309"/>
        </linearGradient>
        <linearGradient id="ring_indigo" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#818CF8"/>
            <stop offset="100%" stop-color="#34D399"/>
        </linearGradient>
        <linearGradient id="bar_cyan" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#38BDF8"/>
            <stop offset="100%" stop-color="#4F46E5"/>
        </linearGradient>
        <linearGradient id="bar_gold" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#FBBF24"/>
            <stop offset="100%" stop-color="#F97316"/>
        </linearGradient>
        <linearGradient id="bar_mint" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#2DD4BF"/>
            <stop offset="100%" stop-color="#059669"/>
        </linearGradient>
        """)

    def rect(self, x: float, y: float, w: float, h: float, fill: str, radius: float = 0,
             stroke: str = "none", stroke_w: float = 1, opacity: float = 1.0,
             filter_id: str = "none", stroke_dash: str = "none", transform: str = "") -> None:
        filt = f' filter="url(#{filter_id})"' if filter_id != "none" else ""
        dash = f' stroke-dasharray="{stroke_dash}"' if stroke_dash != "none" else ""
        op = f' opacity="{opacity}"' if opacity < 1.0 else ""
        tr = f' transform="{transform}"' if transform else ""
        self.elements.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" ry="{radius}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{stroke_w}"{dash}{op}{filt}{tr}/>'
        )

    def circle(self, cx: float, cy: float, r: float, fill: str, stroke: str = "none",
               stroke_w: float = 1, stroke_dash: str = "none", opacity: float = 1.0,
               transform: str = "") -> None:
        dash = f' stroke-dasharray="{stroke_dash}"' if stroke_dash != "none" else ""
        op = f' opacity="{opacity}"' if opacity < 1.0 else ""
        tr = f' transform="{transform}"' if transform else ""
        self.elements.append(
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{stroke}" '
            f'stroke-width="{stroke_w}"{dash}{op}{tr}/>'
        )

    def ellipse(self, cx: float, cy: float, rx: float, ry: float, fill: str,
                opacity: float = 1.0, transform: str = "") -> None:
        op = f' opacity="{opacity}"' if opacity < 1.0 else ""
        tr = f' transform="{transform}"' if transform else ""
        self.elements.append(
            f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}"{op}{tr}/>'
        )

    def path(self, d: str, fill: str = "none", stroke: str = "none", stroke_w: float = 1,
             stroke_linecap: str = "round", stroke_linejoin: str = "round",
             stroke_dash: str = "none", opacity: float = 1.0) -> None:
        dash = f' stroke-dasharray="{stroke_dash}"' if stroke_dash != "none" else ""
        op = f' opacity="{opacity}"' if opacity < 1.0 else ""
        self.elements.append(
            f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{stroke_w}" '
            f'stroke-linecap="{stroke_linecap}" stroke-linejoin="{stroke_linejoin}"{dash}{op}/>'
        )

    def group_open(self, transform: str = "", opacity: float = 1.0) -> None:
        tr = f' transform="{transform}"' if transform else ""
        op = f' opacity="{opacity}"' if opacity < 1.0 else ""
        self.elements.append(f"<g{tr}{op}>")

    def group_close(self) -> None:
        self.elements.append("</g>")

    def text(self, x: float, y: float, content: str, size: float = 13, color: str = "#1F2441",
             weight: int = 400, anchor: str = "start", letter_spacing: float = 0, opacity: float = 1.0) -> None:
        safe_c = saxutils.escape(str(content))
        ls = f' letter-spacing="{letter_spacing}px"' if letter_spacing != 0 else ""
        op = f' opacity="{opacity}"' if opacity < 1.0 else ""
        self.elements.append(
            f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" '
            f'text-anchor="{anchor}" font-family="\'NotoSansThai\', -apple-system, BlinkMacSystemFont, \'Segoe UI\', sans-serif"{ls}{op}>{safe_c}</text>'
        )

    def clip_open(self, cid: str, x: float, y: float, w: float, h: float, r: float) -> None:
        self.defs.append(
            f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" ry="{r}"/></clipPath>'
        )
        self.elements.append(f'<g clip-path="url(#{cid})">')

    def clip_close(self) -> None:
        self.elements.append("</g>")

    def to_svg(self) -> str:
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.width} {self.height}" '
            f'width="{self.width}" height="{self.height}">\n'
            f'<defs>{"".join(self.defs)}</defs>\n'
            f'<rect width="{self.width}" height="{self.height}" fill="#EEF0F9"/>\n'
            f'{"".join(self.elements)}\n</svg>'
        )


def normalize_svg_for_figcraft(svg_text: str) -> str:
    """Strip embedded <style> font-face and convert rgba(...) fills/strokes to hex + opacity."""
    cleaned = re.sub(r"<style>.*?</style>", "", svg_text, flags=re.DOTALL)

    def _replace_attr(match: re.Match[str]) -> str:
        attr, r, g, b, a = match.group(1), int(match.group(2)), int(match.group(3)), int(match.group(4)), float(match.group(5))
        hex_col = f"#{r:02X}{g:02X}{b:02X}"
        op_attr = "fill-opacity" if attr == "fill" else "stroke-opacity"
        return f'{attr}="{hex_col}" {op_attr}="{a:.3f}"'

    cleaned = re.sub(
        r'(fill|stroke)="rgba\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*([0-9.]+)\s*\)"',
        _replace_attr,
        cleaned,
    )
    return cleaned


def draw_lexi_mascot(b: LuminaBoard, cx: float, cy: float, scale: float = 1.0, mood: str = "happy") -> None:
    """Minimal geometric owl/spirit companion ('Lexi') with 4 emotional states."""
    b.group_open(transform=f"translate({cx} {cy}) scale({scale})")
    # Soft ambient aura ring
    aura = {"happy": "#C7D2FE", "cheering": "#FDE68A", "encouraging": "#FBCFE8", "proud": "#A7F3D0"}.get(mood, "#C7D2FE")
    b.circle(0, 2, 30, aura, opacity=0.38)
    # Ear tufts
    b.path("M-20 -12 L-16 -27 L-5 -19 Z", fill="#4F46E5")
    b.path("M20 -12 L16 -27 L5 -19 Z", fill="#4F46E5")
    # Rounded body
    b.ellipse(0, 2, 23, 22, "url(#violet_grad)")
    # Subtle belly highlight
    b.ellipse(0, 12, 13, 10, "#EEF2FF", opacity=0.88)
    # Face visor
    b.ellipse(0, -2, 16, 10, "#FFFFFF", opacity=0.95)
    # Eyes per mood
    if mood == "cheering":
        b.path("M-10 -2 Q-6 -7 -2 -2", stroke="#1E1B4B", stroke_w=2.4)
        b.path("M2 -2 Q6 -7 10 -2", stroke="#1E1B4B", stroke_w=2.4)
    elif mood == "proud":
        b.circle(-6, -2, 3.0, "#1E1B4B")
        b.circle(6, -2, 3.0, "#1E1B4B")
        b.circle(-5, -3.2, 1.0, "#FFFFFF")
        b.circle(7, -3.2, 1.0, "#FFFFFF")
        # Tiny golden crown
        b.path("M-9 -22 L-6 -30 L0 -25 L6 -30 L9 -22 Z", fill="#FBBF24", stroke="#D97706", stroke_w=0.8)
    else:
        b.circle(-6, -2, 3.2, "#1E1B4B")
        b.circle(6, -2, 3.2, "#1E1B4B")
        b.circle(-4.8, -3.4, 1.1, "#FFFFFF")
        b.circle(7.2, -3.4, 1.1, "#FFFFFF")
    # Beak
    b.path("M-3.5 3 L0 7.5 L3.5 3 Z", fill="#F59E0B")
    # Cheeks
    b.ellipse(-12, 2, 3.2, 1.8, "#F472B6", opacity=0.6)
    b.ellipse(12, 2, 3.2, 1.8, "#F472B6", opacity=0.6)
    # Tiny sparkle for cheerful/proud moods
    if mood in ("happy", "cheering", "proud"):
        b.path("M22 -21 L23.5 -16 L28.5 -14.5 L23.5 -13 L22 -8 L20.5 -13 L15.5 -14.5 L20.5 -16 Z", fill="#FBBF24")
    b.group_close()


class PhoneScreen:
    def __init__(self, board: LuminaBoard, x: float, y: float, sid: str, code: str, badge: str, pillar: str,
                 ambient: bool = True) -> None:
        self.b = board
        self.x = x
        self.y = y
        self.w = 393
        self.h = 852
        self.sid = sid
        self.bg = "#FBFBFE"
        self.surface = "#FFFFFF"
        self.container = "#F1F3FA"
        self.ink = "#1A1E3B"
        self.muted = "#5A627A"
        self.border = "#DFE3F0"
        self.primary = "#3B43C8"
        self.violet = "#6D28D9"
        self.teal = "#0D9488"
        self.amber = "#D97706"
        self.coral = "#E11D48"

        self._draw_shell(code, badge, pillar, ambient)

    def _draw_shell(self, code: str, badge: str, pillar: str, ambient: bool) -> None:
        self.b.rect(self.x, self.y - 34, 96, 22, "url(#violet_grad)", 6)
        self.b.text(self.x + 48, self.y - 19, code, 10.2, "#FFFFFF", 800, anchor="middle")

        self.b.rect(self.x + 102, self.y - 34, 140, 22, "#E0E7FF", 6, stroke="#C7D2FE", stroke_w=1)
        self.b.text(self.x + 172, self.y - 19, badge, 9.8, self.primary, 700, anchor="middle")

        self.b.rect(self.x + 248, self.y - 34, 145, 22, "#FEF3C7", 6, stroke="#FDE68A", stroke_w=1)
        self.b.text(self.x + 320.5, self.y - 19, pillar, 9.4, "#B45309", 700, anchor="middle")

        self.b.rect(self.x - 4, self.y - 4, self.w + 8, self.h + 8, "#CBD2E3", 48, filter_id="phone_chassis_shadow")
        self.b.rect(self.x, self.y, self.w, self.h, self.bg, 44, stroke="#C6CEE0", stroke_w=2)

        if ambient:
            self.b.clip_open(f"amb_{self.sid}", self.x + 1, self.y + 1, self.w - 2, self.h - 2, 43)
            self.b.rect(self.x, self.y, self.w, 250, "url(#ambient_top)")
            self.b.circle(self.x + 340, self.y + 52, 110, "#C7D2FE", opacity=0.22)
            self.b.circle(self.x + 40, self.y + 92, 90, "#FBCFE8", opacity=0.20)
            self.b.clip_close()

    def draw_status_bar(self, dark_text: bool = True) -> None:
        fg = self.ink if dark_text else "#FFFFFF"
        self.b.text(self.x + 36, self.y + 25, "09:41", 12.8, fg, 700, anchor="middle")
        self.b.rect(self.x + 136, self.y + 11, 120, 26, "#090C14", 13)
        self.b.circle(self.x + 238, self.y + 24, 4.5, "#1E293B")
        for i in range(4):
            bh = 4 + i * 2.5
            self.b.rect(self.x + 316 + i * 4, self.y + 26 - bh, 2.5, bh, fg, 1)
        self.b.path(f"M{self.x+338} {self.y+24} A6 6 0 0 1 {self.x+348} {self.y+24}", stroke=fg, stroke_w=2)
        self.b.rect(self.x + 355, self.y + 16, 22, 11, "none", 3, stroke=fg, stroke_w=1.5)
        self.b.rect(self.x + 357, self.y + 18, 15, 7, fg, 1.5)
        self.b.rect(self.x + 377, self.y + 19, 2, 5, fg, 1)
        self.b.rect(self.x + 126, self.y + 838, 140, 4.5, "#94A3B8" if dark_text else "rgba(255,255,255,0.55)", 2.2)

    def draw_floating_dock(self, active_tab: int = 1) -> None:
        """Sleek iOS 18 Floating Translucent 4-Tab Pill Dock (หมวดหมู่ · เรียนรู้ · ร้านค้า · ตั้งค่า)."""
        ny = self.y + self.h - 76
        self.b.rect(self.x + 18, ny, self.w - 36, 58, "rgba(255,255,255,0.92)", 29,
                    stroke="#FFFFFF", stroke_w=1.5, filter_id="dock_shadow")
        tabs = ["หมวดหมู่", "เรียนรู้", "ร้านค้า", "ตั้งค่า"]
        dw = self.w - 36
        tw = dw / len(tabs)
        for idx, lbl in enumerate(tabs):
            tx = self.x + 18 + idx * tw + tw / 2
            is_act = idx == active_tab
            col = self.primary if is_act else self.muted
            if is_act:
                self.b.rect(tx - 33, ny + 6, 66, 46, "#EEF2FF", 23, stroke="#C7D2FE", stroke_w=1)
            if idx == 0:
                self.b.rect(tx - 8.5, ny + 14, 7.5, 12, "none", 2, stroke=col, stroke_w=1.8)
                self.b.rect(tx + 1, ny + 14, 7.5, 12, "none", 2, stroke=col, stroke_w=1.8)
            elif idx == 1:
                self.b.path(f"M{tx-9.5} {ny+20} L{tx} {ny+14} L{tx+9.5} {ny+20} L{tx} {ny+26} Z",
                            fill=col if is_act else "none", stroke=col, stroke_w=1.8)
                self.b.path(f"M{tx-5.5} {ny+23} L{tx-5.5} {ny+26.5} Q{tx} {ny+29} {tx+5.5} {ny+26.5} L{tx+5.5} {ny+23}",
                            stroke=col, stroke_w=1.6)
            elif idx == 2:
                self.b.rect(tx - 7.5, ny + 17, 15, 10.5, "none", 3, stroke=col, stroke_w=1.8)
                self.b.path(f"M{tx-3.8} {ny+17} A3.8 3.8 0 0 1 {tx+3.8} {ny+17}", stroke=col, stroke_w=1.8)
            else:
                self.b.circle(tx, ny + 17, 3.8, "none", stroke=col, stroke_w=1.8)
                self.b.path(f"M{tx-7.5} {ny+27.5} A7.5 6.5 0 0 1 {tx+7.5} {ny+27.5}", stroke=col, stroke_w=1.8)
            self.b.text(tx, ny + 44, lbl, 9.8, col, 800 if is_act else 500, anchor="middle")

    def sub_header(self, title: str, right_pill: str | None = None,
                   right_bg: str = "#EEF2FF", right_fg: str = "#3B43C8",
                   dark: bool = False) -> None:
        bg = "rgba(255,255,255,0.12)" if dark else "rgba(255,255,255,0.88)"
        bd = "rgba(255,255,255,0.22)" if dark else "#FFFFFF"
        fg = "#FFFFFF" if dark else self.ink
        self.b.rect(self.x + 16, self.y + 52, 361, 46, bg, 18, stroke=bd, stroke_w=1.2)
        self.b.circle(self.x + 39, self.y + 75, 14, "rgba(255,255,255,0.16)" if dark else self.container)
        self.b.path(f"M{self.x+42} {self.y+70} L{self.x+36} {self.y+75} L{self.x+42} {self.y+80}", stroke=fg, stroke_w=2)
        self.b.text(self.x + 196.5, self.y + 80, title, 14, fg, 800, anchor="middle")
        if right_pill:
            pw = max(62, len(right_pill) * 6.8 + 20)
            self.b.rect(self.x + 367 - pw, self.y + 62, pw, 26, right_bg, 13)
            self.b.text(self.x + 367 - pw / 2, self.y + 79, right_pill, 10.2, right_fg, 800, anchor="middle")

    def tactile_btn(self, bx: float, by: float, bw: float, bh: float, label: str,
                    fill: str, lip: str, fg: str = "#FFFFFF", size: float = 13.5, radius: float = 16) -> None:
        self.b.rect(bx, by + 4, bw, bh, lip, radius)
        self.b.rect(bx, by, bw, bh, fill, radius)
        self.b.text(bx + bw / 2, by + bh / 2 + 4.8, label, size, fg, 800, anchor="middle")


# ==============================================================================
# ROW 1: AUTH & iOS 18 WIDGET BENTO HOME
# ==============================================================================

def draw_01_login(p: PhoneScreen) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()

    b.rect(x + 48, y + 54, 297, 26, "rgba(255,255,255,0.85)", 13, stroke="#C7D2FE")
    b.text(x + 196.5, y + 71, "✦  FSRS 5-Level · ไร้โฆษณา 100%", 10.2, p.primary, 800, anchor="middle")

    draw_lexi_mascot(b, x + 196.5, y + 144, scale=1.25, mood="happy")
    b.text(x + 196.5, y + 216, "LexiQuest", 30, p.ink, 900, anchor="middle", letter_spacing=-0.5)
    b.text(x + 196.5, y + 239, "จำคำศัพท์ได้นานขึ้น ด้วยระบบแรงจูงใจยุคใหม่", 12, p.muted, 600, anchor="middle")

    b.rect(x + 20, y + 266, 353, 286, "rgba(255,255,255,0.92)", 26, stroke="#FFFFFF", stroke_w=1.5, filter_id="card_shadow")
    b.text(x + 196.5, y + 300, "เข้าสู่ระบบบัญชีผู้เรียน", 16, p.ink, 900, anchor="middle")
    b.text(x + 196.5, y + 320, "ซิงค์คลังคำศัพท์ ระดับความจำ และสตรีคอัตโนมัติ", 11, p.muted, 500, anchor="middle")

    b.text(x + 38, y + 350, "อีเมลผู้ใช้งาน", 11, p.muted, 700)
    b.rect(x + 36, y + 358, 321, 44, p.container, 14, stroke=p.border)
    b.text(x + 50, y + 385, "natapong@kmutnb.ac.th", 12.8, p.ink, 600)

    b.text(x + 38, y + 422, "รหัสผ่าน", 11, p.muted, 700)
    b.rect(x + 36, y + 430, 321, 44, p.container, 14, stroke=p.border)
    b.text(x + 50, y + 457, "••••••••••••", 12.8, p.ink, 600)

    p.tactile_btn(x + 36, y + 490, 321, 46, "เข้าสู่ระบบ  →", "url(#aurora_hero)", "#1A1E61", size=14)

    b.path(f"M{x+46} {y+584} L{x+150} {y+584}", stroke="#CBD5E1", stroke_w=1)
    b.text(x + 196.5, y + 588, "ยังไม่มีบัญชี?", 11, p.muted, 600, anchor="middle")
    b.path(f"M{x+243} {y+584} L{x+347} {y+584}", stroke="#CBD5E1", stroke_w=1)

    b.rect(x + 24, y + 606, 345, 48, "#EEF2FF", 16, stroke="#C7D2FE", stroke_w=1.2)
    b.text(x + 196.5, y + 635, "สมัครสมาชิกใหม่ (2 ขั้นตอนง่าย ๆ)", 13, p.primary, 800, anchor="middle")

    b.text(x + 196.5, y + 682, "ยังไม่ได้ยืนยันอีเมล? ตรวจสอบสถานะที่นี่", 11.5, p.muted, 600, anchor="middle")

    b.clip_open("login_sec", x + 24, y + 712, 345, 92, 20)
    b.rect(x + 24, y + 712, 345, 92, "url(#aurora_hero)", 20, filter_id="glow_shadow")
    b.circle(x + 332, y + 738, 42, "#818CF8", opacity=0.22)
    b.clip_close()
    b.text(x + 42, y + 740, "🔒 ปลอดภัยและทำงานแบบออฟไลน์ได้", 11.5, "#FFFFFF", 800)
    b.text(x + 42, y + 762, "• ทบทวน Golden Time และ FSRS 5 ระดับได้แม้ไม่มีเน็ต", 10.2, "#E0E7FF", 500)
    b.text(x + 42, y + 782, "• ซิงค์ข้อมูลคะแนนวิจัยและรางวัลบนคลาวด์อัตโนมัติ", 10.2, "#A7F3D0", 600)


def draw_02_register(p: PhoneScreen) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("สมัครสมาชิกใหม่", "ขั้นที่ 1/2", "#EEF2FF", p.primary)

    b.rect(x + 24, y + 114, 345, 7, "#E2E8F0", 3.5)
    b.rect(x + 24, y + 114, 172, 7, "url(#violet_grad)", 3.5)

    b.text(x + 24, y + 152, "สร้างบัญชีผู้เรียน", 21, p.ink, 900)
    b.text(x + 24, y + 174, "เริ่มต้นสะสมคลังคำศัพท์ A1 และสตรีคส่วนตัว", 12, p.muted, 500)

    b.rect(x + 20, y + 198, 353, 304, "rgba(255,255,255,0.95)", 24, stroke="#FFFFFF", stroke_w=1.5, filter_id="card_shadow")
    fields = [
        ("อีเมลผู้ใช้งาน", "natapong@kmutnb.ac.th"),
        ("รหัสผ่าน (อย่างน้อย 6 ตัวอักษร)", "••••••••••••"),
        ("ยืนยันรหัสผ่านอีกครั้ง", "••••••••••••"),
    ]
    fy = y + 226
    for lbl, val in fields:
        b.text(x + 38, fy, lbl, 11.2, p.muted, 700)
        b.rect(x + 36, fy + 8, 321, 44, p.container, 13, stroke=p.border)
        b.text(x + 50, fy + 35, val, 12.8, p.ink, 600)
        fy += 74

    b.rect(x + 36, y + 442, 321, 44, "#ECFDF5", 13, stroke="#A7F3D0")
    b.text(x + 50, y + 469, "✓ ส่งลิงก์ยืนยันอัตโนมัติ ป้องกันบัญชีซ้ำซ้อน", 11, "#065F46", 700)

    p.tactile_btn(x + 24, y + 528, 345, 50, "ส่งลิงก์ยืนยันทางอีเมล  →", "url(#violet_grad)", "#4C1D95")

    b.rect(x + 24, y + 596, 345, 46, p.surface, 16, stroke=p.border)
    b.text(x + 196.5, y + 624, "มีบัญชีอยู่แล้ว? กลับไปเข้าสู่ระบบ", 12.8, p.muted, 700, anchor="middle")

    b.rect(x + 24, y + 668, 345, 118, "#EEF2FF", 20, stroke="#C7D2FE")
    draw_lexi_mascot(b, x + 76, y + 728, scale=0.82, mood="happy")
    b.text(x + 124, y + 714, "สวัสดี! เราชื่อ Lexi", 13.5, p.primary, 900)
    b.text(x + 124, y + 736, "จะคอยเตือนช่วง Golden Time", 11, p.ink, 600)
    b.text(x + 124, y + 754, "และฉลองทุกครั้งที่จำคำศัพท์ได้แม่น!", 11, p.muted, 500)


def draw_03_verify_email(p: PhoneScreen) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("ยืนยันอีเมล", "ขั้นที่ 2/2", "#ECFDF5", p.teal)

    b.rect(x + 24, y + 114, 345, 7, "#E2E8F0", 3.5)
    b.rect(x + 24, y + 114, 345, 7, "url(#teal_grad)", 3.5)

    b.rect(x + 20, y + 148, 353, 356, "rgba(255,255,255,0.96)", 26, stroke="#FFFFFF", stroke_w=1.5, filter_id="card_shadow")
    draw_lexi_mascot(b, x + 196.5, y + 226, scale=1.22, mood="cheering")

    b.rect(x + 116, y + 274, 161, 26, "#ECFDF5", 13, stroke="#A7F3D0")
    b.text(x + 196.5, y + 291, "✓  ส่งลิงก์ยืนยันแล้ว", 11, "#065F46", 800, anchor="middle")

    b.text(x + 196.5, y + 332, "เช็กกล่องจดหมายของคุณ", 19, p.ink, 900, anchor="middle")
    b.text(x + 196.5, y + 358, "natapong@kmutnb.ac.th", 13.5, p.primary, 800, anchor="middle")
    b.text(x + 196.5, y + 384, "กดลิงก์ในอีเมลเพื่อปลดล็อก Golden Time", 11.5, p.muted, 500, anchor="middle")
    b.text(x + 196.5, y + 402, "และเริ่มสะสมแต้ม · ดาว · ภารกิจรายวัน", 11.5, p.muted, 500, anchor="middle")

    b.rect(x + 42, y + 426, 309, 52, "#FEF3C7", 14, stroke="#FDE68A")
    b.text(x + 196.5, y + 448, "⏳ สถานะ: รอการกดลิงก์ยืนยัน", 11.5, "#B45309", 800, anchor="middle")
    b.text(x + 196.5, y + 466, "ส่งลิงก์ใหม่ได้อีกใน 00:45 วินาที", 10.2, "#92400E", 600, anchor="middle")

    p.tactile_btn(x + 24, y + 532, 345, 52, "✓  ฉันยืนยันอีเมลแล้ว — ไปต่อ", "url(#teal_grad)", "#065F46")

    b.rect(x + 24, y + 602, 345, 46, p.surface, 16, stroke=p.border)
    b.text(x + 196.5, y + 630, "ส่งอีเมลยืนยันใหม่อีกครั้ง", 12.8, p.primary, 700, anchor="middle")

    b.text(x + 196.5, y + 680, "กลับสู่หน้าเข้าสู่ระบบ", 11.8, p.muted, 600, anchor="middle")


def draw_04_ios_widget_home(p: PhoneScreen) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()

    # Compact Header with Lexi Companion + XP Level
    draw_lexi_mascot(b, x + 42, y + 78, scale=0.66, mood="happy")
    b.text(x + 76, y + 71, "สวัสดี, ณฐพงษ์", 18.5, p.ink, 900)
    b.rect(x + 76, y + 79, 134, 21, "#EEF2FF", 10.5, stroke="#C7D2FE")
    b.text(x + 143, y + 93, "Lv.4 · 420 / 500 XP", 9.8, p.primary, 800, anchor="middle")

    # Right Status Pills (Streak · Points · Stars)
    b.rect(x + 264, y + 56, 113, 24, "#FFF1F2", 12, stroke="#FECDD3")
    b.text(x + 320.5, y + 72, "🔥 สตรีค 5 วัน", 10, p.coral, 800, anchor="middle")
    b.rect(x + 264, y + 84, 54, 21, "#FEF3C7", 10.5)
    b.text(x + 291, y + 98, "⭐ 53", 9.8, "#B45309", 800, anchor="middle")
    b.rect(x + 323, y + 84, 54, 21, "#ECFDF5", 10.5)
    b.text(x + 350, y + 98, "🌟 3", 9.8, p.teal, 800, anchor="middle")

    # 4×2 GOLDEN TIME HERO WIDGET (MochiVocab + Brainscape)
    b.clip_open("gt_hero", x + 16, y + 118, 361, 166, 26)
    b.rect(x + 16, y + 118, 361, 166, "url(#golden_grad)", 26, filter_id="glow_shadow")
    b.circle(x + 340, y + 152, 82, "#FFFFFF", opacity=0.18)
    b.circle(x + 56, y + 278, 74, "#EA580C", opacity=0.22)
    b.clip_close()

    b.rect(x + 32, y + 134, 152, 22, "rgba(255,255,255,0.28)", 11)
    b.text(x + 108, y + 149, "⏰ GOLDEN TIME · แนะนำ", 9.8, "#FFFFFF", 800, anchor="middle")
    b.text(x + 32, y + 186, "7 คำกำลังจะลืม", 24, "#FFFFFF", 900)
    b.text(x + 32, y + 208, "ทบทวนตอนนี้จำแม่นขึ้น 2 เท่า · ใช้เวลา ~2 นาที", 11.2, "#FFF7ED", 600)

    b.rect(x + 32, y + 224, 146, 40, "#FFFFFF", 20)
    b.text(x + 105, y + 249, "ทวนเลยตอนนี้  →", 12.5, "#C2410C", 900, anchor="middle")

    b.rect(x + 286, y + 148, 74, 74, "rgba(255,255,255,0.24)", 20, stroke="rgba(255,255,255,0.45)")
    b.text(x + 323, y + 184, "7", 30, "#FFFFFF", 900, anchor="middle")
    b.text(x + 323, y + 205, "คำรอทวน", 9.8, "#FFF7ED", 700, anchor="middle")

    # 2×2 BENTO ROW: 5-Level SRS Bar Widget + Daily Quest & Streak Shield Widget
    b.rect(x + 16, y + 298, 174, 196, p.surface, 24, stroke=p.border, filter_id="card_shadow")
    b.text(x + 30, y + 322, "ระดับความจำ FSRS", 12, p.ink, 800)
    b.text(x + 30, y + 338, "รวม 48 คำ · แม่น 68%", 9.8, p.muted, 500)
    srs_bars = [("L1", 10, 26, "#94A3B8"), ("L2", 6, 36, "#F43F5E"), ("L3", 10, 56, "#F59E0B"),
                ("L4", 12, 74, "#4F46E5"), ("L5", 10, 62, "#0D9488")]
    bx = x + 31
    for lbl, cnt, bh, col in srs_bars:
        b.text(bx + 11, y + 448 - bh - 5, str(cnt), 9.2, col, 800, anchor="middle")
        b.rect(bx, y + 448 - bh, 22, bh, col, 7)
        b.text(bx + 11, y + 465, lbl, 9.2, p.muted, 700, anchor="middle")
        bx += 30

    b.clip_open("home_quest", x + 203, y + 298, 174, 196, 24)
    b.rect(x + 203, y + 298, 174, 196, "url(#aurora_hero)", 24, filter_id="glow_shadow")
    b.circle(x + 350, y + 326, 48, "#818CF8", opacity=0.24)
    b.clip_close()
    b.text(x + 218, y + 322, "ภารกิจรายวัน", 12, "#FFFFFF", 800)
    b.text(x + 218, y + 338, "ทำครบรับ +25 แต้ม", 9.8, "#C7D2FE", 500)

    b.circle(x + 249, y + 382, 24, "none", stroke="rgba(255,255,255,0.2)", stroke_w=6)
    b.circle(x + 249, y + 382, 24, "none", stroke="url(#ring_indigo)", stroke_w=6,
             stroke_dash="100, 155", transform=f"rotate(-90 {x+249} {y+382})")
    b.text(x + 249, y + 387, "2/3", 12, "#FFFFFF", 900, anchor="middle")
    b.text(x + 284, y + 378, "เหลืออีก 1", 11.2, "#FFFFFF", 800)
    b.text(x + 284, y + 394, "ทวน 5 คำ", 9.8, "#A7F3D0", 700)

    b.rect(x + 218, y + 422, 144, 54, "rgba(255,255,255,0.14)", 14)
    b.path(f"M{x+232} {y+434} L{x+238} {y+436.5} L{x+238} {y+441.5} Q{x+238} {y+446} {x+232} {y+448.5} Q{x+226} {y+446} {x+226} {y+441.5} L{x+226} {y+436.5} Z", fill="#7DD3FC")
    b.text(x + 244, y + 445, "โล่กันสตรีค: 1 ชิ้น", 10, "#FDE68A", 800)
    b.text(x + 230, y + 464, "แตะดูภารกิจ & เหรียญ →", 9.4, "#E0E7FF", 600)

    # 4×1 Quick Mode Row
    b.rect(x + 16, y + 508, 174, 86, "url(#violet_grad)", 22, filter_id="card_shadow")
    b.text(x + 32, y + 538, "🃏  Flashcard เร็ว", 12.8, "#FFFFFF", 900)
    b.text(x + 32, y + 558, "ปัดซ้าย/ขวา · ~1 นาที", 10.2, "#E9D5FF", 600)
    b.text(x + 32, y + 577, "เริ่มปัดการ์ด →", 10, "#FDE68A", 800)

    b.rect(x + 203, y + 508, 174, 86, "url(#teal_grad)", 22, filter_id="card_shadow")
    b.text(x + 219, y + 538, "🎯  ฝึกครบ 4 ทักษะ", 12.8, "#FFFFFF", 900)
    b.text(x + 219, y + 558, "ทาย·พูด·สะกด·ประโยค", 10.2, "#CCFBF1", 600)
    b.text(x + 219, y + 577, "เริ่มรอบฝึก →", 10, "#A7F3D0", 800)

    # Wallpaper & Analytics Strip
    b.rect(x + 16, y + 608, 361, 70, p.surface, 20, stroke=p.border, filter_id="card_shadow")
    b.rect(x + 28, y + 621, 44, 44, "url(#wp_sunset)", 13, stroke="#FFFFFF", stroke_w=1.5)
    b.text(x + 84, y + 640, "วอลเปเปอร์: Sunset Aurora", 12, p.ink, 800)
    b.text(x + 84, y + 659, "แสดงบนหน้า Quiz · ขาดวันหัก -1 แต้ม", 10, p.muted, 500)
    b.rect(x + 288, y + 629, 74, 28, "#EEF2FF", 14)
    b.text(x + 325, y + 647, "สถิติ →", 10.5, p.primary, 800, anchor="middle")

    # Quick Analytics Mini Card
    b.rect(x + 16, y + 690, 361, 68, "#F5F3FF", 18, stroke="#DDD6FE")
    b.text(x + 34, y + 719, "📊 กราฟความจำ 7 วัน: ฝึกต่อเนื่อง 5/7 วัน", 11.5, p.violet, 800)
    b.text(x + 34, y + 739, "WMR จำแม่นแล้ว 68%  ·  SCR จบรอบ 92%  ·  ความแม่น 84%", 10, p.muted, 600)

    p.draw_floating_dock(active_tab=1)


# ==============================================================================
# ROW 2: PERSONALIZED VOCAB STUDIO & WORD DETAIL (UC-05..UC-07)
# ==============================================================================

def draw_05_categories(p: PhoneScreen) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()

    b.rect(x + 16, y + 54, 266, 44, "rgba(255,255,255,0.92)", 22, stroke="#FFFFFF", stroke_w=1.2, filter_id="card_shadow")
    b.text(x + 36, y + 81, "🔍  ค้นหาหมวดหมู่คำศัพท์...", 11.8, p.muted, 500)

    b.rect(x + 290, y + 54, 87, 44, "url(#violet_grad)", 22)
    b.text(x + 333.5, y + 80, "+ เพิ่มหมวด", 11.2, "#FFFFFF", 800, anchor="middle")

    chips = [("ทั้งหมด (6)", True), ("เรียนแล้ว (3)", False), ("สร้างเอง (1)", False)]
    cx = x + 16
    for lbl, sel in chips:
        cw = len(lbl) * 7.2 + 24
        b.rect(cx, y + 110, cw, 30, "url(#aurora_hero)" if sel else p.surface, 15, stroke="none" if sel else p.border)
        b.text(cx + cw / 2, y + 129, lbl, 10.8, "#FFFFFF" if sel else p.ink, 700, anchor="middle")
        cx += cw + 8

    decks = [
        ("การท่องเที่ยว (Travel)", "สนามบิน โรงแรม การเดินทาง A1", "✈️", "#EEF2FF", p.primary, "12 คำ", "รอทวน 3", 9, 12),
        ("อาหาร (Food)", "เมนูอาหาร เครื่องดื่ม รสชาติ", "🍜", "#FEF3C7", "#D97706", "10 คำ", "รอทวน 2", 6, 10),
        ("สัตว์ (Animals)", "สัตว์เลี้ยงและสัตว์ป่าพื้นฐาน", "🐾", "#ECFDF5", p.teal, "10 คำ", "รอทวน 2", 4, 10),
        ("ศัพท์ไอทีของฉัน", "หมวดสร้างเอง · แก้ชื่อ/ลบได้", "💻", "#F3E8FF", p.violet, "6 คำ", "สร้างเอง", 2, 6),
    ]
    dy = y + 154
    for title, desc, icon, ibg, ifg, cnt, badge, done, total in decks:
        b.rect(x + 16, dy, 361, 134, p.surface, 22, stroke=p.border, filter_id="card_shadow")
        b.rect(x + 30, dy + 16, 48, 48, ibg, 15)
        b.text(x + 54, dy + 47, icon, 21, anchor="middle")

        b.text(x + 90, dy + 35, title, 14.2, p.ink, 900)
        b.text(x + 90, dy + 54, desc, 10.6, p.muted, 500)

        b.rect(x + 30, dy + 74, 58, 22, p.container, 8)
        b.text(x + 59, dy + 89, cnt, 10, p.ink, 700, anchor="middle")
        b.rect(x + 94, dy + 74, 70, 22, ibg, 8)
        b.text(x + 129, dy + 89, badge, 10, ifg, 800, anchor="middle")

        # 5-level mini segmented bar
        seg_x = x + 30
        for s_idx, col in enumerate(["#0D9488", "#4F46E5", "#F59E0B", "#F43F5E", "#CBD5E1"]):
            b.rect(seg_x, dy + 108, 30, 6, col, 3)
            seg_x += 34
        b.text(x + 200, dy + 114, f"{done}/{total}", 9.5, p.muted, 700)

        b.rect(x + 236, dy + 94, 54, 28, p.container, 14)
        b.text(x + 263, dy + 112, "แก้ไข", 10.5, p.muted, 700, anchor="middle")
        b.rect(x + 296, dy + 94, 68, 28, ifg, 14)
        b.text(x + 330, dy + 112, "เปิด →", 10.5, "#FFFFFF", 800, anchor="middle")
        dy += 146

    p.draw_floating_dock(active_tab=0)


def draw_06_vocab_list(p: PhoneScreen) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("การท่องเที่ยว (12 คำ)", "เริ่มฝึก →", "#ECFDF5", p.teal)

    b.rect(x + 16, y + 110, 361, 42, "rgba(255,255,255,0.92)", 21, stroke=p.border)
    b.text(x + 36, y + 136, "🔍  ค้นหาคำศัพท์ EN / TH หรือระดับ FSRS...", 11.2, p.muted, 500)

    b.rect(x + 16, y + 164, 174, 38, "url(#aurora_hero)", 14)
    b.text(x + 103, y + 188, "+ เพิ่มคำศัพท์เอง", 11.8, "#FFFFFF", 800, anchor="middle")
    b.rect(x + 203, y + 164, 174, 38, "#F5F3FF", 14, stroke="#DDD6FE")
    b.text(x + 290, y + 188, "✨ ดึงชุดคำ A1 (API)", 11.8, p.violet, 800, anchor="middle")

    pos_colors = {"noun": ("#EEF2FF", p.primary), "verb": ("#ECFDF5", p.teal), "adj": ("#FEF3C7", "#D97706")}
    words = [
        ("airport", "/ˈeə.pɔːt/", "สนามบิน", "noun", 4, "ทวนอีก 6 วัน"),
        ("platform", "/ˈplæt.fɔːm/", "ชานชาลา", "noun", 3, "ทวนอีก 2 วัน"),
        ("ticket", "/ˈtɪk.ɪt/", "ตั๋วโดยสาร", "noun", 5, "จำแม่นถาวร"),
        ("travel", "/ˈtræv.əl/", "เดินทาง", "verb", 2, "Golden Time"),
        ("luggage", "/ˈlʌɡ.ɪdʒ/", "กระเป๋าเดินทาง", "noun", 1, "คำใหม่"),
    ]
    wy = y + 216
    for en, ipa, th, pos, lv, due in words:
        pbg, pfg = pos_colors.get(pos, ("#EEF2FF", p.primary))
        b.rect(x + 16, wy, 361, 108, p.surface, 20, stroke=p.border, filter_id="card_shadow")
        b.text(x + 32, wy + 29, en, 16.5, p.ink, 900)
        b.rect(x + 118, wy + 13, 46, 20, pbg, 8)
        b.text(x + 141, wy + 27, pos, 9.8, pfg, 800, anchor="middle")

        # 5-Dot FSRS Mastery Indicator
        for di in range(5):
            dc = pfg if di < lv else "#E2E8F0"
            b.circle(x + 180 + di * 10, wy + 23, 3.6, dc)
        b.text(x + 232, wy + 27, f"Lv.{lv}", 9.5, pfg, 800)

        b.text(x + 32, wy + 54, f"{th}  ·  {ipa}", 12, p.ink, 600)
        due_col = "#EA580C" if due == "Golden Time" else p.muted
        b.text(x + 32, wy + 79, f"● {due}  ·  แตะดูรายละเอียด", 10.2, due_col, 700 if due == "Golden Time" else 500)

        b.circle(x + 274, wy + 30, 15, "#ECFDF5")
        b.text(x + 274, wy + 35, "🔊", 12, anchor="middle")
        b.rect(x + 298, wy + 18, 66, 26, p.container, 10)
        b.text(x + 331, wy + 35, "แก้ไข", 10.2, p.primary, 700, anchor="middle")
        b.rect(x + 298, wy + 56, 66, 26, "#FFF1F2", 10)
        b.text(x + 331, wy + 73, "ลบ", 10.2, p.coral, 700, anchor="middle")
        wy += 120


def draw_07_word_detail(p: PhoneScreen) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("รายละเอียดคำศัพท์", "Lv.4 ดี", "#EEF2FF", p.primary)

    # Hero Word Card (WordUp + Hanzi Chunking)
    b.clip_open("wd_hero", x + 16, y + 112, 361, 186, 26)
    b.rect(x + 16, y + 112, 361, 186, "url(#aurora_hero)", 26, filter_id="glow_shadow")
    b.circle(x + 340, y + 148, 70, "#818CF8", opacity=0.22)
    b.clip_close()
    b.rect(x + 34, y + 128, 54, 22, "rgba(255,255,255,0.2)", 11)
    b.text(x + 61, y + 143, "noun", 10.5, "#FFFFFF", 800, anchor="middle")
    b.rect(x + 286, y + 128, 74, 22, "rgba(52,211,153,0.25)", 11)
    b.text(x + 323, y + 143, "A1 Travel", 10, "#A7F3D0", 800, anchor="middle")

    b.text(x + 196.5, y + 194, "air · port", 34, "#FFFFFF", 900, anchor="middle")
    b.text(x + 196.5, y + 220, "/ˈeə.pɔːt/  ·  สนามบิน", 14, "#E0E7FF", 700, anchor="middle")

    b.rect(x + 86, y + 242, 102, 34, "rgba(255,255,255,0.18)", 17)
    b.text(x + 137, y + 263, "🔊 เสียง US", 11.2, "#FFFFFF", 800, anchor="middle")
    b.rect(x + 202, y + 242, 102, 34, "rgba(255,255,255,0.18)", 17)
    b.text(x + 253, y + 263, "🔊 เสียง UK", 11.2, "#FFFFFF", 800, anchor="middle")

    # FSRS 5-Level Stability Gauge Card
    b.rect(x + 16, y + 312, 361, 118, p.surface, 22, stroke=p.border, filter_id="card_shadow")
    b.text(x + 34, y + 338, "สถานะความจำ FSRS (ระดับ 4 / 5)", 13, p.ink, 800)
    b.rect(x + 266, y + 322, 94, 24, "#ECFDF5", 12)
    b.text(x + 313, y + 338, "อีก 6 วันทวน", 10.2, p.teal, 800, anchor="middle")

    gx = x + 34
    for lv, col, active in [(1, "#94A3B8", True), (2, "#F43F5E", True), (3, "#F59E0B", True),
                            (4, "#4F46E5", True), (5, "#0D9488", False)]:
        b.rect(gx, y + 356, 58, 12, col if active else "#E2E8F0", 6)
        b.text(gx + 29, y + 385, f"Lv.{lv}", 9.5, col if active else p.muted, 700, anchor="middle")
        gx += 66
    b.text(x + 34, y + 412, "Stability: 6.4 วัน  ·  ตอบถูกต่อเนื่อง 4 ครั้ง  ·  โอกาสจำได้ 94%", 10.2, p.muted, 600)

    # Yomitan Lemma & Word Family Chips
    b.rect(x + 16, y + 444, 361, 92, p.surface, 20, stroke=p.border, filter_id="card_shadow")
    b.text(x + 34, y + 470, "ตระกูลคำศัพท์ & รูปผัน (Lemma / Family)", 12.2, p.ink, 800)
    lx = x + 34
    for wlbl, wbg, wfg in [("airport (n)", "#EEF2FF", p.primary), ("airports (pl)", "#F5F3FF", p.violet),
                           ("airline (n)", "#ECFDF5", p.teal)]:
        b.rect(lx, y + 484, 102, 34, wbg, 12)
        b.text(lx + 51, y + 505, wlbl, 11, wfg, 800, anchor="middle")
        lx += 111

    # A1 Context Example Card
    b.rect(x + 16, y + 550, 361, 108, "#FFFBEB", 20, stroke="#FDE68A")
    b.text(x + 34, y + 576, "💡 ประโยคตัวอย่างระดับ A1 (Context)", 12, "#B45309", 800)
    b.text(x + 34, y + 606, "We arrive at the airport at 8 AM.", 14.5, p.ink, 800)
    b.text(x + 34, y + 630, "พวกเราถึงสนามบินเวลา 8 โมงเช้า", 12, p.muted, 500)

    # Longdo Dict External Button + Practice CTA
    b.rect(x + 16, y + 672, 361, 52, "#EEF2FF", 16, stroke="#C7D2FE")
    b.text(x + 36, y + 703, "📖  เปิดดูคำแปลเพิ่มเติมใน Longdo Dict", 12.5, p.primary, 800)
    b.text(x + 354, y + 704, "↗", 16, p.primary, 800, anchor="middle")

    p.tactile_btn(x + 16, y + 740, 361, 50, "ฝึกคำนี้ทันที (Flashcard / Quiz)  →", "url(#teal_grad)", "#065F46")


def draw_08_add_edit_import(p: PhoneScreen) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("เพิ่ม / ดึงชุดคำศัพท์", "Travel")

    # 2-Segment Mode Switcher
    b.rect(x + 16, y + 110, 361, 44, p.container, 16, stroke=p.border)
    b.rect(x + 20, y + 114, 176, 36, "url(#aurora_hero)", 13)
    b.text(x + 108, y + 136, "เพิ่ม / แก้ไขคำเอง", 11.5, "#FFFFFF", 800, anchor="middle")
    b.text(x + 286, y + 136, "ดึง API (1–50 คำ)", 11.5, p.muted, 700, anchor="middle")

    # Add/Edit Form Card
    b.rect(x + 16, y + 168, 361, 256, p.surface, 22, stroke=p.border, filter_id="card_shadow")
    b.text(x + 34, y + 196, "ข้อมูลคำศัพท์ภาษาอังกฤษ", 11, p.muted, 700)
    b.rect(x + 32, y + 204, 329, 42, p.container, 12, stroke=p.primary, stroke_w=1.5)
    b.text(x + 46, y + 230, "passport", 13.5, p.ink, 800)

    b.text(x + 34, y + 266, "ความหมายภาษาไทย (แปลอัตโนมัติ / แก้เองได้)", 11, p.muted, 700)
    b.rect(x + 32, y + 274, 329, 42, p.container, 12, stroke=p.border)
    b.text(x + 46, y + 300, "หนังสือเดินทาง", 13.5, p.ink, 600)

    b.text(x + 34, y + 336, "ชนิดคำ (POS Color-Coding)", 11, p.muted, 700)
    cx = x + 32
    for lbl, sel, cbg, cfg in [("noun", True, p.primary, "#FFFFFF"), ("verb", False, "#ECFDF5", p.teal),
                                ("adj", False, "#FEF3C7", "#D97706"), ("adv", False, "#F3E8FF", p.violet)]:
        b.rect(cx, y + 346, 76, 32, cbg, 10, stroke=cbg if sel else p.border)
        b.text(cx + 38, y + 366, lbl, 11, cfg, 800, anchor="middle")
        cx += 84
    b.text(x + 34, y + 404, "✓ ตรวจคำซ้ำอัตโนมัติ  ·  รองรับ Offline A1 Template", 10.2, p.teal, 700)

    p.tactile_btn(x + 16, y + 438, 361, 48, "บันทึกคำศัพท์ลงหมวดหมู่  ✓", "url(#violet_grad)", "#4C1D95")

    # Inline Datamuse Quick-Pick Checklist Preview
    b.text(x + 20, y + 518, "✨ แนะนำจาก Datamuse API (ติ๊กเพิ่มพร้อมกันได้)", 12, p.ink, 800)
    b.rect(x + 16, y + 530, 361, 186, p.surface, 20, stroke=p.border, filter_id="card_shadow")
    for idx, (en, th, pos, chk) in enumerate([
        ("luggage", "กระเป๋าเดินทาง", "noun", True),
        ("boarding", "การขึ้นเครื่อง", "noun", True),
        ("flight", "เที่ยวบิน", "noun", False),
    ]):
        iy = y + 544 + idx * 56
        b.rect(x + 30, iy, 333, 46, "#EEF2FF" if chk else p.container, 13, stroke=p.primary if chk else "none")
        b.rect(x + 42, iy + 13, 20, 20, p.primary if chk else "#FFFFFF", 6, stroke=p.primary if chk else p.border)
        if chk:
            b.text(x + 52, iy + 27, "✓", 12, "#FFFFFF", 900, anchor="middle")
        b.text(x + 74, iy + 23, en, 13, p.ink, 800)
        b.text(x + 74, iy + 39, f"{th} · {pos}", 10.2, p.muted, 500)

    # Longdo Dict Helper Strip
    b.rect(x + 16, y + 730, 361, 56, "#EEF2FF", 16, stroke="#C7D2FE")
    b.text(x + 34, y + 754, "📖 เช็กคำอ่าน / ตัวอย่างเพิ่มใน Longdo Dict", 11.8, p.primary, 800)
    b.text(x + 34, y + 773, "timeout 5s + fallback ไป A1 Bank ออฟไลน์อัตโนมัติ", 9.8, p.muted, 500)


# ==============================================================================
# ROW 3: FLASHCARD SWIPE & PRACTICE ENTRY (UC-08, UC-11)
# ==============================================================================

def draw_09_practice_setup(p: PhoneScreen) -> None:
    b, x, y = p.b, p.x, p.y
    b.clip_open("clip_s09", x + 1, y + 1, p.w - 2, p.h - 2, 43)
    b.rect(x, y, p.w, 175, "#1E1B4B", 0, opacity=0.45)
    b.clip_close()
    p.draw_status_bar(dark_text=False)

    b.rect(x + 1, y + 120, p.w - 2, 712, p.surface, 30, stroke="#E0E7FF", filter_id="card_shadow")
    b.rect(x + 170, y + 132, 52, 5, "#CBD5E1", 2.5)
    b.rect(x + 126, y + 838, 140, 4.5, "#94A3B8", 2.2)

    b.text(x + 24, y + 172, "ตั้งค่าก่อนเริ่มฝึกคำศัพท์", 18.5, p.ink, 900)
    b.text(x + 24, y + 194, "เลือกแหล่งคำศัพท์ หมวดหมู่ และรูปแบบการฝึก", 11.2, p.muted, 500)

    b.text(x + 24, y + 228, "1. แหล่งคำศัพท์", 12, p.ink, 800)
    for idx, (ttl, dsc, sel) in enumerate([
        ("คิว Golden Time (FSRS แนะนำ)", "7 คำที่กำลังจะลืม · ประหยัดเวลารอบทวน 30%", True),
        ("คลังคำศัพท์ส่วนตัว / A1", "เลือกหมวดที่ต้องการฝึก (ขั้นต่ำ 5 คำ)", False),
    ]):
        my = y + 240 + idx * 66
        b.rect(x + 24, my, 345, 58, "#FFFBEB" if sel else p.surface, 15,
               stroke="#F59E0B" if sel else p.border, stroke_w=1.6 if sel else 1)
        b.circle(x + 46, my + 29, 8.5, "#F59E0B" if sel else "#FFFFFF", stroke="#F59E0B" if sel else "#CBD5E1", stroke_w=2)
        if sel:
            b.circle(x + 46, my + 29, 3.2, "#FFFFFF")
        b.text(x + 66, my + 25, ttl, 12.6, p.ink, 800)
        b.text(x + 66, my + 43, dsc, 10, "#92400E" if sel else p.muted, 600)

    b.text(x + 24, y + 394, "2. เลือกหมวดหมู่", 12, p.ink, 800)
    for idx, (cname, ccnt, sel) in enumerate([
        ("การท่องเที่ยว (Travel)", "12 คำ · รอทวน 3", True),
        ("อาหาร (Food)", "10 คำ · รอทวน 2", False),
        ("สัตว์ (Animals)", "10 คำ · รอทวน 2", False),
    ]):
        cy = y + 406 + idx * 54
        b.rect(x + 24, cy, 345, 46, "#ECFDF5" if sel else p.surface, 14,
               stroke=p.teal if sel else p.border, stroke_w=1.5 if sel else 1)
        b.text(x + 40, cy + 21, cname, 12.5, p.ink, 800)
        b.text(x + 40, cy + 37, ccnt, 10, p.teal if sel else p.muted, 600)
        if sel:
            b.rect(x + 298, cy + 11, 56, 24, p.teal, 12)
            b.text(x + 326, cy + 27, "เลือกอยู่", 9.8, "#FFFFFF", 800, anchor="middle")

    b.text(x + 24, y + 586, "3. เลือกโหมดการฝึก (ประมาณเวลา)", 12, p.ink, 800)
    b.rect(x + 24, y + 598, 166, 110, "url(#violet_grad)", 20, filter_id="glow_shadow")
    b.text(x + 107, y + 632, "🃏", 24, anchor="middle")
    b.text(x + 107, y + 662, "Flashcard ปัดการ์ด", 12.2, "#FFFFFF", 900, anchor="middle")
    b.text(x + 107, y + 680, "Quizlet Swipe · ~1 นาที", 9.8, "#E9D5FF", 600, anchor="middle")
    b.rect(x + 71, y + 690, 72, 16, "rgba(255,255,255,0.22)", 8)
    b.text(x + 107, y + 701, "กำลังเลือก", 8.5, "#FFFFFF", 800, anchor="middle")

    b.rect(x + 203, y + 598, 166, 110, "#ECFDF5", 20, stroke="#A7F3D0", stroke_w=1.4)
    b.text(x + 286, y + 632, "🎯", 24, anchor="middle")
    b.text(x + 286, y + 662, "ฝึกครบ 4 ทักษะ", 12.2, p.teal, 900, anchor="middle")
    b.text(x + 286, y + 680, "ทาย·พูด·สะกด·ประโยค", 9.6, p.muted, 600, anchor="middle")
    b.text(x + 286, y + 698, "ใช้เวลา ~3 นาที", 9.6, p.teal, 700, anchor="middle")

    p.tactile_btn(x + 24, y + 730, 345, 52, "เริ่มรอบการฝึก (7 คำ · ~1 นาที)  →", "url(#aurora_hero)", "#1A1E61")


def draw_10_flashcard_swipe(p: PhoneScreen) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("Flashcard ปัดการ์ด", "x1.5 🔥", "#FEF3C7", "#C2410C")

    # Progress bar
    b.rect(x + 24, y + 112, 345, 7, "#E2E8F0", 3.5)
    b.rect(x + 24, y + 112, 138, 7, "url(#violet_grad)", 3.5)
    b.text(x + 196.5, y + 138, "ใบที่ 4 / 10  ·  แตะการ์ดเพื่อพลิกดูความหมาย", 11, p.muted, 600, anchor="middle")

    # Swipe direction hints
    b.rect(x + 20, y + 154, 128, 28, "#FFF1F2", 14, stroke="#FECDD3")
    b.text(x + 84, y + 172, "← ปัดซ้าย: ทวนใหม่", 10.2, p.coral, 800, anchor="middle")
    b.rect(x + 245, y + 154, 128, 28, "#ECFDF5", 14, stroke="#A7F3D0")
    b.text(x + 309, y + 172, "ปัดขวา: จำได้แล้ว →", 10.2, p.teal, 800, anchor="middle")

    # Back stacked card (depth)
    b.rect(x + 48, y + 208, 297, 360, "#E0E7FF", 30, transform=f"rotate(-4 {x+196.5} {y+388})")
    # Middle stacked card
    b.rect(x + 38, y + 204, 317, 368, "#F5F3FF", 30, stroke="#DDD6FE", transform=f"rotate(-1.8 {x+196.5} {y+388})")

    # Front Tilted Swiping Card (Emerald right-swipe feedback!)
    b.group_open(transform=f"rotate(2.2 {x+196.5} {y+388})")
    b.rect(x + 30, y + 200, 333, 382, p.surface, 30, stroke="#10B981", stroke_w=2.8, filter_id="glow_shadow")
    b.rect(x + 30, y + 200, 333, 14, "url(#teal_grad)", 6)

    b.rect(x + 196, y + 228, 146, 28, "#ECFDF5", 14, stroke="#A7F3D0")
    b.text(x + 269, y + 246, "✓ จำได้แล้ว +10 XP", 10.5, p.teal, 900, anchor="middle")

    b.rect(x + 48, y + 228, 56, 26, "#EEF2FF", 13)
    b.text(x + 76, y + 245, "noun", 10.5, p.primary, 800, anchor="middle")

    b.text(x + 196.5, y + 324, "Map", 44, p.ink, 900, anchor="middle")
    b.text(x + 196.5, y + 356, "/mæp/", 14, p.muted, 600, anchor="middle")

    b.path(f"M{x+74} {y+384} L{x+319} {y+384}", stroke="#E2E8F0", stroke_w=1.2)
    b.text(x + 196.5, y + 422, "แผนที่", 24, p.teal, 900, anchor="middle")
    b.text(x + 196.5, y + 454, "“ I use a map to travel. ”", 13, p.ink, 700, anchor="middle")
    b.text(x + 196.5, y + 476, "ฉันใช้แผนที่สำหรับการเดินทาง", 11.2, p.muted, 500, anchor="middle")

    b.rect(x + 126, y + 506, 141, 36, "#EEF2FF", 18)
    b.text(x + 196.5, y + 528, "🔊  ฟังเสียงออกเสียง", 11.5, p.primary, 800, anchor="middle")
    b.group_close()

    # 4 Compact FSRS Rating Pills (Optional power-user tap)
    b.text(x + 196.5, y + 632, "หรือแตะประเมินระดับความจำ FSRS เอง", 10.8, p.muted, 600, anchor="middle")
    rx = x + 18
    for lbl, sub, rbg, rfg, rbd in [
        ("ลืม", "10 น.", "#FFF1F2", p.coral, "#FECDD3"),
        ("ยาก", "1 วัน", "#FEF3C7", "#D97706", "#FDE68A"),
        ("พอได้", "4 วัน", "#ECFDF5", p.teal, "#A7F3D0"),
        ("ง่าย", "10 วัน", "#EEF2FF", p.primary, "#C7D2FE"),
    ]:
        b.rect(rx, y + 648, 84, 54, rbg, 16, stroke=rbd, stroke_w=1.3)
        b.text(rx + 42, y + 672, lbl, 13, rfg, 900, anchor="middle")
        b.text(rx + 42, y + 690, sub, 9.8, p.muted, 600, anchor="middle")
        rx += 91

    p.tactile_btn(x + 20, y + 724, 353, 50, "สลับไปโหมดฝึกครบ 4 ทักษะ  →", "url(#aurora_hero)", "#1A1E61")


def draw_11_quiz_wallpaper(p: PhoneScreen) -> None:
    b, x, y = p.b, p.x, p.y

    b.clip_open("clip_s11", x + 1, y + 1, p.w - 2, p.h - 2, 43)
    b.rect(x, y, p.w, p.h, "url(#wp_sunset)")
    b.circle(x + 318, y + 128, 70, "#FFF7ED", opacity=0.72)
    b.circle(x + 42, y + 648, 220, "#F472B6", opacity=0.28)
    b.circle(x + 345, y + 740, 230, "#7C3AED", opacity=0.30)
    b.clip_close()

    p.draw_status_bar()
    b.rect(x + 16, y + 52, 361, 44, "rgba(255,255,255,0.88)", 18, stroke="#FFFFFF", stroke_w=1.4)
    b.text(x + 34, y + 79, "‹ ออก", 12, p.ink, 700)
    b.text(x + 196.5, y + 79, "ขั้น 1/4 · 1 / 10", 12.8, p.primary, 800, anchor="middle")
    b.rect(x + 292, y + 62, 72, 24, "#FEF3C7", 12)
    b.text(x + 328, y + 78, "x1.5 🔥", 10.2, "#C2410C", 800, anchor="middle")

    b.rect(x + 24, y + 106, 345, 6, "rgba(255,255,255,0.65)", 3)
    b.rect(x + 24, y + 106, 78, 6, p.teal, 3)

    b.rect(x + 16, y + 124, 361, 146, "rgba(255,255,255,0.92)", 24, stroke="#FFFFFF", stroke_w=1.6, filter_id="card_shadow")
    b.rect(x + 164, y + 140, 65, 22, "#EEF2FF", 11)
    b.text(x + 196.5, y + 155, "noun", 10.5, p.primary, 800, anchor="middle")
    b.text(x + 196.5, y + 206, "Map", 34, p.ink, 900, anchor="middle")
    b.rect(x + 124, y + 224, 145, 28, p.container, 14)
    b.text(x + 196.5, y + 242, "🔊 ฟังเสียงออกเสียง", 11, p.primary, 700, anchor="middle")

    oy = y + 286
    for lbl, right in [("01  หนังสือเดินทาง", False), ("02  แผนที่", True), ("03  จุดหมายปลายทาง", False), ("04  กระเป๋าเดินทาง", False)]:
        b.rect(x + 16, oy, 361, 50, "#ECFDF5" if right else "rgba(255,255,255,0.90)", 15,
               stroke=p.teal if right else "#FFFFFF", stroke_w=2 if right else 1.2)
        b.text(x + 34, oy + 30, lbl, 13.2, p.teal if right else p.ink, 800 if right else 600)
        if right:
            b.rect(x + 286, oy + 13, 76, 24, p.teal, 12)
            b.text(x + 324, oy + 29, "✓ ถูกต้อง", 10.2, "#FFFFFF", 800, anchor="middle")
        oy += 60

    b.rect(x + 16, y + 542, 361, 248, "rgba(255,255,255,0.96)", 26, stroke="#A7F3D0", stroke_w=1.6, filter_id="card_shadow")
    b.rect(x + 34, y + 558, 122, 24, "#ECFDF5", 12)
    b.text(x + 95, y + 574, "✓ ตอบถูกต้องแล้ว", 10.5, p.teal, 800, anchor="middle")
    b.text(x + 34, y + 604, "Map = แผนที่ (noun)", 14.5, p.ink, 900)

    b.rect(x + 34, y + 616, 156, 48, "#ECFDF5", 12, stroke="#A7F3D0")
    b.text(x + 46, y + 634, "คำตอบที่คุณเลือก", 9.4, p.muted, 600)
    b.text(x + 46, y + 653, "แผนที่ ✓", 12.5, p.teal, 800)

    b.rect(x + 202, y + 616, 156, 48, "#F5F3FF", 12, stroke="#DDD6FE")
    b.text(x + 214, y + 634, "รางวัล (Combo x1.5)", 9.4, p.muted, 600)
    b.text(x + 214, y + 653, "+1 แต้ม · +15 XP", 12, p.violet, 800)

    b.rect(x + 34, y + 672, 324, 34, "#FEF3C7", 10, stroke="#FDE68A")
    b.text(x + 46, y + 693, "💡 Ex: I use a map to travel. (ใช้คู่กับคำว่า a)", 10.8, "#92400E", 700)

    p.tactile_btn(x + 34, y + 716, 325, 48, "ไปฝึกพูดออกเสียงคำนี้  →", "url(#teal_grad)", "#065F46")


def draw_12_speak_practice(p: PhoneScreen) -> None:
    b, x, y = p.b, p.x, p.y
    # Full Dark Nebula Acoustic Stage!
    b.clip_open("clip_s12", x + 1, y + 1, p.w - 2, p.h - 2, 43)
    b.rect(x, y, p.w, p.h, "url(#nebula_dark)")
    b.circle(x + 340, y + 160, 140, "#4F46E5", opacity=0.25)
    b.circle(x + 56, y + 520, 150, "#0D9488", opacity=0.20)
    b.clip_close()

    p.draw_status_bar(dark_text=False)
    p.sub_header("ฝึกออกเสียงคำศัพท์", "ขั้น 2/4", "rgba(56,189,248,0.2)", "#7DD3FC", dark=True)

    b.text(x + 196.5, y + 146, "ออกเสียงคำศัพท์ภาษาอังกฤษนี้", 11.8, "#C7D2FE", 600, anchor="middle")
    b.text(x + 196.5, y + 198, "Map", 44, "#FFFFFF", 900, anchor="middle")
    b.text(x + 196.5, y + 228, "/mæp/  ·  แผนที่ (noun)", 13.5, "#6EE7B7", 700, anchor="middle")

    # Vibrant multi-color acoustic waveform
    bars = [14, 26, 44, 22, 38, 56, 34, 20, 48, 30, 18, 40, 26, 14, 24]
    bx = x + 106
    for idx, bh in enumerate(bars):
        col = "#38BDF8" if idx < 5 else ("#A78BFA" if idx < 10 else "#34D399")
        b.rect(bx + idx * 12, y + 286 - bh / 2, 5.5, bh, col, 2.8)

    # Frosted Result Card
    b.rect(x + 16, y + 344, 361, 212, "rgba(255,255,255,0.10)", 24, stroke="rgba(255,255,255,0.20)", stroke_w=1.4)
    b.text(x + 196.5, y + 372, "ผลการตรวจจับเสียงพูด (Speech-to-Text)", 12.5, "#E0E7FF", 700, anchor="middle")

    b.circle(x + 196.5, y + 422, 32, "rgba(52,211,153,0.22)")
    b.circle(x + 196.5, y + 422, 22, "#10B981")
    b.text(x + 196.5, y + 429, "✓", 18, "#FFFFFF", 900, anchor="middle")

    b.text(x + 196.5, y + 476, "ได้ยินคำว่า “ map ” · ออกเสียงชัดเจน!", 13.5, "#6EE7B7", 800, anchor="middle")

    # ELSA Phoneme Accuracy Chips
    px = x + 66.5
    for lbl, cw, bg, fg in [
        ("M ✓", 46, "rgba(16,185,129,0.24)", "#A7F3D0"),
        ("a ✓", 46, "rgba(16,185,129,0.24)", "#A7F3D0"),
        ("p ✓", 46, "rgba(16,185,129,0.24)", "#A7F3D0"),
        ("96% ชัดเจน", 96, "rgba(129,140,248,0.28)", "#E0E7FF"),
    ]:
        b.rect(px, y + 494, cw, 28, bg, 14, stroke=fg, stroke_w=0.9)
        b.text(px + cw / 2, y + 512, lbl, 10.5, fg, 800, anchor="middle")
        px += cw + 8

    b.text(x + 196.5, y + 542, "แตะปุ่มด้านล่างเพื่อฝึกพูดซ้ำ หรือไปต่อเกมเรียงตัวอักษร", 10.2, "#94A3B8", 500, anchor="middle")

    b.rect(x + 20, y + 584, 353, 46, "rgba(255,255,255,0.12)", 16, stroke="rgba(255,255,255,0.22)")
    b.text(x + 196.5, y + 612, "🔊  ฟังเสียงต้นฉบับอีกครั้ง (TTS)", 12.8, "#E0E7FF", 800, anchor="middle")

    p.tactile_btn(x + 20, y + 648, 353, 52, "🎙️  ไปต่อเกมเรียงตัวอักษร  →", "url(#violet_grad)", "#4C1D95")

    b.rect(x + 20, y + 718, 353, 42, "none", 14, stroke="rgba(255,255,255,0.22)")
    b.text(x + 196.5, y + 743, "ข้ามขั้นตอนนี้ชั่วคราว (ไม่สะดวกใช้ไมค์)", 11.5, "#CBD5E1", 600, anchor="middle")


# ==============================================================================
# ROW 4: ACTIVE RECALL, LETTER-DIFF & RETENTION ANALYTICS
# ==============================================================================

def draw_13_word_scramble_diff(p: PhoneScreen) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("เกมเรียงตัวอักษร", "ขั้น 3/4", "#FEF3C7", "#D97706")

    b.rect(x + 24, y + 112, 345, 7, "#E2E8F0", 3.5)
    b.rect(x + 24, y + 112, 258, 7, "url(#violet_grad)", 3.5)

    b.rect(x + 16, y + 136, 361, 108, p.surface, 22, stroke=p.border, filter_id="card_shadow")
    b.text(x + 196.5, y + 166, "เรียงตัวอักษรให้ตรงกับความหมาย", 11.8, p.muted, 600, anchor="middle")
    b.text(x + 196.5, y + 202, "“ แผนที่ ”", 24, p.ink, 900, anchor="middle")
    b.text(x + 196.5, y + 228, "noun · 3 ตัวอักษร · Bokseub Letter-Diff Feedback", 10.6, p.primary, 700, anchor="middle")

    b.text(x + 196.5, y + 278, "คำตอบที่ตรวจแล้ว (ไฮไลต์เฉพาะตัวที่ผิด)", 11.5, p.muted, 700, anchor="middle")
    # Bokseub Letter-Diff Keycaps: M (correct teal), p (wrong spot coral), a (swapped amber)
    for idx, (ch, mark, top, lip, badge_c) in enumerate([
        ("M", "✓", "#0D9488", "#065F46", "#ECFDF5"),
        ("p", "⇄", "#E11D48", "#9F1239", "#FFF1F2"),
        ("a", "⇄", "#F59E0B", "#B45309", "#FEF3C7"),
    ]):
        sx = x + 76 + idx * 84
        b.rect(sx, y + 296 + 4, 72, 72, lip, 18)
        b.rect(sx, y + 296, 72, 72, top, 18)
        b.text(sx + 36, y + 344, ch, 29, "#FFFFFF", 900, anchor="middle")
        b.circle(sx + 60, y + 308, 10, badge_c)
        b.text(sx + 60, y + 312, mark, 10.5, top, 900, anchor="middle")

    # Granular Diff Feedback Banner
    b.rect(x + 20, y + 392, 353, 58, "#FFF1F2", 16, stroke="#FECDD3")
    b.text(x + 196.5, y + 416, "⇄  เกือบถูกแล้ว! ตัว “p” และ “a” สลับตำแหน่งกัน", 11.8, p.coral, 800, anchor="middle")
    b.text(x + 196.5, y + 436, "แตะสลับเพื่อแก้ให้เป็น “ M - a - p ” แล้วตรวจอีกครั้ง", 10.4, "#9F1239", 500, anchor="middle")

    b.text(x + 196.5, y + 480, "ตัวอักษรที่สุ่มไว้ (แตะเพื่อสลับ)", 11.2, p.muted, 600, anchor="middle")
    for idx, ch in enumerate(["a", "M", "p"]):
        sx = x + 76 + idx * 84
        b.rect(sx, y + 498 + 3, 72, 66, "#CBD5E1", 18)
        b.rect(sx, y + 498, 72, 66, p.surface, 18, stroke=p.border)
        b.text(sx + 36, y + 540, ch, 24, p.ink, 800, anchor="middle")

    p.tactile_btn(x + 20, y + 604, 353, 52, "สลับเป็น M-a-p และตรวจคำตอบ  →", "url(#violet_grad)", "#4C1D95")

    b.rect(x + 20, y + 674, 353, 46, p.surface, 16, stroke=p.border)
    b.text(x + 196.5, y + 702, "เริ่มเรียงตัวอักษรใหม่", 12.8, p.muted, 700, anchor="middle")


def draw_14_sentence_builder(p: PhoneScreen) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("เรียงประโยคบริบท", "ขั้น 4/4", "#ECFDF5", p.teal)

    b.rect(x + 24, y + 112, 345, 7, "#E2E8F0", 3.5)
    b.rect(x + 24, y + 112, 345, 7, "url(#teal_grad)", 3.5)

    b.rect(x + 16, y + 134, 361, 102, p.surface, 22, stroke=p.border, filter_id="card_shadow")
    b.text(x + 34, y + 162, "ความหมายประโยคเป้าหมาย:", 10.8, p.muted, 700)
    b.text(x + 34, y + 191, "“ ฉันใช้แผนที่สำหรับการเดินทาง ”", 16.5, p.ink, 900)
    b.text(x + 34, y + 217, "✓ Offline A1 Sentence Engine · ทำงานได้ 100%", 10.4, p.teal, 700)

    b.rect(x + 16, y + 250, 361, 148, "#F8FAFC", 22, stroke=p.border)
    b.text(x + 34, y + 278, "ประโยคที่เรียง (สีแยกตามชนิดคำ POS):", 11.2, p.muted, 700)

    pos_chip = {
        "noun": ("#EEF2FF", p.primary, "#C7D2FE"),
        "verb": ("#ECFDF5", p.teal, "#A7F3D0"),
        "fn": ("#F1F5F9", "#475569", "#CBD5E1"),
    }
    px, py = x + 34, y + 296
    for w_txt, ww, kind in [("I", 44, "fn"), ("use", 58, "verb"), ("a", 40, "fn"),
                             ("map", 62, "noun"), ("to", 44, "fn"), ("travel", 72, "verb")]:
        if px + ww > x + 356:
            px = x + 34
            py += 46
        cbg, cfg, clip = pos_chip[kind]
        b.rect(px, py + 3, ww, 36, clip, 11)
        b.rect(px, py, ww, 36, cbg, 11, stroke=cfg, stroke_w=1.3)
        b.text(px + ww / 2, py + 23, w_txt, 13, cfg, 800, anchor="middle")
        px += ww + 8

    b.text(x + 20, y + 432, "คลังคำศัพท์ที่เหลือ (แตะเพื่อเพิ่มลงประโยค):", 11.5, p.ink, 700)
    bx = x + 20
    for w_txt, ww in [("map", 62), ("travel", 72), ("use", 58), ("I", 44), ("to", 44)]:
        b.rect(bx, y + 448 + 3, ww, 38, "#CBD5E1", 11)
        b.rect(bx, y + 448, ww, 38, p.surface, 11, stroke=p.border)
        b.text(bx + ww / 2, y + 472, w_txt, 13, p.muted, 700, anchor="middle")
        bx += ww + 8

    b.rect(x + 16, y + 516, 361, 68, "#FEF3C7", 16, stroke="#FDE68A")
    b.text(x + 34, y + 542, "💡 โครงสร้าง A1: Subject + Verb + Object", 11.5, "#92400E", 800)
    b.text(x + 34, y + 564, "● น้ำเงิน = คำนาม (noun)  ·  ● เขียว = คำกริยา (verb)", 10.4, "#78350F", 700)

    p.tactile_btn(x + 20, y + 612, 353, 52, "ตรวจสอบความถูกต้องของประโยค  →", "url(#teal_grad)", "#065F46")

    b.rect(x + 20, y + 682, 353, 46, p.surface, 16, stroke=p.border)
    b.text(x + 196.5, y + 710, "ล้างประโยคเพื่อเรียงใหม่", 12.8, p.muted, 700, anchor="middle")


def draw_15_score_share_card(p: PhoneScreen) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("ผลลัพธ์ & การ์ดแชร์", "รอบที่ 15", "#ECFDF5", p.teal)

    # 9:16 SHAREABLE ACHIEVEMENT CARD PREVIEW (Thesis 5.3)
    b.clip_open("share_card", x + 36, y + 114, 321, 514, 30)
    b.rect(x + 36, y + 114, 321, 514, "url(#aurora_hero)", 30, filter_id="glow_shadow")
    b.circle(x + 320, y + 160, 100, "#7C3AED", opacity=0.35)
    b.circle(x + 70, y + 560, 120, "#0D9488", opacity=0.32)
    b.clip_close()

    b.rect(x + 122, y + 138, 149, 24, "rgba(255,255,255,0.18)", 12)
    b.text(x + 196.5, y + 154, "✦ LEXIQUEST ACHIEVEMENT", 9, "#E0E7FF", 800, anchor="middle")

    draw_lexi_mascot(b, x + 196.5, y + 216, scale=1.18, mood="proud")

    b.text(x + 196.5, y + 280, "ยอดเยี่ยมมาก! จบรอบฝึก", 19, "#FFFFFF", 900, anchor="middle")
    b.text(x + 196.5, y + 302, "หมวด: การท่องเที่ยว (Travel)", 11.2, "#C7D2FE", 500, anchor="middle")

    # Accuracy Ring inside Share Card
    cx, cy = x + 196.5, y + 382
    b.circle(cx, cy, 56, "none", stroke="rgba(255,255,255,0.18)", stroke_w=11)
    b.circle(cx, cy, 56, "none", stroke="url(#ring_indigo)", stroke_w=11,
             stroke_dash="281, 360", transform=f"rotate(-90 {cx} {cy})")
    b.text(cx, cy + 5, "8/10", 26, "#FFFFFF", 900, anchor="middle")
    b.text(cx, cy + 25, "แม่นยำ 80%", 10.5, "#A7F3D0", 700, anchor="middle")

    # 3 Highlight Pills
    b.rect(x + 56, y + 464, 88, 52, "rgba(255,255,255,0.14)", 14)
    b.text(x + 100, y + 487, "+120 XP", 13.5, "#FDE68A", 900, anchor="middle")
    b.text(x + 100, y + 505, "Combo x1.5", 9, "#E0E7FF", 600, anchor="middle")

    b.rect(x + 152, y + 464, 88, 52, "rgba(255,255,255,0.14)", 14)
    b.text(x + 196, y + 487, "🔥 5 วัน", 13.5, "#FFFFFF", 900, anchor="middle")
    b.text(x + 196, y + 505, "สตรีคต่อเนื่อง", 9, "#E0E7FF", 600, anchor="middle")

    b.rect(x + 248, y + 464, 88, 52, "rgba(255,255,255,0.14)", 14)
    b.text(x + 292, y + 487, "+3 คำ", 13.5, "#6EE7B7", 900, anchor="middle")
    b.text(x + 292, y + 505, "จำได้แล้ว!", 9, "#E0E7FF", 600, anchor="middle")

    b.rect(x + 56, y + 536, 280, 40, "rgba(16,185,129,0.22)", 14, stroke="#6EE7B7", stroke_w=0.8)
    b.text(x + 196, y + 560, "🎉 รับเพิ่ม +8 แต้ม  ·  Lv.4 (420/500 XP)", 11, "#FFFFFF", 800, anchor="middle")

    b.text(x + 196.5, y + 606, "@natapong  ·  LexiQuest-Thesis 2569", 9.6, "#C7D2FE", 600, anchor="middle")

    p.tactile_btn(x + 20, y + 650, 353, 52, "📤  แชร์การ์ดความสำเร็จ (9:16)", "url(#violet_grad)", "#4C1D95")

    b.rect(x + 20, y + 718, 353, 46, p.surface, 16, stroke=p.border)
    b.text(x + 196.5, y + 746, "ดูกราฟสถิติความจำและกิจกรรม 7 วัน  →", 12.2, p.primary, 800, anchor="middle")


def draw_16_retention_analytics(p: PhoneScreen) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("วิเคราะห์ความจำ & สถิติ", "7 วันล่าสุด", "#EEF2FF", p.primary)

    # 3 Research KPI Bento Pills
    for idx, (val, lbl, col, bg) in enumerate([
        ("68%", "WMR จำแม่น", p.teal, "#ECFDF5"),
        ("92%", "SCR จบรอบ", p.primary, "#EEF2FF"),
        ("84%", "ความแม่นยำ", "#D97706", "#FEF3C7"),
    ]):
        kx = x + 16 + idx * 124
        b.rect(kx, y + 112, 113, 72, bg, 18, stroke="#FFFFFF", stroke_w=1.2, filter_id="card_shadow")
        b.text(kx + 56.5, y + 148, val, 21, col, 900, anchor="middle")
        b.text(kx + 56.5, y + 169, lbl, 9.8, p.muted, 700, anchor="middle")

    # MochiVocab 5-Level FSRS Bar Chart Card
    b.rect(x + 16, y + 198, 361, 212, p.surface, 24, stroke=p.border, filter_id="card_shadow")
    b.text(x + 34, y + 228, "กราฟระดับความจำ FSRS (5 ระดับ)", 13.5, p.ink, 900)
    b.text(x + 34, y + 247, "กระจายคำศัพท์ทั้งหมด 48 คำตามค่า Stability", 10.4, p.muted, 500)

    bars = [
        ("Lv.1\nใหม่", "10", 48, "#94A3B8"),
        ("Lv.2\nเริ่ม", "6", 34, "#F43F5E"),
        ("Lv.3\nคุ้น", "10", 62, "url(#bar_gold)"),
        ("Lv.4\nดี", "12", 84, "url(#bar_cyan)"),
        ("Lv.5\nแม่น", "10", 72, "url(#bar_mint)"),
    ]
    bx = x + 38
    for lbl, cnt, bh, fill in bars:
        b.text(bx + 23, y + 362 - bh - 7, f"{cnt} คำ", 10.2, p.ink, 800, anchor="middle")
        b.rect(bx, y + 362 - bh, 46, bh, fill, 11)
        lines = lbl.split("\n")
        b.text(bx + 23, y + 380, lines[0], 9.8, p.ink, 700, anchor="middle")
        b.text(bx + 23, y + 394, lines[1], 8.8, p.muted, 500, anchor="middle")
        bx += 66

    # YPT / Forest 7-Day Study Activity Chart
    b.rect(x + 16, y + 424, 361, 200, p.surface, 24, stroke=p.border, filter_id="card_shadow")
    b.text(x + 34, y + 454, "กิจกรรมฝึกคำศัพท์ 7 วันย้อนหลัง", 13.5, p.ink, 900)
    b.text(x + 34, y + 473, "เป้าหมายรายวัน: 10 คำ · เฉลี่ย 14 คำ/วัน", 10.4, p.muted, 500)
    # Dashed target line
    b.path(f"M{x+34} {y+542} L{x+358} {y+542}", stroke="#F59E0B", stroke_w=1.4, stroke_dash="4,4")
    b.rect(x + 300, y + 444, 60, 20, "#FEF3C7", 10, stroke="#FDE68A", stroke_w=0.9)
    b.text(x + 330, y + 457.5, "เป้า 10/วัน", 8.8, "#B45309", 800, anchor="middle")

    days = [("จ", 42, True), ("อ", 68, True), ("พ", 28, False), ("พฤ", 82, True),
            ("ศ", 56, True), ("ส", 90, True), ("อา", 60, True)]
    dx = x + 42
    for dl, dh, met in days:
        b.rect(dx, y + 586 - dh, 28, dh, "url(#violet_grad)" if met else "#CBD5E1", 9)
        b.text(dx + 14, y + 605, dl, 10.5, p.ink if met else p.muted, 700, anchor="middle")
        dx += 46

    # Recent Session Log Strip
    b.rect(x + 16, y + 638, 361, 148, p.surface, 22, stroke=p.border, filter_id="card_shadow")
    b.text(x + 34, y + 664, "ประวัติการฝึกย้อนหลัง (review_logs)", 12.2, p.ink, 800)
    for idx, (cat, sc, rw, col) in enumerate([
        ("การท่องเที่ยว · วันนี้ 11:40", "8/10", "+8 แต้ม", p.teal),
        ("อาหาร · เมื่อวาน 19:15", "10/10", "+10 · +1🌟", "#D97706"),
        ("สัตว์ · 23 ธ.ค. 20:05", "7/10", "+7 แต้ม", p.primary),
    ]):
        ry = y + 678 + idx * 32
        b.text(x + 34, ry + 16, cat, 10.8, p.ink, 600)
        b.text(x + 258, ry + 16, sc, 11.2, p.ink, 900, anchor="end")
        b.text(x + 356, ry + 16, rw, 10.2, col, 800, anchor="end")


# ==============================================================================
# ROW 5: COMPLETE MOTIVATION ENGINE & SETTINGS
# ==============================================================================

def draw_17_quests_badges(p: PhoneScreen) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("ภารกิจ & เหรียญตรา", "Lv.4", "#FEF3C7", "#B45309")

    # Aurora Level Banner with Cheering Lexi
    b.clip_open("lv_banner", x + 16, y + 112, 361, 128, 24)
    b.rect(x + 16, y + 112, 361, 128, "url(#aurora_hero)", 24, filter_id="glow_shadow")
    b.circle(x + 340, y + 140, 62, "#FBBF24", opacity=0.22)
    b.clip_close()
    draw_lexi_mascot(b, x + 70, y + 176, scale=0.92, mood="cheering")
    b.text(x + 122, y + 150, "Lv.4 · Word Explorer", 17.5, "#FFFFFF", 900)
    b.text(x + 122, y + 172, "420 / 500 XP  ·  อีก 80 XP ขึ้น Lv.5!", 11, "#C7D2FE", 600)
    b.rect(x + 122, y + 188, 234, 12, "rgba(255,255,255,0.22)", 6)
    b.rect(x + 122, y + 188, 196, 12, "url(#golden_grad)", 6)
    b.text(x + 122, y + 220, "🏆 เก็บแล้ว 2/4 เหรียญตรา  ·  ภารกิจวันนี้ 2/3", 10, "#A7F3D0", 700)

    # 3 Daily Quests (Solo Motivation)
    b.text(x + 20, y + 266, "ภารกิจรายวัน (Daily Quests)", 13.5, p.ink, 900)
    quests = [
        ("⏰ ทบทวนช่วง Golden Time 5 คำ", "5 / 5 สำเร็จแล้ว!", 1.0, "รับ +15 ⭐", "url(#golden_grad)", "#FFFFFF"),
        ("🎯 ฝึกครบ 4 ทักษะ 1 รอบ", "กำลังดำเนินการ 2 / 3", 0.66, "กำลังทำ", "#EEF2FF", p.primary),
        ("🔥 รักษาความแม่นยำ ≥ 80%", "1 / 1 รับรางวัลแล้ว ✓", 1.0, "รับแล้ว", "#ECFDF5", p.teal),
    ]
    qy = y + 280
    for qtitle, qsub, prog, btn_lbl, bbg, bfg in quests:
        b.rect(x + 16, qy, 361, 82, p.surface, 20, stroke=p.border, filter_id="card_shadow")
        b.text(x + 32, qy + 28, qtitle, 12.6, p.ink, 800)
        b.text(x + 32, qy + 47, qsub, 10.2, p.muted, 500)
        b.rect(x + 32, qy + 57, 212, 8, "#E2E8F0", 4)
        b.rect(x + 32, qy + 57, round(212 * prog), 8, "url(#teal_grad)" if prog == 1.0 else "url(#violet_grad)", 4)
        b.rect(x + 266, qy + 25, 96, 32, bbg, 16)
        b.text(x + 314, qy + 45, btn_lbl, 10.5, bfg, 800, anchor="middle")
        qy += 94

    # 4 Achievement Badges (2×2 Grid)
    b.text(x + 20, y + 584, "เหรียญตราความสำเร็จ (Badges)", 13.5, p.ink, 900)
    badges = [
        ("🔥", "7-Day Fire", "สตรีค 5 / 7 วัน", "#FFF1F2", p.coral, False),
        ("🌟", "Perfect 10", "ปลดล็อกแล้ว ✓", "#FEF3C7", "#D97706", True),
        ("🧠", "50 Mastered", "จำได้ 22 / 50 คำ", "#EEF2FF", p.primary, False),
        ("⏰", "Golden Timer", "ปลดล็อกแล้ว ✓", "#ECFDF5", p.teal, True),
    ]
    for idx, (ico, nm, st, bg, fg, earned) in enumerate(badges):
        br, bc = divmod(idx, 2)
        bx = x + 16 + bc * 187
        by = y + 598 + br * 96
        b.rect(bx, by, 174, 84, p.surface if earned else "#F8FAFC", 18,
               stroke=fg if earned else p.border, stroke_w=1.6 if earned else 1, filter_id="card_shadow")
        b.circle(bx + 36, by + 42, 22, bg)
        b.text(bx + 36, by + 49, ico, 19, anchor="middle", opacity=1.0 if earned else 0.45)
        b.text(bx + 68, by + 37, nm, 12, p.ink if earned else p.muted, 900)
        b.text(bx + 68, by + 56, st, 9.8, fg if earned else p.muted, 700)


def draw_18_motivational_shop(p: PhoneScreen) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()

    b.text(x + 20, y + 74, "ร้านค้ารางวัล & ไอเทม", 20, p.ink, 900)
    # Aurora Wallet Hero
    b.clip_open("wallet", x + 16, y + 88, 361, 66, 20)
    b.rect(x + 16, y + 88, 361, 66, "url(#aurora_hero)", 20, filter_id="glow_shadow")
    b.circle(x + 340, y + 120, 48, "#FBBF24", opacity=0.22)
    b.clip_close()
    b.text(x + 34, y + 118, "⭐ แต้มใช้แลก: 53", 13.5, "#FFFFFF", 900)
    b.text(x + 34, y + 137, "ไม่หักจากคะแนนสะสมวิจัย (128)", 9.6, "#C7D2FE", 500)
    b.rect(x + 218, y + 105, 68, 32, "rgba(255,255,255,0.16)", 16)
    b.text(x + 252, y + 125, "🌟 3", 11.5, "#FDE68A", 800, anchor="middle")
    b.rect(x + 294, y + 105, 68, 32, "rgba(255,255,255,0.16)", 16)
    b.path(f"M{x+320} {y+112} L{x+327} {y+115} L{x+327} {y+121} Q{x+327} {y+126} {x+320} {y+129} Q{x+313} {y+126} {x+313} {y+121} L{x+313} {y+115} Z", fill="#7DD3FC")
    b.text(x + 336, y + 125, "1", 11.5, "#7DD3FC", 800, anchor="middle")

    # Featured Streak Freeze Shield Card
    b.rect(x + 16, y + 168, 361, 78, "#EFF6FF", 20, stroke="#93C5FD", stroke_w=1.4, filter_id="card_shadow")
    b.circle(x + 54, y + 207, 24, "#DBEAFE")
    b.path(f"M{x+54} {y+194} L{x+65} {y+198.5} L{x+65} {y+207} Q{x+65} {y+215} {x+54} {y+220} Q{x+43} {y+215} {x+43} {y+207} L{x+43} {y+198.5} Z", fill="#2563EB")
    b.path(f"M{x+49} {y+207} L{x+53} {y+211} L{x+60} {y+203}", stroke="#FFFFFF", stroke_w=2.4)
    b.text(x + 90, y + 199, "Streak Freeze (โล่กันสตรีคหลุด)", 12.8, "#1E3A8A", 900)
    b.text(x + 90, y + 218, "ป้องกันสตรีครีเซ็ตอัตโนมัติ 1 วัน · มีอยู่ 1 ชิ้น", 10, "#1D4ED8", 600)
    b.rect(x + 286, y + 191, 76, 32, "url(#aurora_hero)", 16)
    b.text(x + 324, y + 211, "25 แต้ม", 10.5, "#FFFFFF", 800, anchor="middle")

    # 2×2 Vibrant Wallpaper Grid
    b.text(x + 20, y + 272, "ธีมวอลเปเปอร์หน้าฝึกคำศัพท์ (แตะเพื่อพรีวิว)", 12, p.ink, 800)
    wps = [
        ("Sunset Aurora", "กำลังใช้งาน ✓", "url(#wp_sunset)", p.teal, "#ECFDF5", True, x + 16, y + 286),
        ("Cyber Midnight", "พรีวิว · 40 แต้ม", "url(#wp_cyber)", p.primary, "#EEF2FF", False, x + 203, y + 286),
        ("Sakura Breeze", "แลกแล้ว · กดใช้", "url(#wp_sakura)", p.violet, "#F5F3FF", False, x + 16, y + 518),
        ("Starlight Gold", "แลกด้วย 3 ดาว 🌟", "url(#wp_starlight)", "#B45309", "#FEF3C7", False, x + 203, y + 518),
    ]
    for name, status, grad, fg, bgp, eq, wx, wy in wps:
        b.rect(wx, wy, 174, 218, p.surface, 22, stroke=p.teal if eq else p.border,
               stroke_w=2.2 if eq else 1, filter_id="card_shadow")
        b.rect(wx + 10, wy + 10, 154, 122, grad, 16)
        b.circle(wx + 132, wy + 40, 18, "#FFFFFF", opacity=0.30)
        b.text(wx + 14, wy + 153, name, 13.2, p.ink, 900)
        b.rect(wx + 12, wy + 170, 150, 34, p.teal if eq else bgp, 12)
        b.text(wx + 87, wy + 191, status, 10.6, "#FFFFFF" if eq else fg, 800, anchor="middle")

    p.draw_floating_dock(active_tab=2)


def draw_19_wallpaper_preview(p: PhoneScreen) -> None:
    b, x, y = p.b, p.x, p.y
    # FULL-BLEED CYBER MIDNIGHT AURORA WALLPAPER LIVE PREVIEW
    b.clip_open("clip_s19", x + 1, y + 1, p.w - 2, p.h - 2, 43)
    b.rect(x, y, p.w, p.h, "url(#wp_cyber)")
    b.circle(x + 330, y + 170, 150, "#7C3AED", opacity=0.35)
    b.circle(x + 50, y + 620, 190, "#2DD4BF", opacity=0.28)
    b.circle(x + 220, y + 80, 70, "#38BDF8", opacity=0.18)
    b.clip_close()

    p.draw_status_bar(dark_text=False)
    p.sub_header("พรีวิว: Cyber Midnight", "40 แต้ม", "rgba(255,255,255,0.2)", "#FDE68A", dark=True)

    b.rect(x + 84, y + 114, 225, 26, "rgba(255,255,255,0.16)", 13)
    b.text(x + 196.5, y + 131, "✨ ตัวอย่างหน้าจอ Quiz เมื่อติดตั้งจริง", 10.2, "#E0E7FF", 700, anchor="middle")

    # Frosted Glass Word Card (demonstrates WCAG AA over dark wallpaper!)
    b.rect(x + 20, y + 166, 353, 190, "rgba(255,255,255,0.92)", 26, stroke="#FFFFFF", stroke_w=1.8, filter_id="glow_shadow")
    b.rect(x + 162, y + 186, 69, 22, "#EEF2FF", 11)
    b.text(x + 196.5, y + 201, "noun", 10.8, p.primary, 800, anchor="middle")
    b.text(x + 196.5, y + 260, "Aurora", 38, p.ink, 900, anchor="middle")
    b.text(x + 196.5, y + 286, "/ɔːˈrɔː.rə/", 13, p.muted, 600, anchor="middle")
    b.rect(x + 124, y + 306, 145, 32, "#EEF2FF", 16)
    b.text(x + 196.5, y + 326, "🔊 ฟังเสียงออกเสียง", 11, p.primary, 800, anchor="middle")

    # Frosted Preview Choice Chips
    for idx, (lbl, right) in enumerate([("01  แสงเหนือ", True), ("02  รุ้งกินน้ำ", False), ("03  พายุหิมะ", False)]):
        cy = y + 380 + idx * 58
        b.rect(x + 20, cy, 353, 48, "#ECFDF5" if right else "rgba(255,255,255,0.88)", 16,
               stroke="#10B981" if right else "#FFFFFF", stroke_w=1.8 if right else 1.2)
        b.text(x + 38, cy + 29, lbl, 13, p.teal if right else p.ink, 800 if right else 600)
        if right:
            b.rect(x + 284, cy + 12, 72, 24, p.teal, 12)
            b.text(x + 320, cy + 28, "✓ ผ่าน AA", 9.8, "#FFFFFF", 800, anchor="middle")

    # Bottom Glass Action Dock
    b.rect(x + 16, y + 636, 361, 166, "rgba(15,23,42,0.72)", 26, stroke="rgba(255,255,255,0.22)", stroke_w=1.2)
    b.text(x + 36, y + 668, "Cyber Midnight Aurora", 15, "#FFFFFF", 900)
    b.text(x + 36, y + 688, "คอนทราสต์ผ่านมาตรฐาน WCAG AA · คงเหลือ 13 แต้มหลังแลก", 10, "#A7F3D0", 600)
    p.tactile_btn(x + 32, y + 706, 329, 46, "✓  แลกและติดตั้งวอลเปเปอร์นี้ (40 แต้ม)", "url(#teal_grad)", "#065F46", size=12.8)
    b.text(x + 196.5, y + 782, "กลับไปยังร้านค้ารางวัล", 12, "#CBD5E1", 600, anchor="middle")


def draw_20_profile_comfort_settings(p: PhoneScreen) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()

    # Profile Card with Lexi Companion Badge
    b.rect(x + 16, y + 54, 361, 178, "rgba(255,255,255,0.95)", 24, stroke="#FFFFFF", stroke_w=1.5, filter_id="card_shadow")
    draw_lexi_mascot(b, x + 196.5, y + 104, scale=0.86, mood="happy")
    b.text(x + 196.5, y + 158, "ณฐพงษ์ มณีรัตน์  (อายุ 21 ปี)", 15.5, p.ink, 900, anchor="middle")
    b.text(x + 196.5, y + 178, "natapong@kmutnb.ac.th · ยืนยันแล้ว ✓", 11, p.teal, 700, anchor="middle")
    b.rect(x + 36, y + 192, 321, 26, "#EEF2FF", 13)
    b.text(x + 196.5, y + 209, "Lv.4 Word Explorer  ·  🔥 สตรีค 5 วัน  ·  โล่ 1 ชิ้น", 10.5, p.primary, 800, anchor="middle")

    # Bento 2×2 Stats
    for val, lbl, col, bg, sx, sy in [
        ("53 แต้ม", "แต้มใช้แลกรางวัล", p.primary, "#EEF2FF", x + 16, y + 246),
        ("3 ดาว", "ดาวพิเศษ (10/10)", "#D97706", "#FEF3C7", x + 203, y + 246),
        ("128 คะแนน", "คะแนนสะสมวิจัย", p.teal, "#ECFDF5", x + 16, y + 328),
        ("68% WMR", "คำที่จำแม่นแล้ว", p.violet, "#F5F3FF", x + 203, y + 328),
    ]:
        b.rect(sx, sy, 174, 70, bg, 18, stroke="#FFFFFF", stroke_w=1.2, filter_id="card_shadow")
        b.text(sx + 16, sy + 30, val, 16, col, 900)
        b.text(sx + 16, sy + 52, lbl, 10.2, p.muted, 600)

    b.text(x + 20, y + 424, "การตั้งค่าและเครื่องมือการเรียนรู้", 12.6, p.ink, 800)
    rows = [
        ("✏️  แก้ไขชื่อ-นามสกุล และอายุ", "อัปเดตข้อมูลโปรไฟล์ส่วนตัว (UC-04)"),
        ("🏆  ภารกิจรายวัน & เหรียญตรา", "2/3 ภารกิจ · 2/4 เหรียญตรา"),
        ("📊  กราฟสถิติความจำ FSRS", "5 ระดับความจำ & กิจกรรม 7 วัน"),
    ]
    ry = y + 436
    for rt, rs in rows:
        b.rect(x + 16, ry, 361, 52, p.surface, 15, stroke=p.border)
        b.text(x + 32, ry + 23, rt, 12.2, p.ink, 800)
        b.text(x + 32, ry + 41, rs, 9.8, p.muted, 500)
        b.text(x + 354, ry + 32, "›", 18, p.muted, 700, anchor="middle")
        ry += 58

    # Promova Comfort Reading Mode Card (Active Showcase Toggle!)
    b.rect(x + 16, y + 610, 361, 56, "#FAF6EE", 16, stroke="#E3DACB", stroke_w=1.4)
    b.text(x + 32, y + 634, "👁️  โหมดอ่านสบายตา (ครีมอุ่น + ตัวใหญ่)", 12, "#2B2620", 800)
    b.text(x + 32, y + 653, "Promova Comfort Mode · ลดแสงจ้าและขยายฟอนต์", 9.6, "#665E53", 500)
    b.rect(x + 318, y + 626, 42, 24, p.teal, 12)
    b.circle(x + 348, y + 638, 9.5, "#FFFFFF")

    b.rect(x + 16, y + 680, 361, 46, "#FFF1F2", 15, stroke="#FECDD3")
    b.text(x + 196.5, y + 708, "ออกจากระบบ", 13, p.coral, 800, anchor="middle")

    p.draw_floating_dock(active_tab=3)


# ==============================================================================
# RENDERING, SLICING & INTERACTIVE HTML PROTOTYPE
# ==============================================================================

def render_svg_to_png_playwright(svg_path: Path, png_path: Path, width: int, height: int) -> None:
    from playwright.sync_api import sync_playwright

    html_content = (
        "<!doctype html><html lang='th'><head><meta charset='utf-8'>"
        "<style>html,body{margin:0;padding:0;line-height:0;overflow:hidden;background:#EEF0F9}"
        "svg{display:block}</style></head>"
        "<body>"
        + svg_path.read_text(encoding="utf-8")
        + "</body></html>"
    )
    tmp_html = svg_path.with_suffix(".render.html")
    tmp_html.write_text(html_content, encoding="utf-8")
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page(viewport={"width": width, "height": height}, device_scale_factor=1)
            page.goto(tmp_html.as_uri(), wait_until="load")
            page.evaluate("document.fonts.ready")
            page.screenshot(path=str(png_path), full_page=False)
            browser.close()
    finally:
        if tmp_html.exists():
            tmp_html.unlink()


def slice_frames_and_build_boards(master_png: Path, out_dir: Path, names: list[str]) -> None:
    frames_dir = out_dir / "frames_20"
    if frames_dir.exists():
        shutil.rmtree(frames_dir)
    frames_dir.mkdir(parents=True)

    board_groups = [
        ("board20_1_auth_widget_home.png", 0),
        ("board20_2_vocab_word_detail.png", 1),
        ("board20_3_flashcard_quiz_speak.png", 2),
        ("board20_4_diff_sentence_analytics.png", 3),
        ("board20_5_motivation_settings.png", 4),
    ]
    with Image.open(master_png) as board:
        for idx, name in enumerate(names):
            r, c = divmod(idx, 4)
            crop = board.crop((XS[c], YS[r], XS[c] + 393, YS[r] + 852))
            crop.save(frames_dir / f"{name}.png", optimize=True)
        for bname, r in board_groups:
            row_crop = board.crop((24, YS[r] - 78, 1916, YS[r] + 862))
            row_crop.save(out_dir / bname, optimize=True)


def build_interactive_html(out_dir: Path, screens_meta: list[tuple[str, str]]) -> Path:
    fw, fh = 393, 852
    nav_tabs = [
        ("แท็บหมวดหมู่", "05_categories", 18, 776, 89, 58),
        ("แท็บเรียนรู้", "04_ios_widget_home", 107, 776, 89, 58),
        ("แท็บร้านค้า", "18_motivational_shop", 196, 776, 89, 58),
        ("แท็บตั้งค่า", "20_profile_comfort_settings", 285, 776, 90, 58),
    ]
    hotspots: dict[str, list[tuple[str, str, int, int, int, int]]] = {
        "01_login": [
            ("เข้าสู่ระบบ", "04_ios_widget_home", 36, 490, 321, 48),
            ("สมัครสมาชิก", "02_register", 24, 606, 345, 48),
            ("ตรวจสถานะอีเมล", "03_verify_email", 60, 668, 273, 28),
        ],
        "02_register": [
            ("ย้อนกลับ", "@back", 16, 52, 48, 46),
            ("ส่งลิงก์ยืนยัน", "03_verify_email", 24, 528, 345, 52),
            ("กลับเข้าสู่ระบบ", "01_login", 24, 596, 345, 46),
        ],
        "03_verify_email": [
            ("ย้อนกลับ", "@back", 16, 52, 48, 46),
            ("ฉันยืนยันแล้ว", "04_ios_widget_home", 24, 532, 345, 54),
            ("กลับเข้าสู่ระบบ", "01_login", 100, 660, 193, 30),
        ],
        "04_ios_widget_home": [
            ("Golden Time ทวนเลย", "09_practice_setup", 32, 224, 146, 42),
            ("ระดับความจำ FSRS", "16_retention_analytics", 16, 298, 174, 196),
            ("ภารกิจรายวัน", "17_quests_badges", 203, 298, 174, 196),
            ("Flashcard เร็ว", "10_flashcard_swipe", 16, 508, 174, 86),
            ("ฝึกครบ 4 ทักษะ", "11_quiz_wallpaper", 203, 508, 174, 86),
            ("สถิติ", "16_retention_analytics", 288, 629, 74, 28),
            *nav_tabs,
        ],
        "05_categories": [
            ("เปิดคำ การท่องเที่ยว", "06_vocab_list", 296, 248, 68, 30),
            ("เปิดคำ อาหาร", "06_vocab_list", 296, 394, 68, 30),
            ("เปิดคำ สัตว์", "06_vocab_list", 296, 540, 68, 30),
            ("เปิดคำ ไอที", "06_vocab_list", 296, 686, 68, 30),
            *nav_tabs,
        ],
        "06_vocab_list": [
            ("ย้อนกลับ", "05_categories", 16, 52, 48, 46),
            ("เริ่มฝึก", "11_quiz_wallpaper", 294, 60, 74, 30),
            ("เพิ่มเอง/ดึง API", "08_add_edit_import", 16, 164, 361, 38),
            ("รายละเอียด airport", "07_word_detail", 16, 216, 240, 108),
            ("แก้ไข airport", "08_add_edit_import", 298, 234, 66, 26),
        ],
        "07_word_detail": [
            ("ย้อนกลับ", "06_vocab_list", 16, 52, 48, 46),
            ("ฝึกคำนี้ทันที", "10_flashcard_swipe", 16, 740, 361, 52),
        ],
        "08_add_edit_import": [
            ("ย้อนกลับ", "06_vocab_list", 16, 52, 48, 46),
            ("บันทึกคำศัพท์", "06_vocab_list", 16, 438, 361, 50),
        ],
        "09_practice_setup": [
            ("ปิดชีต", "04_ios_widget_home", 0, 40, 393, 80),
            ("Flashcard", "10_flashcard_swipe", 24, 598, 166, 110),
            ("4 ทักษะ", "11_quiz_wallpaper", 203, 598, 166, 110),
            ("เริ่มรอบฝึก", "10_flashcard_swipe", 24, 730, 345, 54),
        ],
        "10_flashcard_swipe": [
            ("ย้อนกลับ", "09_practice_setup", 16, 52, 48, 46),
            ("สลับไป 4 ทักษะ", "11_quiz_wallpaper", 20, 724, 353, 52),
        ],
        "11_quiz_wallpaper": [
            ("ออก", "09_practice_setup", 16, 52, 70, 44),
            ("ไปฝึกพูด", "12_speak_practice", 34, 716, 325, 48),
        ],
        "12_speak_practice": [
            ("ย้อนกลับ", "11_quiz_wallpaper", 16, 52, 48, 46),
            ("ไปต่อเรียงตัวอักษร", "13_word_scramble_diff", 20, 648, 353, 54),
            ("ข้าม", "13_word_scramble_diff", 20, 718, 353, 42),
        ],
        "13_word_scramble_diff": [
            ("ย้อนกลับ", "12_speak_practice", 16, 52, 48, 46),
            ("ตรวจคำตอบ", "14_sentence_builder", 20, 604, 353, 54),
        ],
        "14_sentence_builder": [
            ("ย้อนกลับ", "13_word_scramble_diff", 16, 52, 48, 46),
            ("ตรวจประโยค", "15_score_share_card", 20, 612, 353, 54),
        ],
        "15_score_share_card": [
            ("ย้อนกลับ", "04_ios_widget_home", 16, 52, 48, 46),
            ("ดูกราฟสถิติ", "16_retention_analytics", 20, 718, 353, 46),
        ],
        "16_retention_analytics": [
            ("ย้อนกลับ", "04_ios_widget_home", 16, 52, 48, 46),
        ],
        "17_quests_badges": [
            ("ย้อนกลับ", "04_ios_widget_home", 16, 52, 48, 46),
        ],
        "18_motivational_shop": [
            ("พรีวิว Cyber Midnight", "19_wallpaper_preview", 203, 286, 174, 218),
            *nav_tabs,
        ],
        "19_wallpaper_preview": [
            ("ย้อนกลับ", "18_motivational_shop", 16, 52, 48, 46),
            ("ติดตั้งวอลเปเปอร์", "11_quiz_wallpaper", 32, 706, 329, 48),
            ("กลับร้านค้า", "18_motivational_shop", 100, 766, 193, 28),
        ],
        "20_profile_comfort_settings": [
            ("ภารกิจ & เหรียญตรา", "17_quests_badges", 16, 494, 361, 52),
            ("กราฟสถิติความจำ", "16_retention_analytics", 16, 552, 361, 52),
            ("ออกจากระบบ", "01_login", 16, 680, 361, 46),
            *nav_tabs,
        ],
    }

    frames_dir = out_dir / "frames_20"
    sections = []
    for key, label in screens_meta:
        img_b64 = base64.b64encode((frames_dir / f"{key}.png").read_bytes()).decode("ascii")
        esc_title = html.escape(label, quote=True)
        sections.append(f'<section id="{key}" data-title="{esc_title}" hidden>')
        sections.append(f'<img alt="{esc_title}" src="data:image/png;base64,{img_b64}">')
        for h_label, target, hx, hy, hw, hh in hotspots.get(key, []):
            t_esc = html.escape(f"{h_label} → {target}", quote=True)
            sections.append(
                f'<a href="#{target}" title="{t_esc}" aria-label="{t_esc}" '
                f'style="left:{hx/fw*100:.3f}%;top:{hy/fh*100:.3f}%;width:{hw/fw*100:.3f}%;height:{hh/fh*100:.3f}%"></a>'
            )
        sections.append("</section>")

    pills = "".join(
        f'<button onclick="go(\'{k}\')">{html.escape(k[:2] + " " + lbl)}</button>'
        for k, lbl in screens_meta
    )
    proto_html = out_dir / "LexiQuest-Thesis-20-Prototype.html"
    proto_html.write_text(
        f"""<!doctype html>
<html lang="th">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>LexiQuest-Thesis 2569 · 20-Screen Lumina Prototype</title>
<style>
*{{box-sizing:border-box;font-family:'Noto Sans Thai',system-ui,sans-serif}}
body{{margin:0;background:linear-gradient(160deg,#E8ECFF 0%,#F5F2FF 45%,#EEF0F9 100%);color:#1A1E3B;min-height:100vh;display:flex;flex-direction:column;align-items:center;padding:18px;gap:14px}}
header{{max-width:1040px;width:100%;background:rgba(255,255,255,0.88);backdrop-filter:blur(12px);border:1px solid #FFFFFF;border-radius:20px;padding:12px 16px;display:flex;flex-wrap:wrap;gap:6px;align-items:center;box-shadow:0 8px 24px rgba(30,27,75,0.08)}}
header strong{{margin-right:8px;color:#3B43C8}}
header button{{border:1px solid #DFE3F0;background:#FBFBFE;color:#1A1E3B;border-radius:10px;padding:5px 10px;font-size:11.5px;cursor:pointer;font-weight:600}}
header button:hover{{background:#EEF2FF;color:#3B43C8;border-color:#C7D2FE}}
main{{width:393px;max-width:100%;background:#FBFBFE;border-radius:44px;overflow:hidden;box-shadow:0 24px 60px rgba(30,27,75,0.22);border:6px solid #C6CEE0;position:relative}}
section{{position:relative;aspect-ratio:393/852}}
img{{width:100%;height:100%;display:block}}
a{{position:absolute;border-radius:14px;transition:background .15s}}
a:hover{{background:rgba(59,67,200,0.12);outline:1.5px dashed rgba(59,67,200,0.6)}}
</style>
</head>
<body>
<header><strong>LexiQuest-Thesis 2569 · 20 Screens:</strong>{pills}</header>
<main>{''.join(sections)}</main>
<script>
const stack = ['01_login'];
function render(id) {{
  const el = document.getElementById(id) || document.getElementById('01_login');
  document.querySelectorAll('section').forEach(s => s.hidden = true);
  el.hidden = false;
  document.title = el.dataset.title + ' · LexiQuest-Thesis 2569';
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
const init = location.hash.slice(1) || '04_ios_widget_home';
stack[0] = init;
render(init);
</script>
</body>
</html>""",
        encoding="utf-8",
    )
    return proto_html


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    board = LuminaBoard(width=BOARD_W, height=BOARD_H)

    board.text(73, 56, "LEXIQUEST THESIS 2569 · 20-SCREEN MODERN iOS 18 WIDGET-FIRST BLUEPRINT", 26, "#1A1E3B", 900)
    board.text(
        73, 84,
        "Porcelain Lumina + Aurora Depth + Lexi Mascot · ครบทั้ง 5 โมดูลแกนหลัก (UC-01..UC-14): FSRS 5-Level · Golden Time · Flashcard Swipe · Letter-Diff · Quests & Analytics",
        13.8, "#5A627A", 500,
    )

    row_headers = [
        (106, "ROW 1: AUTH, MASCOT & iOS 18 WIDGET BENTO HOME (Golden Time · 5-Level SRS · Daily Quest & Streak Shield)"),
        (1026, "ROW 2: PERSONALIZED VOCAB STUDIO & WORD DETAIL (POS Color-Coding · FSRS 5-Dot · Lemma Family · Longdo Dict)"),
        (1946, "ROW 3: FLASHCARD SWIPE & PRACTICE ENTRY (Setup Sheet · 3D Stacked Swipe Cards · Frosted Quiz · Nebula Speak)"),
        (2866, "ROW 4: ACTIVE RECALL, LETTER-DIFF & ANALYTICS (Bokseub Diff · POS Sentence · 9:16 Share Card · 5-Level & 7-Day Charts)"),
        (3786, "ROW 5: COMPLETE MOTIVATION ENGINE & SETTINGS (Level/Quests/Badges · Streak Freeze Shop · Live Wallpaper Preview · Comfort Mode)"),
    ]
    for ry, rlabel in row_headers:
        board.text(73, ry, rlabel, 13.5, "#3B43C8", 800)

    screens = [
        ("01_login", "เข้าสู่ระบบ", "SCREEN 01", "UC-01 · Auth", "Lumina + Lexi", draw_01_login, True),
        ("02_register", "สมัครสมาชิก", "SCREEN 02", "UC-02 · Auth", "2-Step Flow", draw_02_register, True),
        ("03_verify_email", "ยืนยันอีเมล", "SCREEN 03", "UC-03 · Auth", "Cheering Lexi", draw_03_verify_email, True),
        ("04_ios_widget_home", "Widget Home", "SCREEN 04", "UC-09/12/13", "iOS 18 Bento Hub", draw_04_ios_widget_home, True),
        ("05_categories", "คลังหมวดหมู่", "SCREEN 05", "UC-05/06", "5-Lv Mini Bars", draw_05_categories, True),
        ("06_vocab_list", "รายการคำศัพท์", "SCREEN 06", "UC-07-04", "POS + 5-Dot FSRS", draw_06_vocab_list, True),
        ("07_word_detail", "รายละเอียดคำ", "SCREEN 07", "UC-07 · Detail", "Lemma + Longdo", draw_07_word_detail, True),
        ("08_add_edit_import", "เพิ่ม/ดึง API", "SCREEN 08", "UC-07-01/02", "Add & Datamuse", draw_08_add_edit_import, True),
        ("09_practice_setup", "ตั้งค่าก่อนฝึก", "SCREEN 09", "UC-08/11", "Mode Sheet", draw_09_practice_setup, False),
        ("10_flashcard_swipe", "Flashcard ปัด", "SCREEN 10", "UC-11 · Swipe", "3D Stacked Deck", draw_10_flashcard_swipe, True),
        ("11_quiz_wallpaper", "Quiz วอลเปเปอร์", "SCREEN 11", "UC-08 · Quiz", "Frosted Sunset", draw_11_quiz_wallpaper, False),
        ("12_speak_practice", "ฝึกออกเสียง", "SCREEN 12", "UC-08 · Speak", "Nebula + ELSA", draw_12_speak_practice, False),
        ("13_word_scramble_diff", "เรียงอักษร Diff", "SCREEN 13", "UC-08 · Diff", "Bokseub Keycaps", draw_13_word_scramble_diff, True),
        ("14_sentence_builder", "เรียงประโยค", "SCREEN 14", "UC-08 · POS", "Offline A1 Engine", draw_14_sentence_builder, True),
        ("15_score_share_card", "สรุปผล & แชร์", "SCREEN 15", "UC-14 · Share", "9:16 Result Card", draw_15_score_share_card, True),
        ("16_retention_analytics", "กราฟวิเคราะห์", "SCREEN 16", "UC-12 · Charts", "5-Lv & 7-Day", draw_16_retention_analytics, True),
        ("17_quests_badges", "ภารกิจ/เหรียญ", "SCREEN 17", "UC-13 · ARCS", "Quests & Badges", draw_17_quests_badges, True),
        ("18_motivational_shop", "ร้านค้ารางวัล", "SCREEN 18", "UC-10 · Shop", "Shield + Themes", draw_18_motivational_shop, True),
        ("19_wallpaper_preview", "พรีวิวธีม", "SCREEN 19", "UC-10 · Live", "Cyber Midnight", draw_19_wallpaper_preview, False),
        ("20_profile_comfort_settings", "โปรไฟล์/ตั้งค่า", "SCREEN 20", "UC-04/14", "Comfort Mode", draw_20_profile_comfort_settings, True),
    ]

    for idx, (sid, _, code, badge, pillar, fn, ambient) in enumerate(screens):
        r, c = divmod(idx, 4)
        phone = PhoneScreen(board, XS[c], YS[r], sid, code, badge, pillar, ambient=ambient)
        fn(phone)

    svg_path = OUT / "definitive-thesis-20-screens.svg"
    png_path = OUT / "definitive-thesis-20-screens.png"
    fc_path = OUT / "LexiQuest-Thesis-20.figcraft"

    svg_text = board.to_svg()
    svg_path.write_text(svg_text, encoding="utf-8")

    res = subprocess.run([CLI, "convert", str(svg_path), str(fc_path)], capture_output=True, encoding="utf-8")
    if res.returncode != 0:
        with tempfile.TemporaryDirectory(prefix="lq20-svg-fc-") as td:
            clean_svg = Path(td) / "clean.svg"
            clean_svg.write_text(normalize_svg_for_figcraft(svg_text), encoding="utf-8")
            res2 = subprocess.run([CLI, "convert", str(clean_svg), str(fc_path)], capture_output=True, encoding="utf-8")
            if res2.returncode != 0:
                raise RuntimeError(f"figcraft-cli convert failed:\n1) {res.stderr}\n2) {res2.stderr}")
    info = subprocess.run([CLI, "info", str(fc_path)], capture_output=True, encoding="utf-8").stdout

    render_svg_to_png_playwright(svg_path, png_path, board.width, board.height)
    slice_frames_and_build_boards(png_path, OUT, [s[0] for s in screens])
    proto_html = build_interactive_html(OUT, [(s[0], s[1]) for s in screens])

    print("=== DEFINITIVE 20-SCREEN LUMINA BLUEPRINT SUCCESS ===")
    print(info.strip()[:1200])
    print(f"Master PNG: {png_path} ({png_path.stat().st_size:,} bytes)")
    print(f"Native FigCraft: {fc_path} ({fc_path.stat().st_size:,} bytes)")
    print(f"Interactive Prototype: {proto_html} ({proto_html.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
