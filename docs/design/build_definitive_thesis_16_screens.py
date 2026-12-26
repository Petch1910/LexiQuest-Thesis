#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LexiQuest-Thesis · Definitive 16-Screen Undergraduate Master Blueprint
Built with the exact same studio-grade SVG -> FigCraft -> High-Res PNG architecture
as LexiQuest's 2026 Definitive Masterpiece (393x852 iPhone viewport, 100% Porcelain Light
Material 3 + iOS 18 Tokens), strictly scoped to the B.Sc. Thesis (UC-01..UC-10, Figs 4-1..4-21).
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


class MasterBoard:
    def __init__(self, width: int = 1940, height: int = 3860,
                 title: str = "LEXIQUEST THESIS · DEFINITIVE 16-SCREEN UNDERGRADUATE MASTER BLUEPRINT") -> None:
        self.width = width
        self.height = height
        self.title = title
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
        <filter id="card_shadow" x="-8%" y="-8%" width="116%" height="116%">
            <feDropShadow dx="0" dy="2" stdDeviation="4" flood-color="#1F2441" flood-opacity="0.06"/>
        </filter>
        <filter id="phone_chassis_shadow" x="-5%" y="-3%" width="110%" height="108%">
            <feDropShadow dx="0" dy="12" stdDeviation="16" flood-color="#1F2441" flood-opacity="0.10"/>
        </filter>
        <linearGradient id="hero_mesh" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#3942AD"/>
            <stop offset="100%" stop-color="#252B7A"/>
        </linearGradient>
        <linearGradient id="teal_grad" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#0E8176"/>
            <stop offset="100%" stop-color="#095750"/>
        </linearGradient>
        <linearGradient id="amber_grad" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#D98213"/>
            <stop offset="100%" stop-color="#B26508"/>
        </linearGradient>
        <linearGradient id="ring_blue" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#3942AD"/>
            <stop offset="100%" stop-color="#6366F1"/>
        </linearGradient>
        <linearGradient id="ring_amber" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#D98213"/>
            <stop offset="100%" stop-color="#FBBF24"/>
        </linearGradient>
        <linearGradient id="ring_teal" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#0E8176"/>
            <stop offset="100%" stop-color="#2DD4BF"/>
        </linearGradient>
        <linearGradient id="wp_sunset" x1="0%" y1="0%" x2="30%" y2="100%">
            <stop offset="0%" stop-color="#FFD1B3"/>
            <stop offset="50%" stop-color="#FBE6DB"/>
            <stop offset="100%" stop-color="#E7DAF8"/>
        </linearGradient>
        <linearGradient id="wp_aurora" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#172554"/>
            <stop offset="55%" stop-color="#1E3A8A"/>
            <stop offset="100%" stop-color="#0F766E"/>
        </linearGradient>
        <linearGradient id="wp_mint" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#A7F3D0"/>
            <stop offset="55%" stop-color="#CCFBF1"/>
            <stop offset="100%" stop-color="#E0F2FE"/>
        </linearGradient>
        <linearGradient id="wp_starlight" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#1E1B4B"/>
            <stop offset="60%" stop-color="#312E81"/>
            <stop offset="100%" stop-color="#4338CA"/>
        </linearGradient>
        """)

    def rect(self, x: float, y: float, w: float, h: float, fill: str, radius: float = 0,
             stroke: str = "none", stroke_w: float = 1, opacity: float = 1.0,
             filter_id: str = "none", stroke_dash: str = "none") -> None:
        filt = f' filter="url(#{filter_id})"' if filter_id != "none" else ""
        dash = f' stroke-dasharray="{stroke_dash}"' if stroke_dash != "none" else ""
        op = f' opacity="{opacity}"' if opacity < 1.0 else ""
        self.elements.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" ry="{radius}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{stroke_w}"{dash}{op}{filt}/>'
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

    def path(self, d: str, fill: str = "none", stroke: str = "none", stroke_w: float = 1,
             stroke_linecap: str = "round", stroke_linejoin: str = "round",
             stroke_dash: str = "none", opacity: float = 1.0) -> None:
        dash = f' stroke-dasharray="{stroke_dash}"' if stroke_dash != "none" else ""
        op = f' opacity="{opacity}"' if opacity < 1.0 else ""
        self.elements.append(
            f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{stroke_w}" '
            f'stroke-linecap="{stroke_linecap}" stroke-linejoin="{stroke_linejoin}"{dash}{op}/>'
        )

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
        self.defs.append(f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" ry="{r}"/></clipPath>')
        self.elements.append(f'<g clip-path="url(#{cid})">')

    def clip_close(self) -> None:
        self.elements.append("</g>")

    def to_svg(self) -> str:
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.width} {self.height}" '
            f'width="{self.width}" height="{self.height}">\n'
            f'<defs>{"".join(self.defs)}</defs>\n'
            f'<rect width="{self.width}" height="{self.height}" fill="#F4F5FB"/>\n'
            f'{"".join(self.elements)}\n</svg>'
        )


def normalize_svg_for_figcraft(svg_text: str) -> str:
    """Strip embedded <style> font-face and convert rgba(...) fills/strokes to hex + opacity for figcraft-cli."""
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


class PhoneScreen:
    def __init__(self, board: MasterBoard, x: float, y: float, code: str, badge: str, pillar: str) -> None:
        self.b = board
        self.x = x
        self.y = y
        self.w = 393
        self.h = 852
        self.bg = "#FBFBFE"
        self.surface = "#FFFFFF"
        self.container = "#F0F2F9"
        self.ink = "#1F2441"
        self.muted = "#525B73"
        self.border = "#DADEEB"
        self.primary = "#3942AD"
        self.teal = "#0E8176"
        self.amber = "#D98213"
        self.crimson = "#B3261E"

        self._draw_shell(code, badge, pillar)

    def _draw_shell(self, code: str, badge: str, pillar: str) -> None:
        # Studio Metadata Pills above phone (Exact Definitive Blueprint style!)
        self.b.rect(self.x, self.y - 34, 98, 22, self.primary, 6)
        self.b.text(self.x + 49, self.y - 19, code, 10.5, "#FFFFFF", 700, anchor="middle")

        self.b.rect(self.x + 104, self.y - 34, 138, 22, "#E0E7FF", 6, stroke="#C7D2FE", stroke_w=1)
        self.b.text(self.x + 173, self.y - 19, badge, 10, self.primary, 700, anchor="middle")

        self.b.rect(self.x + 248, self.y - 34, 145, 22, "#FEF3C7", 6, stroke="#FDE68A", stroke_w=1)
        self.b.text(self.x + 320.5, self.y - 19, pillar, 9.5, self.amber, 700, anchor="middle")

        # Phone Chassis & Crisp Porcelain Viewport
        self.b.rect(self.x - 4, self.y - 4, self.w + 8, self.h + 8, "#D2D6E4", 48, filter_id="phone_chassis_shadow")
        self.b.rect(self.x, self.y, self.w, self.h, self.bg, 44, stroke="#CBD2E1", stroke_w=2)

    def draw_status_bar(self, dark_text: bool = True) -> None:
        fg = self.ink if dark_text else "#FFFFFF"
        self.b.text(self.x + 36, self.y + 25, "09:41", 13, fg, 700, anchor="middle")
        self.b.rect(self.x + 136, self.y + 11, 120, 26, "#0A0D14", 13)
        self.b.circle(self.x + 238, self.y + 24, 4.5, "#1E293B")
        for i in range(4):
            bh = 4 + i * 2.5
            self.b.rect(self.x + 316 + i * 4, self.y + 26 - bh, 2.5, bh, fg, 1)
        self.b.path(f"M{self.x+338} {self.y+24} A6 6 0 0 1 {self.x+348} {self.y+24}", stroke=fg, stroke_w=2)
        self.b.rect(self.x + 355, self.y + 16, 22, 11, "none", 3, stroke=fg, stroke_w=1.5)
        self.b.rect(self.x + 357, self.y + 18, 15, 7, fg, 1.5)
        self.b.rect(self.x + 377, self.y + 19, 2, 5, fg, 1)
        self.b.rect(self.x + 126, self.y + 836, 140, 5, "#94A3B8", 2.5)

    def draw_nav_bar(self, active_tab: int = 1) -> None:
        """Exact 4-Tab Undergraduate Navigation Bar matching Thesis Chapter 4 (หมวดหมู่ · เรียนรู้ · ร้านค้า · ตั้งค่า)."""
        ny = self.y + self.h - 78
        self.b.rect(self.x + 1, ny, self.w - 2, 64, self.surface, stroke="#E2E8F0", stroke_w=1)
        tabs = ["หมวดหมู่", "เรียนรู้", "ร้านค้า", "ตั้งค่า"]
        tw = self.w / len(tabs)
        for idx, lbl in enumerate(tabs):
            tx = self.x + idx * tw + tw / 2
            is_act = idx == active_tab
            col = self.primary if is_act else self.muted
            if is_act:
                self.b.rect(tx - 28, ny + 7, 56, 28, "#E0E7FF", 14)
            if idx == 0:  # Book / Categories
                self.b.rect(tx - 9, ny + 14, 8, 13, "none", 2, stroke=col, stroke_w=1.8)
                self.b.rect(tx + 1, ny + 14, 8, 13, "none", 2, stroke=col, stroke_w=1.8)
            elif idx == 1:  # Learn / Cap
                self.b.path(f"M{tx-10} {ny+20} L{tx} {ny+14} L{tx+10} {ny+20} L{tx} {ny+26} Z", fill=col if is_act else "none", stroke=col, stroke_w=1.8)
                self.b.path(f"M{tx-6} {ny+23} L{tx-6} {ny+27} Q{tx} {ny+30} {tx+6} {ny+27} L{tx+6} {ny+23}", stroke=col, stroke_w=1.6)
            elif idx == 2:  # Shop bag
                self.b.rect(tx - 8, ny + 17, 16, 11, "none", 3, stroke=col, stroke_w=1.8)
                self.b.path(f"M{tx-4} {ny+17} A4 4 0 0 1 {tx+4} {ny+17}", stroke=col, stroke_w=1.8)
            else:  # Profile / Settings
                self.b.circle(tx, ny + 17, 4, "none", stroke=col, stroke_w=1.8)
                self.b.path(f"M{tx-8} {ny+28} A8 7 0 0 1 {tx+8} {ny+28}", stroke=col, stroke_w=1.8)
            self.b.text(tx, ny + 50, lbl, 10.5, col, 800 if is_act else 500, anchor="middle")

    def sub_header(self, title: str, right_pill: str | None = None, right_bg: str = "#EEF2FF", right_fg: str = "#3942AD") -> None:
        self.b.rect(self.x + 16, self.y + 52, 361, 46, self.surface, 16, stroke=self.border, stroke_w=1)
        self.b.circle(self.x + 38, self.y + 75, 14, self.container)
        self.b.path(f"M{self.x+41} {self.y+70} L{self.x+35} {self.y+75} L{self.x+41} {self.y+80}", stroke=self.ink, stroke_w=2)
        self.b.text(self.x + 196.5, self.y + 80, title, 14.5, self.ink, 800, anchor="middle")
        if right_pill:
            pw = max(62, len(right_pill) * 7 + 20)
            self.b.rect(self.x + 368 - pw, self.y + 62, pw, 26, right_bg, 13)
            self.b.text(self.x + 368 - pw / 2, self.y + 79, right_pill, 11, right_fg, 800, anchor="middle")

    def tactile_btn(self, bx: float, by: float, bw: float, bh: float, label: str,
                    fill: str, lip: str, fg: str = "#FFFFFF", size: float = 14) -> None:
        self.b.rect(bx, by + 3, bw, bh, lip, 16)
        self.b.rect(bx, by, bw, bh, fill, 16)
        self.b.text(bx + bw / 2, by + bh / 2 + 5, label, size, fg, 800, anchor="middle")


# ==============================================================================
# ROW 1: AUTHENTICATION & ERGONOMIC HOME HUB
# ==============================================================================

def draw_01_login(p: PhoneScreen) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()

    b.rect(x + 28, y + 58, 337, 28, "#ECFDF5", 14, stroke="#A7F3D0")
    b.text(x + 196.5, y + 76, "✓ แอปฝึกคำศัพท์ภาษาอังกฤษ A1 · ไร้โฆษณา 100%", 10.5, "#065F46", 700, anchor="middle")

    b.circle(x + 196.5, y + 150, 44, "#EEF2FF")
    b.circle(x + 196.5, y + 150, 32, p.primary)
    b.text(x + 196.5, y + 158, "LQ", 21, "#FFFFFF", 900, anchor="middle")
    b.text(x + 196.5, y + 224, "LexiQuest", 28, p.ink, 900, anchor="middle", letter_spacing=-0.4)
    b.text(x + 196.5, y + 248, "เรียนรู้และจดจำคำศัพท์ด้วยระบบแรงจูงใจ", 12.5, p.muted, 500, anchor="middle")

    b.rect(x + 20, y + 278, 353, 274, p.surface, 22, stroke=p.border, filter_id="card_shadow")
    b.text(x + 196.5, y + 312, "เข้าสู่ระบบบัญชีของคุณ", 16, p.ink, 800, anchor="middle")
    b.text(x + 196.5, y + 332, "ซิงค์คลังคำศัพท์ แต้มสะสม และวอลเปเปอร์อัตโนมัติ", 11.5, p.muted, 400, anchor="middle")

    b.text(x + 38, y + 362, "อีเมลผู้ใช้งาน", 11, p.muted, 700)
    b.rect(x + 36, y + 370, 321, 44, p.container, 12, stroke=p.border)
    b.text(x + 50, y + 397, "natapong@kmutnb.ac.th", 13, p.ink, 600)

    b.text(x + 38, y + 432, "รหัสผ่าน", 11, p.muted, 700)
    b.rect(x + 36, y + 440, 321, 44, p.container, 12, stroke=p.border)
    b.text(x + 50, y + 467, "••••••••••••", 13, p.ink, 600)

    p.tactile_btn(x + 36, y + 496, 321, 44, "เข้าสู่ระบบ  →", p.primary, "#252B7A", size=14)

    b.path(f"M{x+46} {y+584} L{x+152} {y+584}", stroke="#E2E8F0", stroke_w=1)
    b.text(x + 196.5, y + 588, "ยังไม่มีบัญชี?", 11.5, p.muted, 500, anchor="middle")
    b.path(f"M{x+241} {y+584} L{x+347} {y+584}", stroke="#E2E8F0", stroke_w=1)

    b.rect(x + 24, y + 608, 345, 48, "#EEF2FF", 16, stroke="#C7D2FE")
    b.text(x + 196.5, y + 637, "สมัครสมาชิกใหม่ (สร้างบัญชี)", 13.5, p.primary, 800, anchor="middle")

    b.text(x + 196.5, y + 686, "ยังไม่ได้ยืนยันอีเมล? ตรวจสอบสถานะที่นี่", 12, p.muted, 600, anchor="middle")

    b.rect(x + 24, y + 716, 345, 92, "#F8FAFC", 16, stroke="#E2E8F0")
    b.text(x + 40, y + 742, "🔒 ความปลอดภัยของบัญชีผู้เรียน", 11.5, p.ink, 800)
    b.text(x + 40, y + 764, "• ยืนยันตัวตนผ่านอีเมลทุกบัญชี (Email Verification)", 10.5, p.muted, 400)
    b.text(x + 40, y + 784, "• เก็บประวัติการฝึกและแต้มสะสมบนระบบคลาวด์ปลอดภัย", 10.5, p.teal, 600)


def draw_02_register(p: PhoneScreen) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("สมัครสมาชิกใหม่", "ขั้นที่ 1/2")

    b.rect(x + 24, y + 114, 345, 6, "#E2E8F0", 3)
    b.rect(x + 24, y + 114, 172, 6, p.primary, 3)

    b.text(x + 24, y + 150, "สร้างบัญชีผู้ใช้งาน", 20, p.ink, 900)
    b.text(x + 24, y + 172, "กรอกอีเมลและรหัสผ่านเพื่อรับลิงก์ยืนยันตัวตน", 12, p.muted, 500)

    b.rect(x + 20, y + 196, 353, 304, p.surface, 22, stroke=p.border, filter_id="card_shadow")
    fields = [
        ("อีเมลผู้ใช้งาน", "natapong@kmutnb.ac.th", False),
        ("รหัสผ่าน (อย่างน้อย 6 ตัวอักษร)", "••••••••••••", False),
        ("ยืนยันรหัสผ่านอีกครั้ง", "••••••••••••", False),
    ]
    fy = y + 224
    for lbl, val, ph in fields:
        b.text(x + 38, fy, lbl, 11.5, p.muted, 700)
        b.rect(x + 36, fy + 8, 321, 44, p.container, 12, stroke=p.border)
        b.text(x + 50, fy + 35, val, 13, p.muted if ph else p.ink, 600)
        fy += 74

    b.rect(x + 36, y + 440, 321, 44, "#ECFDF5", 12, stroke="#A7F3D0")
    b.text(x + 50, y + 467, "✓ ส่งลิงก์ยืนยันอัตโนมัติ ป้องกันบัญชีซ้ำซ้อน", 11, "#065F46", 700)

    p.tactile_btn(x + 24, y + 528, 345, 50, "ส่งลิงก์ยืนยันทางอีเมล  →", p.primary, "#252B7A")

    b.rect(x + 24, y + 596, 345, 46, p.surface, 16, stroke=p.border)
    b.text(x + 196.5, y + 624, "มีบัญชีอยู่แล้ว? กลับไปเข้าสู่ระบบ", 13, p.muted, 700, anchor="middle")


def draw_03_verify_email(p: PhoneScreen) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("ยืนยันอีเมล", "ขั้นที่ 2/2", "#ECFDF5", p.teal)

    b.rect(x + 24, y + 114, 345, 6, "#E2E8F0", 3)
    b.rect(x + 24, y + 114, 345, 6, p.teal, 3)

    b.rect(x + 20, y + 150, 353, 332, p.surface, 24, stroke=p.border, filter_id="card_shadow")
    b.circle(x + 196.5, y + 230, 44, "#ECFDF5")
    b.circle(x + 196.5, y + 230, 32, p.teal)
    b.path(f"M{x+184} {y+230} L{x+193} {y+239} L{x+210} {y+220}", stroke="#FFFFFF", stroke_w=3.5)

    b.text(x + 196.5, y + 306, "ส่งลิงก์ยืนยันตัวตนแล้ว", 19, p.ink, 900, anchor="middle")
    b.text(x + 196.5, y + 334, "natapong@kmutnb.ac.th", 14, p.primary, 800, anchor="middle")
    b.text(x + 196.5, y + 362, "กรุณาเปิดกล่องจดหมายและกดลิงก์ยืนยัน", 12, p.muted, 500, anchor="middle")
    b.text(x + 196.5, y + 382, "เพื่อปลดล็อกสิทธิ์การเข้าฝึกและสะสมแต้ม", 12, p.muted, 500, anchor="middle")

    b.rect(x + 42, y + 408, 309, 50, "#F0FDF4", 14, stroke="#BBF7D0")
    b.text(x + 196.5, y + 430, "สถานะบัญชี: รอการกดลิงก์ยืนยัน", 11.5, p.teal, 800, anchor="middle")
    b.text(x + 196.5, y + 447, "เมื่อกดลิงก์เรียบร้อยแล้ว แตะปุ่มสีเขียวด้านล่าง", 10.5, p.muted, 500, anchor="middle")

    p.tactile_btn(x + 24, y + 514, 345, 52, "✓  ฉันยืนยันอีเมลแล้ว — ไปต่อ", p.teal, "#095750")

    b.rect(x + 24, y + 584, 345, 46, p.surface, 16, stroke=p.border)
    b.text(x + 196.5, y + 612, "ส่งอีเมลยืนยันใหม่อีกครั้ง", 13, p.primary, 700, anchor="middle")

    b.text(x + 196.5, y + 662, "กลับสู่หน้าเข้าสู่ระบบ", 12, p.muted, 600, anchor="middle")


def draw_04_home_hub(p: PhoneScreen) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()

    b.rect(x + 16, y + 52, 361, 224, "url(#hero_mesh)", 24, stroke="#4F46E5", stroke_w=1.2, filter_id="card_shadow")
    b.text(x + 34, y + 80, "LEXIQUEST · A1 VOCABULARY HUB", 10.5, "#C7D2FE", 800, letter_spacing=0.6)
    b.text(x + 34, y + 108, "สวัสดี, ณฐพงษ์ มณีรัตน์", 18, "#FFFFFF", 900)
    b.text(x + 34, y + 130, "ฝึกคำศัพท์ทุกวัน สะสมแต้มแลกวอลเปเปอร์ส่วนตัว", 11.5, "#E0E7FF", 500)

    b.rect(x + 34, y + 146, 110, 30, "rgba(255,255,255,0.16)", 15)
    b.text(x + 89, y + 165, "🔥 สตรีค 5 วัน", 11, "#FDE68A", 800, anchor="middle")

    b.rect(x + 150, y + 146, 106, 30, "rgba(255,255,255,0.16)", 15)
    b.text(x + 203, y + 165, "⭐ 53 แต้ม", 11, "#FFFFFF", 800, anchor="middle")

    b.rect(x + 262, y + 146, 97, 30, "rgba(255,255,255,0.16)", 15)
    b.text(x + 310.5, y + 165, "🌟 3 ดาว", 11, "#A7F3D0", 800, anchor="middle")

    b.rect(x + 34, y + 190, 325, 68, "rgba(255,255,255,0.12)", 16)
    b.rect(x + 48, y + 204, 40, 40, "url(#wp_sunset)", 12, stroke="#FFFFFF", stroke_w=1.5)
    b.text(x + 100, y + 220, "วอลเปเปอร์ปัจจุบัน: Sunset Horizon", 12.5, "#FFFFFF", 800)
    b.text(x + 100, y + 240, "ขาดการเข้าฝึกหักวันละ 1 แต้ม · เข้าวันนี้แล้ว ✓", 10.5, "#C7D2FE", 500)

    b.rect(x + 16, y + 288, 361, 198, p.surface, 22, stroke=p.border, filter_id="card_shadow")
    b.text(x + 34, y + 314, "ความก้าวหน้าและระดับความจำ (Progress & Memory)", 13, p.ink, 800)

    cx, cy = x + 92, y + 372
    b.circle(cx, cy, 46, "none", stroke="#E2E8F0", stroke_w=10)
    b.circle(cx, cy, 46, "none", stroke="url(#ring_blue)", stroke_w=10, stroke_dash="174, 290", transform=f"rotate(-90 {cx} {cy})")
    b.circle(cx, cy, 31, "none", stroke="url(#ring_amber)", stroke_w=6, stroke_dash="128, 200", transform=f"rotate(-90 {cx} {cy})")
    b.text(cx, cy + 4, "60%", 15, p.ink, 900, anchor="middle")
    b.text(cx, cy + 18, "3/5 หมวด", 9, p.muted, 600, anchor="middle")

    rx = x + 164
    b.text(rx, y + 344, "• คำศัพท์ในคลังทั้งหมด: 48 คำ", 11.5, p.primary, 700)
    b.text(rx, y + 364, "• หมวดหมู่ที่ฝึกแล้ว: 3 / 5 หมวด", 11.5, p.teal, 700)
    b.text(rx, y + 384, "• คะแนนสะสมรวม: 128 คะแนน", 11.5, p.amber, 700)
    b.text(rx, y + 404, "• จำนวนครั้งที่ฝึก: 14 รอบ (แม่น 82%)", 11.5, "#6366F1", 700)

    # MochiVocab / LingQ 3-tier Memory Mastery Bar
    b.text(x + 34, y + 436, "ระดับความจำคำศัพท์ (Memory Mastery)", 10, p.muted, 700)
    b.rect(x + 34, y + 444, 325, 10, "#E2E8F0", 5)
    b.rect(x + 34, y + 444, 149, 10, p.teal, 5)
    b.rect(x + 183, y + 444, 108, 10, p.primary, 0)
    b.rect(x + 291, y + 444, 68, 10, "#94A3B8", 5)
    b.rect(x + 291, y + 444, 10, 10, "#94A3B8", 0)
    b.text(x + 34, y + 471, "● จำได้แล้ว 22", 10, p.teal, 700)
    b.text(x + 150, y + 471, "● กำลังจำ 16", 10, p.primary, 700)
    b.text(x + 266, y + 471, "● คำใหม่ 10", 10, "#64748B", 700)

    b.rect(x + 16, y + 500 + 4, 361, 64, "#095750", 20)
    b.rect(x + 16, y + 500, 361, 64, p.teal, 20)
    b.text(x + 36, y + 530, "⚡  เริ่มฝึกคำศัพท์ระดับ A1", 15.5, "#FFFFFF", 800)
    b.text(x + 36, y + 550, "Smart Practice · ~2–3 นาที · 10 คำ (4 ทักษะ)", 11.5, "#CCFBF1", 500)
    b.circle(x + 344, y + 532, 16, "#095750")
    b.text(x + 344, y + 537, "➔", 13.5, "#FFFFFF", 800, anchor="middle")

    b.rect(x + 16, y + 580, 174, 96, p.surface, 18, stroke=p.border, filter_id="card_shadow")
    b.circle(x + 44, y + 610, 17, "#EEF2FF")
    b.text(x + 44, y + 615, "📚", 14, anchor="middle")
    b.text(x + 32, y + 644, "คลังคำศัพท์ของฉัน", 13, p.ink, 800)
    b.text(x + 32, y + 662, "เพิ่ม / แก้ไขคำศัพท์เอง", 10.5, p.muted, 500)

    b.rect(x + 203, y + 580, 174, 96, p.surface, 18, stroke=p.border, filter_id="card_shadow")
    b.circle(x + 231, y + 610, 17, "#FEF3C7")
    b.text(x + 231, y + 615, "📊", 14, anchor="middle")
    b.text(x + 219, y + 644, "ประวัติการฝึก", 13, p.ink, 800)
    b.text(x + 219, y + 662, "ดูคะแนนย้อนหลัง 14 รอบ", 10.5, p.muted, 500)

    p.draw_nav_bar(active_tab=1)


# ==============================================================================
# ROW 2: PERSONALIZED VOCABULARY STUDIO (UC-05 .. UC-07)
# ==============================================================================

def draw_05_categories(p: PhoneScreen) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()

    b.rect(x + 16, y + 54, 266, 44, p.container, 22, stroke=p.border)
    b.text(x + 36, y + 81, "🔍  ค้นหาหมวดหมู่คำศัพท์...", 12, p.muted, 500)

    b.rect(x + 290, y + 54, 87, 44, p.primary, 22)
    b.text(x + 333.5, y + 80, "+ เพิ่มหมวด", 11.5, "#FFFFFF", 800, anchor="middle")

    chips = [("ทั้งหมด (6)", True), ("เรียนแล้ว (3)", False), ("สร้างเอง (1)", False)]
    cx = x + 16
    for lbl, sel in chips:
        cw = len(lbl) * 7.2 + 24
        b.rect(cx, y + 110, cw, 30, p.primary if sel else p.surface, 15, stroke=p.primary if sel else p.border)
        b.text(cx + cw / 2, y + 129, lbl, 11, "#FFFFFF" if sel else p.ink, 700 if sel else 500, anchor="middle")
        cx += cw + 8

    decks = [
        ("การท่องเที่ยว (Travel)", "คำศัพท์การเดินทาง สนามบิน และสถานที่ A1", "12 / 50 คำ", "80% เรียนแล้ว", "#ECFDF5", p.teal, 9, 12),
        ("อาหาร (Food)", "คำศัพท์เมนูอาหาร เครื่องดื่ม และรสชาติ", "10 / 50 คำ", "60% เรียนแล้ว", "#EEF2FF", p.primary, 6, 10),
        ("สัตว์ (Animals)", "คำศัพท์สัตว์เลี้ยงและสัตว์ป่าพื้นฐาน", "10 / 50 คำ", "40% เรียนแล้ว", "#FEF3C7", p.amber, 4, 10),
        ("ศัพท์ไอทีของฉัน", "หมวดหมู่สร้างเอง · แก้ไขชื่อหรือลบได้", "6 / 50 คำ", "สร้างเอง", "#F3E8FF", "#7C3AED", 2, 6),
    ]
    dy = y + 154
    for title, desc, cnt, status, sbg, sfg, m_done, m_total in decks:
        b.rect(x + 16, dy, 361, 134, p.surface, 20, stroke=p.border, filter_id="card_shadow")
        b.text(x + 32, dy + 30, title, 14.5, p.ink, 800)
        b.text(x + 32, dy + 50, desc, 11, p.muted, 400)

        b.rect(x + 32, dy + 64, 78, 24, p.container, 8)
        b.text(x + 71, dy + 80, cnt, 10.5, p.ink, 700, anchor="middle")

        b.rect(x + 118, dy + 64, 88, 24, sbg, 8)
        b.text(x + 162, dy + 80, status, 10.5, sfg, 700, anchor="middle")

        # MochiVocab mini mastery bar
        fill_w = max(8, round(164 * m_done / max(1, m_total)))
        b.rect(x + 32, dy + 99, 164, 6, "#E2E8F0", 3)
        b.rect(x + 32, dy + 99, fill_w, 6, sfg, 3)
        b.text(x + 32, dy + 120, f"จำได้แล้ว {m_done}/{m_total} คำ", 10, p.muted, 600)

        b.rect(x + 216, dy + 94, 62, 28, p.container, 14)
        b.text(x + 247, dy + 112, "แก้ไข", 11, p.muted, 700, anchor="middle")
        b.rect(x + 284, dy + 94, 80, 28, p.primary, 14)
        b.text(x + 324, dy + 112, "เปิดคำ →", 11, "#FFFFFF", 800, anchor="middle")
        dy += 146

    p.draw_nav_bar(active_tab=0)


def draw_06_vocab_list(p: PhoneScreen) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("การท่องเที่ยว (12 คำ)", "เริ่มฝึก →", "#ECFDF5", p.teal)

    b.rect(x + 16, y + 110, 361, 42, p.container, 21, stroke=p.border)
    b.text(x + 36, y + 136, "🔍  ค้นหาคำศัพท์ภาษาอังกฤษ หรือความหมายไทย...", 11.5, p.muted, 500)

    b.rect(x + 16, y + 164, 174, 38, p.primary, 14)
    b.text(x + 103, y + 188, "+ เพิ่มคำศัพท์ด้วยตนเอง", 12, "#FFFFFF", 800, anchor="middle")

    b.rect(x + 203, y + 164, 174, 38, "#EEF2FF", 14, stroke="#C7D2FE")
    b.text(x + 290, y + 188, "✨ ดึงชุดคำ A1 (API)", 12, p.primary, 800, anchor="middle")

    pos_colors = {
        "noun": ("#EEF2FF", p.primary),
        "verb": ("#ECFDF5", p.teal),
        "adj": ("#FEF3C7", p.amber),
    }
    mem_colors = {
        "จำได้แล้ว": ("#ECFDF5", p.teal),
        "กำลังจำ": ("#EEF2FF", p.primary),
        "คำใหม่": ("#F1F5F9", "#64748B"),
    }
    words = [
        ("airport", "/ˈeə.pɔːt/", "สนามบิน", "noun", "เพิ่มด้วยตนเอง", "จำได้แล้ว"),
        ("platform", "/ˈplæt.fɔːm/", "ชานชาลา", "noun", "คำศัพท์พื้นฐาน A1", "กำลังจำ"),
        ("ticket", "/ˈtɪk.ɪt/", "ตั๋วโดยสาร", "noun", "Datamuse API", "จำได้แล้ว"),
        ("travel", "/ˈtræv.əl/", "เดินทาง", "verb", "เพิ่มด้วยตนเอง", "กำลังจำ"),
        ("luggage", "/ˈlʌɡ.ɪdʒ/", "กระเป๋าเดินทาง", "noun", "Datamuse API", "คำใหม่"),
    ]
    wy = y + 216
    for en, ipa, th, pos, src, mem in words:
        pos_bg, pos_fg = pos_colors.get(pos, ("#EEF2FF", p.primary))
        mem_bg, mem_fg = mem_colors.get(mem, ("#F1F5F9", "#64748B"))
        b.rect(x + 16, wy, 361, 106, p.surface, 18, stroke=p.border, filter_id="card_shadow")
        b.text(x + 32, wy + 29, en, 16.5, p.ink, 900)
        b.rect(x + 118, wy + 13, 46, 20, pos_bg, 8)
        b.text(x + 141, wy + 27, pos, 10, pos_fg, 800, anchor="middle")
        b.rect(x + 172, wy + 13, 64, 20, mem_bg, 8)
        b.text(x + 204, wy + 27, mem, 9.5, mem_fg, 700, anchor="middle")
        b.text(x + 32, wy + 54, f"{th}  ·  {ipa}", 12, p.ink, 600)
        b.text(x + 32, wy + 77, f"ที่มา: {src}", 10.5, p.muted, 400)

        b.circle(x + 264, wy + 30, 15, "#ECFDF5")
        b.text(x + 264, wy + 35, "🔊", 12, anchor="middle")
        b.rect(x + 288, wy + 18, 76, 26, p.container, 10)
        b.text(x + 326, wy + 35, "แก้ไขคำ", 10.5, p.primary, 700, anchor="middle")
        b.rect(x + 288, wy + 56, 76, 26, "#FEF2F2", 10)
        b.text(x + 326, wy + 73, "ลบคำ", 10.5, p.crimson, 700, anchor="middle")
        wy += 118


def draw_07_add_edit_word(p: PhoneScreen) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("เพิ่ม / แก้ไขคำศัพท์", "Travel")

    b.rect(x + 16, y + 114, 361, 384, p.surface, 22, stroke=p.border, filter_id="card_shadow")
    b.text(x + 34, y + 146, "ข้อมูลคำศัพท์ (เพิ่มใหม่ หรือแก้ไขคำเดิม)", 14, p.ink, 800)

    b.text(x + 34, y + 178, "คำศัพท์ภาษาอังกฤษ (Word)", 11.5, p.muted, 700)
    b.rect(x + 32, y + 186, 329, 44, p.container, 12, stroke=p.primary, stroke_w=1.5)
    b.text(x + 46, y + 213, "airport", 14, p.ink, 700)

    b.text(x + 34, y + 252, "ความหมายภาษาไทย (Meaning)", 11.5, p.muted, 700)
    b.rect(x + 32, y + 260, 329, 44, p.container, 12, stroke=p.border)
    b.text(x + 46, y + 287, "สนามบิน", 14, p.ink, 600)

    b.text(x + 34, y + 326, "ประเภทของคำ (Part of Speech)", 11.5, p.muted, 700)
    cx = x + 32
    for lbl, sel in [("noun", True), ("verb", False), ("adjective", False), ("adverb", False)]:
        cw = 76
        b.rect(cx, y + 336, cw, 34, p.primary if sel else p.surface, 10, stroke=p.primary if sel else p.border)
        b.text(cx + cw / 2, y + 357, lbl, 11.5, "#FFFFFF" if sel else p.ink, 700 if sel else 500, anchor="middle")
        cx += cw + 8

    b.rect(x + 32, y + 390, 329, 86, "#ECFDF5", 14, stroke="#A7F3D0")
    b.text(x + 48, y + 416, "✓ ตรวจสอบคำซ้ำในหมวดหมู่อัตโนมัติ", 11.5, "#065F46", 800)
    b.text(x + 48, y + 438, "• รองรับการแปลคำศัพท์อังกฤษ → ไทยอัตโนมัติ", 10.5, p.muted, 500)
    b.text(x + 48, y + 458, "• แก้ไขความหมายหรือชนิดคำย้อนหลังได้ทุกเมื่อ", 10.5, p.muted, 500)

    p.tactile_btn(x + 20, y + 522, 353, 52, "บันทึกคำศัพท์ลงหมวดหมู่  ✓", p.primary, "#252B7A")

    b.rect(x + 20, y + 590, 353, 46, "#FEF2F2", 16, stroke="#FECACA")
    b.text(x + 196.5, y + 618, "ลบคำศัพท์นี้ออกจากหมวด", 13, p.crimson, 700, anchor="middle")

    # Longdo Dict External Reference Helper Card
    b.rect(x + 20, y + 654, 353, 68, "#EEF2FF", 16, stroke="#C7D2FE")
    b.text(x + 38, y + 682, "📖  อ้างอิงคำศัพท์จาก Longdo Dict", 12.5, p.primary, 800)
    b.text(x + 38, y + 704, "เปิดดูคำอ่าน ความหมายเพิ่มเติม และประโยคตัวอย่าง", 11, p.muted, 500)
    b.text(x + 354, y + 694, "›", 20, p.primary, 700, anchor="middle")


def draw_08_datamuse_batch(p: PhoneScreen) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("ดึงชุดคำศัพท์ (API)", "สูงสุด 50 คำ")

    b.rect(x + 16, y + 110, 361, 108, p.surface, 20, stroke=p.border, filter_id="card_shadow")
    b.text(x + 32, y + 136, "ดึงคำศัพท์ตามหมวดหมู่: Travel", 13.5, p.ink, 800)
    b.text(x + 32, y + 156, "เลือกจำนวนคำที่ต้องการสุ่มจาก Datamuse (1–50 คำ)", 11, p.muted, 500)

    for idx, cnt in enumerate(["5 คำ", "10 คำ", "20 คำ", "50 คำ"]):
        sel = idx == 0
        bx = x + 32 + idx * 82
        b.rect(bx, y + 170, 74, 32, p.primary if sel else p.container, 10)
        b.text(bx + 37, y + 190, cnt, 11.5, "#FFFFFF" if sel else p.ink, 700, anchor="middle")

    b.text(x + 20, y + 244, "ตัวอย่างคำที่ดึงมา (แตะเลือกเฉพาะคำที่ต้องการบันทึก)", 12, p.ink, 800)

    fetched = [
        ("passport", "หนังสือเดินทาง", "noun", True),
        ("luggage", "กระเป๋าเดินทาง", "noun", True),
        ("flight", "เที่ยวบิน", "noun", True),
        ("hotel", "โรงแรม", "noun", True),
        ("boarding", "การขึ้นเครื่อง", "noun", False),
    ]
    fy = y + 258
    for en, th, pos, chk in fetched:
        b.rect(x + 16, fy, 361, 74, "#EEF2FF" if chk else p.surface, 16,
               stroke=p.primary if chk else p.border, stroke_w=1.3 if chk else 1)
        b.rect(x + 32, fy + 25, 22, 22, p.primary if chk else "#FFFFFF", 6, stroke=p.primary if chk else p.border)
        if chk:
            b.text(x + 43, fy + 40, "✓", 13, "#FFFFFF", 800, anchor="middle")
        b.text(x + 68, fy + 30, en, 14.5, p.ink, 800)
        b.text(x + 68, fy + 52, f"{th} · {pos}", 11.5, p.muted, 500)
        fy += 84

    p.tactile_btn(x + 20, y + 706, 353, 52, "บันทึก 4 คำที่เลือกลงหมวดหมู่  →", p.teal, "#095750")


# ==============================================================================
# ROW 3: 4-SKILL VOCABULARY RETENTION LOOP (UC-08 · FIGS 4-11 .. 4-16)
# ==============================================================================

def draw_09_practice_setup_sheet(p: PhoneScreen) -> None:
    b, x, y = p.b, p.x, p.y
    b.clip_open("clip_s09", x + 1, y + 1, p.w - 2, p.h - 2, 43)
    b.rect(x, y, p.w, 160, "#1F2441", 0, opacity=0.35)
    b.clip_close()
    p.draw_status_bar()
    b.rect(x + 1, y + 124, p.w - 2, 706, p.surface, 28, stroke=p.border, filter_id="card_shadow")
    b.rect(x + 170, y + 136, 52, 5, "#CBD5E1", 2.5)
    b.rect(x + 126, y + 836, 140, 5, "#94A3B8", 2.5)

    b.text(x + 24, y + 174, "ตั้งค่าก่อนเริ่มฝึกคำศัพท์", 18, p.ink, 900)
    b.text(x + 24, y + 196, "เลือกแหล่งคำศัพท์และหมวดหมู่ที่ต้องการฝึกฝน", 11.5, p.muted, 500)

    b.text(x + 24, y + 230, "1. เลือกรูปแบบแหล่งคำศัพท์", 12.5, p.ink, 800)
    modes = [
        ("คำศัพท์มาตรฐานในแอป (ระดับ A1)", "ชุดคำศัพท์ A1 คัดสรร 5 หมวด · รอบละ 10 คำ", True),
        ("คำศัพท์ที่เพิ่มด้วยตนเอง", "ดึงจากหมวดหมู่ส่วนตัวของคุณ (ขั้นต่ำ 5 คำ)", False),
    ]
    my = y + 244
    for title, desc, sel in modes:
        b.rect(x + 24, my, 345, 62, "#EEF2FF" if sel else p.surface, 14,
               stroke=p.primary if sel else p.border, stroke_w=1.5 if sel else 1)
        b.circle(x + 46, my + 31, 9, p.primary if sel else "#FFFFFF", stroke=p.primary if sel else "#CBD5E1", stroke_w=2)
        if sel:
            b.circle(x + 46, my + 31, 3.5, "#FFFFFF")
        b.text(x + 66, my + 26, title, 13, p.ink, 800)
        b.text(x + 66, my + 46, desc, 10.5, p.muted, 500)
        my += 72

    b.text(x + 24, y + 406, "2. เลือกหมวดหมู่สำหรับฝึก", 12.5, p.ink, 800)
    cats = [
        ("การท่องเที่ยว (Travel)", "12 คำ · พร้อมฝึก", True),
        ("อาหาร (Food)", "10 คำ · พร้อมฝึก", False),
        ("สัตว์ (Animals)", "10 คำ · พร้อมฝึก", False),
        ("ศัพท์ไอทีของฉัน", "6 คำ · พร้อมฝึก (สร้างเอง)", False),
    ]
    cy = y + 420
    for cname, ccnt, sel in cats:
        b.rect(x + 24, cy, 345, 52, "#ECFDF5" if sel else p.surface, 14,
               stroke=p.teal if sel else p.border, stroke_w=1.5 if sel else 1)
        b.text(x + 42, cy + 23, cname, 13, p.ink, 800)
        b.text(x + 42, cy + 41, ccnt, 10.5, p.teal if sel else p.muted, 600)
        if sel:
            b.rect(x + 296, cy + 14, 58, 24, p.teal, 12)
            b.text(x + 325, cy + 30, "เลือกอยู่", 10, "#FFFFFF", 800, anchor="middle")
        cy += 60

    # Quizlet + Brainscape 2-Segment Mode Switcher
    b.rect(x + 24, y + 670, 168, 44, p.primary, 12)
    b.text(x + 108, y + 696, "ฝึกครบ 4 ทักษะ (~3 นาที)", 11, "#FFFFFF", 800, anchor="middle")
    b.rect(x + 201, y + 670, 168, 44, p.surface, 12, stroke=p.border, stroke_w=1.2)
    b.text(x + 285, y + 696, "Flashcard ปัดการ์ด (~1 นาที)", 10.5, p.ink, 700, anchor="middle")

    p.tactile_btn(x + 24, y + 732, 345, 52, "เริ่มรอบการฝึก (10 ข้อ · ~3 นาที)  →", p.primary, "#252B7A")


def draw_10_quiz_meaning_wallpaper(p: PhoneScreen) -> None:
    b, x, y = p.b, p.x, p.y

    b.clip_open("clip_s10", x + 1, y + 1, p.w - 2, p.h - 2, 43)
    b.rect(x, y, p.w, p.h, "url(#wp_sunset)")
    b.circle(x + 315, y + 125, 62, "#FFF5DB", opacity=0.72)
    b.circle(x + 45, y + 650, 220, "#D98FA3", opacity=0.35)
    b.circle(x + 340, y + 730, 240, "#8E6BA8", opacity=0.40)
    b.clip_close()

    p.draw_status_bar()

    b.rect(x + 16, y + 52, 361, 44, "rgba(255,255,255,0.88)", 16, stroke="#FFFFFF", stroke_w=1.2)
    b.text(x + 34, y + 79, "‹ ออก", 12.5, p.ink, 700)
    b.text(x + 196.5, y + 79, "คำศัพท์ 1 / 10", 13.5, p.primary, 800, anchor="middle")
    b.rect(x + 290, y + 62, 74, 24, "#ECFDF5", 12)
    b.text(x + 327, y + 78, "+1 แต้ม", 10.5, p.teal, 800, anchor="middle")

    b.rect(x + 24, y + 106, 345, 6, "rgba(255,255,255,0.7)", 3)
    b.rect(x + 24, y + 106, 68, 6, p.teal, 3)

    b.rect(x + 16, y + 124, 361, 146, "rgba(255,255,255,0.92)", 22, stroke="#FFFFFF", stroke_w=1.5, filter_id="card_shadow")
    b.rect(x + 164, y + 140, 65, 22, "#EEF2FF", 11)
    b.text(x + 196.5, y + 155, "noun", 11, p.primary, 800, anchor="middle")
    b.text(x + 196.5, y + 206, "Map", 34, p.ink, 900, anchor="middle")
    b.rect(x + 126, y + 224, 141, 28, p.container, 14)
    b.text(x + 196.5, y + 242, "🔊 ฟังเสียงออกเสียง", 11, p.primary, 700, anchor="middle")

    opts = [("01  หนังสือเดินทาง", False), ("02  แผนที่", True), ("03  จุดหมายปลายทาง", False), ("04  กระเป๋าเดินทาง", False)]
    oy = y + 286
    for lbl, right in opts:
        b.rect(x + 16, oy, 361, 50, "#ECFDF5" if right else "rgba(255,255,255,0.90)", 14,
               stroke=p.teal if right else "#FFFFFF", stroke_w=1.8 if right else 1.2)
        b.text(x + 34, oy + 30, lbl, 13.5, p.teal if right else p.ink, 800 if right else 600)
        if right:
            b.rect(x + 286, oy + 13, 76, 24, p.teal, 12)
            b.text(x + 324, oy + 29, "✓ ถูกต้อง", 10.5, "#FFFFFF", 800, anchor="middle")
        oy += 60

    b.rect(x + 16, y + 542, 361, 248, "rgba(255,255,255,0.96)", 24, stroke="#A7F3D0", stroke_w=1.5, filter_id="card_shadow")
    b.rect(x + 34, y + 558, 120, 24, "#ECFDF5", 12)
    b.text(x + 94, y + 574, "✓ ตอบถูกต้องแล้ว", 10.5, p.teal, 800, anchor="middle")
    b.text(x + 34, y + 604, "Map = แผนที่ (noun)", 14.5, p.ink, 900)

    b.rect(x + 34, y + 616, 156, 48, "#ECFDF5", 12, stroke="#A7F3D0")
    b.text(x + 46, y + 634, "คำตอบที่คุณเลือก", 9.5, p.muted, 600)
    b.text(x + 46, y + 653, "แผนที่ ✓", 12.5, p.teal, 800)

    b.rect(x + 202, y + 616, 156, 48, "#EEF2FF", 12, stroke="#C7D2FE")
    b.text(x + 214, y + 634, "รางวัลที่ได้รอบนี้", 9.5, p.muted, 600)
    b.text(x + 214, y + 653, "+1 แต้มสะสม", 12.5, p.primary, 800)

    # Brilliant-style 1-line Example / Why? bar
    b.rect(x + 34, y + 672, 324, 34, "#FEF3C7", 10, stroke="#FDE68A")
    b.text(x + 46, y + 693, "💡 Ex: I use a map to travel. (ใช้คู่กับคำว่า a)", 11, "#92400E", 700)

    p.tactile_btn(x + 34, y + 716, 325, 48, "ไปฝึกพูดออกเสียงคำนี้  →", p.teal, "#095750")


def draw_11_speak_practice(p: PhoneScreen) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("ฝึกออกเสียงคำศัพท์", "ขั้น 2/4", "#EEF2FF", p.primary)

    b.rect(x + 16, y + 112, 361, 184, "#171C36", 22, filter_id="card_shadow")
    b.text(x + 196.5, y + 144, "ออกเสียงคำศัพท์ภาษาอังกฤษนี้", 11.5, "#94A3B8", 600, anchor="middle")
    b.text(x + 196.5, y + 190, "Map", 34, "#FFFFFF", 900, anchor="middle")
    b.text(x + 196.5, y + 216, "/mæp/  ·  แผนที่ (noun)", 12.5, "#A7F3D0", 600, anchor="middle")

    bars = [12, 22, 34, 20, 30, 42, 28, 18, 36, 24, 16, 28, 20, 12]
    bx = x + 114
    for idx, bh in enumerate(bars):
        b.rect(bx + idx * 12, y + 260 - bh / 2, 5, bh, "#2DD4BF" if idx < 10 else "#475569", 2.5)

    b.rect(x + 16, y + 314, 361, 212, p.surface, 22, stroke=p.border, filter_id="card_shadow")
    b.text(x + 196.5, y + 340, "ผลการตรวจจับเสียงพูด (Speech-to-Text)", 13, p.ink, 800, anchor="middle")

    b.circle(x + 196.5, y + 392, 34, "#ECFDF5")
    b.circle(x + 196.5, y + 392, 23, p.teal)
    b.text(x + 196.5, y + 399, "✓", 19, "#FFFFFF", 900, anchor="middle")

    b.text(x + 196.5, y + 448, "ได้ยินคำว่า “ map ” · ออกเสียงชัดเจน", 13.5, p.teal, 800, anchor="middle")

    # ELSA-style phoneme accuracy chips
    px = x + 66.5
    for lbl, cw, bg, fg, bd in [
        ("M ✓", 46, "#ECFDF5", p.teal, "#A7F3D0"),
        ("a ✓", 46, "#ECFDF5", p.teal, "#A7F3D0"),
        ("p ✓", 46, "#ECFDF5", p.teal, "#A7F3D0"),
        ("96% ชัดเจน", 96, "#EEF2FF", p.primary, "#C7D2FE"),
    ]:
        b.rect(px, y + 462, cw, 26, bg, 13, stroke=bd, stroke_w=1)
        b.text(px + cw / 2, y + 479, lbl, 10.5, fg, 800, anchor="middle")
        px += cw + 8

    b.text(x + 196.5, y + 508, "แตะปุ่มด้านล่างเพื่อฝึกพูดซ้ำ หรือไปเกมเรียงตัวอักษร", 11, p.muted, 500, anchor="middle")

    b.rect(x + 20, y + 548, 353, 46, "#EEF2FF", 16, stroke="#C7D2FE")
    b.text(x + 196.5, y + 576, "🔊  ฟังเสียงต้นฉบับอีกครั้ง (TTS)", 13, p.primary, 800, anchor="middle")

    p.tactile_btn(x + 20, y + 612, 353, 52, "🎙️  ฝึกพูดซ้ำ / ไปต่อเกมเรียงคำ →", p.primary, "#252B7A")

    b.rect(x + 20, y + 682, 353, 44, p.surface, 14, stroke=p.border)
    b.text(x + 196.5, y + 709, "ข้ามขั้นตอนนี้ชั่วคราว (ไม่สะดวกใช้ไมค์)", 12, p.muted, 600, anchor="middle")


def draw_12_word_scramble(p: PhoneScreen) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("เกมเรียงตัวอักษร", "ขั้น 3/4", "#FEF3C7", p.amber)

    b.rect(x + 24, y + 112, 345, 6, "#E2E8F0", 3)
    b.rect(x + 24, y + 112, 258, 6, p.primary, 3)

    b.rect(x + 16, y + 136, 361, 108, p.surface, 22, stroke=p.border, filter_id="card_shadow")
    b.text(x + 196.5, y + 168, "เรียงตัวอักษรให้ตรงกับความหมาย", 12, p.muted, 600, anchor="middle")
    b.text(x + 196.5, y + 204, "“ แผนที่ ”", 22, p.ink, 900, anchor="middle")
    b.text(x + 196.5, y + 228, "ประเภทคำ: noun · 3 ตัวอักษร", 11.5, p.primary, 700, anchor="middle")

    b.text(x + 196.5, y + 282, "คำตอบของคุณ", 12, p.muted, 700, anchor="middle")
    for idx, ch in enumerate(["M", "a", "p"]):
        sx = x + 76 + idx * 84
        b.rect(sx, y + 300 + 3, 72, 72, "#252B7A", 18)
        b.rect(sx, y + 300, 72, 72, p.primary, 18)
        b.text(sx + 36, y + 347, ch, 28, "#FFFFFF", 900, anchor="middle")

    b.text(x + 196.5, y + 414, "ตัวอักษรที่สุ่มไว้ (แตะเพื่อเลือก / แตะซ้ำเพื่อคืนค่า)", 11.5, p.muted, 600, anchor="middle")
    for idx, ch in enumerate(["a", "M", "p"]):
        sx = x + 76 + idx * 84
        b.rect(sx, y + 432 + 3, 72, 68, "#CBD5E1", 18)
        b.rect(sx, y + 432, 72, 68, p.surface, 18, stroke=p.border)
        b.text(sx + 36, y + 476, ch, 24, p.muted, 800, anchor="middle")

    b.rect(x + 20, y + 534, 353, 52, "#FEF3C7", 14, stroke="#FDE68A")
    b.text(x + 196.5, y + 565, "💡 เคล็ดลับ: สะกดคำให้แม่นเพื่อจำได้ยาวนานขึ้น", 11.5, "#92400E", 700, anchor="middle")

    p.tactile_btn(x + 20, y + 616, 353, 52, "ตรวจสอบคำตอบและไปต่อ  →", p.primary, "#252B7A")

    b.rect(x + 20, y + 686, 353, 46, p.surface, 16, stroke=p.border)
    b.text(x + 196.5, y + 714, "เริ่มเรียงตัวอักษรใหม่", 13, p.muted, 700, anchor="middle")


# ==============================================================================
# ROW 4: SENTENCE BUILDER, SCORE/HISTORY, MOTIVATIONAL SHOP & PROFILE
# ==============================================================================

def draw_13_sentence_builder(p: PhoneScreen) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("เรียงประโยคบริบท", "ขั้น 4/4", "#ECFDF5", p.teal)

    b.rect(x + 24, y + 112, 345, 6, "#E2E8F0", 3)
    b.rect(x + 24, y + 112, 345, 6, p.teal, 3)

    b.rect(x + 16, y + 134, 361, 100, p.surface, 20, stroke=p.border, filter_id="card_shadow")
    b.text(x + 34, y + 162, "ความหมายประโยคเป้าหมาย:", 11, p.muted, 700)
    b.text(x + 34, y + 190, "“ ฉันใช้แผนที่สำหรับการเดินทาง ”", 16, p.ink, 900)
    b.text(x + 34, y + 216, "✓ ทำงานแบบออฟไลน์ในแอป 100% พร้อมใช้งานทุกเวลา", 10.5, p.teal, 700)

    b.rect(x + 16, y + 250, 361, 148, "#F8FAFC", 20, stroke=p.border)
    b.text(x + 34, y + 278, "ประโยคที่เรียง (แตะเพื่อนำออก):", 11.5, p.muted, 700)

    # Lingopie POS color-coded word chips
    pos_chip_styles = {
        "noun": ("#EEF2FF", p.primary, "#C7D2FE"),
        "verb": ("#ECFDF5", p.teal, "#A7F3D0"),
        "fn": ("#F1F5F9", "#475569", "#CBD5E1"),
    }
    placed = [
        ("I", 44, "fn"),
        ("use", 58, "verb"),
        ("a", 40, "fn"),
        ("map", 62, "noun"),
        ("to", 44, "fn"),
        ("travel", 72, "verb"),
    ]
    px, py = x + 34, y + 294
    for w_txt, ww, kind in placed:
        if px + ww > x + 356:
            px = x + 34
            py += 46
        cbg, cfg, clip = pos_chip_styles[kind]
        b.rect(px, py + 2, ww, 36, clip, 10)
        b.rect(px, py, ww, 36, cbg, 10, stroke=cfg, stroke_w=1.2)
        b.text(px + ww / 2, py + 23, w_txt, 13, cfg, 800, anchor="middle")
        px += ww + 8

    b.text(x + 20, y + 432, "คลังคำศัพท์ที่เหลือ (แตะเพื่อเพิ่มลงประโยค):", 11.5, p.ink, 700)
    bank = [("map", 62), ("travel", 72), ("use", 58), ("I", 44), ("to", 44)]
    bx = x + 20
    for w_txt, ww in bank:
        b.rect(bx, y + 448 + 2, ww, 38, "#CBD5E1", 10)
        b.rect(bx, y + 448, ww, 38, p.surface, 10, stroke=p.border)
        b.text(bx + ww / 2, y + 472, w_txt, 13, p.muted, 700, anchor="middle")
        bx += ww + 8

    b.rect(x + 16, y + 514, 361, 66, "#FEF3C7", 14, stroke="#FDE68A")
    b.text(x + 34, y + 540, "💡 โครงสร้างประโยค A1: Subject + Verb + Object", 11.5, "#92400E", 800)
    b.text(x + 34, y + 562, "สีน้ำเงิน = คำนาม (noun) · สีเขียว = คำกริยา (verb)", 10.5, "#78350F", 600)

    p.tactile_btn(x + 20, y + 610, 353, 52, "ตรวจสอบความถูกต้องของประโยค  →", p.primary, "#252B7A")

    b.rect(x + 20, y + 680, 353, 46, p.surface, 16, stroke=p.border)
    b.text(x + 196.5, y + 708, "ล้างประโยคเพื่อเรียงใหม่", 13, p.muted, 700, anchor="middle")


def draw_14_score_and_history(p: PhoneScreen) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("ผลลัพธ์และประวัติการฝึก", "รอบที่ 15")

    b.rect(x + 16, y + 110, 361, 186, "url(#teal_grad)", 24, filter_id="card_shadow")
    cx, cy = x + 94, y + 204
    b.circle(cx, cy, 48, "none", stroke="rgba(255,255,255,0.22)", stroke_w=10)
    b.circle(cx, cy, 48, "none", stroke="#A7F3D0", stroke_w=10, stroke_dash="240, 310", transform=f"rotate(-90 {cx} {cy})")
    b.text(cx, cy + 4, "8/10", 20, "#FFFFFF", 900, anchor="middle")
    b.text(cx, cy + 22, "80%", 11, "#CCFBF1", 700, anchor="middle")

    b.text(x + 164, y + 150, "ยอดเยี่ยม! จบรอบการฝึกแล้ว", 14.5, "#FFFFFF", 900)
    b.text(x + 164, y + 174, "หมวด: การท่องเที่ยว (Travel)", 11.5, "#CCFBF1", 500)
    b.rect(x + 164, y + 190, 90, 26, "rgba(255,255,255,0.18)", 13)
    b.text(x + 209, y + 207, "✓ ถูก 8 คำ", 11, "#FFFFFF", 800, anchor="middle")
    b.rect(x + 262, y + 190, 90, 26, "rgba(255,255,255,0.18)", 13)
    b.text(x + 307, y + 207, "✕ ผิด 2 คำ", 11, "#FDE68A", 800, anchor="middle")
    b.text(x + 164, y + 242, "ได้รับเพิ่ม +8 แต้ม (คงเหลือ 61 แต้ม)", 11.5, "#FDE68A", 800)
    b.text(x + 164, y + 264, "🎉 เลื่อนขั้น 'จำได้แล้ว' +3 คำ · รวม 136 คะแนน", 10.5, "#A7F3D0", 700)

    b.text(x + 20, y + 324, "ประวัติการฝึกย้อนหลัง (Practice History)", 13.5, p.ink, 800)
    history = [
        ("การท่องเที่ยว (Travel)", "วันนี้ · 11:40 น.", "8 / 10", "+8 แต้ม", "#ECFDF5", p.teal),
        ("อาหาร (Food)", "เมื่อวาน · 19:15 น.", "10 / 10", "+10 แต้ม · +1 🌟", "#FEF3C7", p.amber),
        ("สัตว์ (Animals)", "23 ธ.ค. · 20:05 น.", "7 / 10", "+7 แต้ม", "#EEF2FF", p.primary),
    ]
    hy = y + 340
    for cat, dt, sc, rw, rbg, rfg in history:
        b.rect(x + 16, hy, 361, 76, p.surface, 18, stroke=p.border, filter_id="card_shadow")
        b.text(x + 32, hy + 30, cat, 13.5, p.ink, 800)
        b.text(x + 32, hy + 52, dt, 11, p.muted, 400)
        b.text(x + 242, hy + 32, sc, 15, p.ink, 900, anchor="end")
        b.rect(x + 254, hy + 18, 108, 26, rbg, 13)
        b.text(x + 308, hy + 35, rw, 10.5, rfg, 800, anchor="middle")
        hy += 88

    p.tactile_btn(x + 20, y + 626, 353, 52, "ฝึกหมวดนี้อีกครั้ง  ↻", p.primary, "#252B7A")

    b.rect(x + 20, y + 696, 353, 46, p.surface, 16, stroke=p.border)
    b.text(x + 196.5, y + 724, "กลับสู่หน้าหลักเรียนรู้", 13, p.ink, 700, anchor="middle")


def draw_15_motivational_shop(p: PhoneScreen) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()

    b.text(x + 20, y + 78, "ร้านค้ารางวัลวอลเปเปอร์", 19, p.ink, 900)
    b.rect(x + 16, y + 96, 361, 56, "url(#hero_mesh)", 18, filter_id="card_shadow")
    b.text(x + 34, y + 120, "⭐ แต้มใช้แลก: 53 แต้ม", 13, "#FFFFFF", 800)
    b.text(x + 34, y + 138, "ไม่หักจากคะแนนสะสมรวม", 10, "#C7D2FE", 500)
    b.rect(x + 236, y + 109, 124, 30, "rgba(255,255,255,0.18)", 15)
    b.text(x + 298, y + 129, "🌟 ดาวพิเศษ: 3 ดาว", 11, "#FDE68A", 800, anchor="middle")

    b.rect(x + 16, y + 166, 174, 34, p.primary, 17)
    b.text(x + 103, y + 188, "ทั้งหมด (4 ธีม)", 11.5, "#FFFFFF", 800, anchor="middle")
    b.rect(x + 203, y + 166, 174, 34, p.surface, 17, stroke=p.border)
    b.text(x + 290, y + 188, "เป็นเจ้าของแล้ว (2)", 11.5, p.muted, 700, anchor="middle")

    wps = [
        ("Sunset Horizon", "กำลังใช้งาน ✓", "url(#wp_sunset)", p.teal, "#ECFDF5", True, x + 16, y + 216),
        ("Midnight Aurora", "แลกแล้ว · กดใช้", "url(#wp_aurora)", p.primary, "#EEF2FF", False, x + 203, y + 216),
        ("Mint Breeze", "แลกด้วย 50 แต้ม", "url(#wp_mint)", p.primary, "#EEF2FF", False, x + 16, y + 448),
        ("Starlight Gold", "แลกด้วย 3 ดาว 🌟", "url(#wp_starlight)", p.amber, "#FEF3C7", False, x + 203, y + 448),
    ]
    for name, status, grad, fg, bgp, eq, wx, wy in wps:
        b.rect(wx, wy, 174, 216, p.surface, 20, stroke=p.teal if eq else p.border, stroke_w=2 if eq else 1, filter_id="card_shadow")
        b.rect(wx + 10, wy + 10, 154, 118, grad, 14)
        b.circle(wx + 132, wy + 38, 16, "#FFFFFF", opacity=0.35)
        b.text(wx + 14, wy + 150, name, 13.5, p.ink, 800)
        b.rect(wx + 12, wy + 166, 150, 34, p.teal if eq else bgp, 12)
        b.text(wx + 87, wy + 188, status, 11, "#FFFFFF" if eq else fg, 800, anchor="middle")

    b.rect(x + 16, y + 682, 361, 44, "#FEF3C7", 14, stroke="#FDE68A")
    b.text(x + 196.5, y + 709, "🌟 ทำคะแนนเต็ม 10/10 รับดาวพิเศษ แลกธีมลิมิเต็ดได้!", 11, "#92400E", 700, anchor="middle")

    p.draw_nav_bar(active_tab=2)


def draw_16_profile_settings(p: PhoneScreen) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()

    b.rect(x + 16, y + 54, 361, 186, p.surface, 22, stroke=p.border, filter_id="card_shadow")
    b.circle(x + 196.5, y + 108, 34, "#EEF2FF")
    b.circle(x + 196.5, y + 108, 28, p.primary)
    b.text(x + 196.5, y + 117, "ณ", 22, "#FFFFFF", 900, anchor="middle")
    b.text(x + 196.5, y + 166, "ณฐพงษ์ มณีรัตน์  (อายุ 21 ปี)", 15.5, p.ink, 900, anchor="middle")
    b.text(x + 196.5, y + 188, "natapong@kmutnb.ac.th · ยืนยันแล้ว ✓", 11.5, p.teal, 700, anchor="middle")

    b.rect(x + 34, y + 202, 325, 26, p.container, 10)
    b.text(x + 196.5, y + 219, "คะแนนรวม 128  ·  แต้มคงเหลือ 53  ·  สตรีค 5 วัน", 11, p.ink, 700, anchor="middle")

    stats = [
        ("53 แต้ม", "แต้มใช้แลกวอลเปเปอร์", p.primary, x + 16, y + 256),
        ("3 ดาว", "ดาวพิเศษจากคะแนนเต็ม", p.amber, x + 203, y + 256),
        ("128 คะแนน", "คะแนนสะสมรวมทั้งหมด", p.teal, x + 16, y + 342),
        ("14 รอบ", "จำนวนครั้งที่เข้าฝึก", "#6366F1", x + 203, y + 342),
    ]
    for val, lbl, col, sx, sy in stats:
        b.rect(sx, sy, 174, 74, p.surface, 16, stroke=p.border, filter_id="card_shadow")
        b.text(sx + 16, sy + 32, val, 16, col, 900)
        b.text(sx + 16, sy + 54, lbl, 10.5, p.muted, 500)

    b.text(x + 20, y + 440, "จัดการบัญชีและการตั้งค่า", 13, p.ink, 800)
    rows = [
        ("✏️  แก้ไขชื่อ-นามสกุล และอายุ", "อัปเดตข้อมูลโปรไฟล์ส่วนตัว"),
        ("🎨  เปลี่ยนวอลเปเปอร์หน้าฝึกคำศัพท์", "กำลังใช้: Sunset Horizon (มี 2 ธีม)"),
        ("📊  ดูประวัติการฝึกและคะแนนย้อนหลัง", "ฝึกแล้ว 14 ครั้ง · เฉลี่ย 82%"),
    ]
    ry = y + 452
    for rtitle, rsub in rows:
        b.rect(x + 16, ry, 361, 52, p.surface, 14, stroke=p.border)
        b.text(x + 32, ry + 23, rtitle, 12.5, p.ink, 800)
        b.text(x + 32, ry + 41, rsub, 10, p.muted, 500)
        b.text(x + 354, ry + 32, "›", 18, p.muted, 700, anchor="middle")
        ry += 58

    # Promova Comfort Reading Mode Row with iOS Toggle Switch
    b.rect(x + 16, y + 626, 361, 52, "#FAF6EE", 14, stroke="#E3DACB")
    b.text(x + 32, y + 649, "👁️  โหมดอ่านสบายตา (ครีมอุ่น + ตัวใหญ่)", 12, "#2B2620", 800)
    b.text(x + 32, y + 667, "ลดแสงจ้าและขยายระยะตัวอักษรให้อ่านง่าย (Comfort)", 9.5, "#665E53", 500)
    b.rect(x + 318, y + 640, 42, 24, "#CBD5E1", 12)
    b.circle(x + 330, y + 652, 9.5, "#FFFFFF")

    b.rect(x + 16, y + 692, 361, 46, "#FEF2F2", 14, stroke="#FECACA")
    b.text(x + 196.5, y + 720, "ออกจากระบบ", 13.5, p.crimson, 800, anchor="middle")

    p.draw_nav_bar(active_tab=3)


def render_svg_to_png_playwright(svg_path: Path, png_path: Path, width: int, height: int) -> None:
    from playwright.sync_api import sync_playwright

    html_content = (
        "<!doctype html><html lang='th'><head><meta charset='utf-8'>"
        "<style>html,body{margin:0;padding:0;line-height:0;overflow:hidden;background:#F4F5FB}"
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
    frames_dir = out_dir / "frames"
    if frames_dir.exists():
        shutil.rmtree(frames_dir)
    frames_dir.mkdir(parents=True)

    xs = [73, 540, 1007, 1474]
    ys = [150, 1070, 1990, 2910]
    board_groups = [
        ("board_1_auth_onboarding.png", 0),
        ("board_2_hub_and_vocab_crud.png", 1),
        ("board_3_practice_4_skills.png", 2),
        ("board_4_shop_and_settings.png", 3),
    ]
    with Image.open(master_png) as board:
        for idx, name in enumerate(names):
            r, c = divmod(idx, 4)
            crop = board.crop((xs[c], ys[r], xs[c] + 393, ys[r] + 852))
            crop.save(frames_dir / f"{name}.png", optimize=True)
        for bname, r in board_groups:
            row_crop = board.crop((24, ys[r] - 78, 1916, ys[r] + 862))
            row_crop.save(out_dir / bname, optimize=True)


def build_interactive_html(out_dir: Path, screens_meta: list[tuple[str, str]]) -> Path:
    """Create clickable 16-screen HTML prototype with bottom-tab bar, back button, and key CTAs."""
    fw, fh = 393, 852
    nav_tabs = [
        ("แท็บหมวดหมู่", "05_categories", 0, 774, 98, 64),
        ("แท็บเรียนรู้", "04_home_hub", 98, 774, 99, 64),
        ("แท็บร้านค้า", "15_motivational_shop", 197, 774, 98, 64),
        ("แท็บตั้งค่า", "16_profile_settings", 295, 774, 98, 64),
    ]
    hotspots: dict[str, list[tuple[str, str, int, int, int, int]]] = {
        "01_login": [
            ("เข้าสู่ระบบ", "04_home_hub", 36, 496, 321, 48),
            ("สมัครสมาชิกใหม่", "02_register", 24, 608, 345, 48),
            ("ตรวจสอบการยืนยันอีเมล", "03_verify_email", 60, 668, 273, 30),
        ],
        "02_register": [
            ("ย้อนกลับ", "@back", 16, 52, 48, 46),
            ("ส่งลิงก์ยืนยันทางอีเมล", "03_verify_email", 24, 528, 345, 52),
            ("กลับไปเข้าสู่ระบบ", "01_login", 24, 596, 345, 46),
        ],
        "03_verify_email": [
            ("ย้อนกลับ", "@back", 16, 52, 48, 46),
            ("ฉันยืนยันอีเมลแล้ว", "04_home_hub", 24, 514, 345, 52),
            ("ส่งอีเมลใหม่", "02_register", 24, 584, 345, 46),
            ("กลับหน้าเข้าสู่ระบบ", "01_login", 100, 644, 193, 30),
        ],
        "04_home_hub": [
            ("วอลเปเปอร์ปัจจุบัน", "15_motivational_shop", 34, 190, 325, 68),
            ("เริ่มฝึกคำศัพท์ A1", "09_practice_setup", 16, 500, 361, 68),
            ("คลังคำศัพท์ของฉัน", "05_categories", 16, 580, 174, 96),
            ("ประวัติการฝึก", "14_score_history", 203, 580, 174, 96),
            *nav_tabs,
        ],
        "05_categories": [
            ("เปิดคำ การท่องเที่ยว", "06_vocab_list", 284, 248, 80, 30),
            ("เปิดคำ อาหาร", "06_vocab_list", 284, 394, 80, 30),
            ("เปิดคำ สัตว์", "06_vocab_list", 284, 540, 80, 30),
            ("เปิดคำ ศัพท์ไอที", "06_vocab_list", 284, 686, 80, 30),
            *nav_tabs,
        ],
        "06_vocab_list": [
            ("ย้อนกลับ", "05_categories", 16, 52, 48, 46),
            ("เริ่มฝึกหมวดนี้", "10_quiz_meaning_wallpaper", 288, 56, 84, 36),
            ("เพิ่มคำศัพท์ด้วยตนเอง", "07_add_edit_word", 16, 164, 174, 38),
            ("ดึงชุดคำ A1 (API)", "08_datamuse_batch", 203, 164, 174, 38),
            ("แก้ไขคำ airport", "07_add_edit_word", 288, 234, 76, 28),
            ("แก้ไขคำ platform", "07_add_edit_word", 288, 352, 76, 28),
        ],
        "07_add_edit_word": [
            ("ย้อนกลับ", "06_vocab_list", 16, 52, 48, 46),
            ("บันทึกคำศัพท์", "06_vocab_list", 20, 522, 353, 54),
            ("ลบคำศัพท์นี้", "06_vocab_list", 20, 590, 353, 46),
        ],
        "08_datamuse_batch": [
            ("ย้อนกลับ", "06_vocab_list", 16, 52, 48, 46),
            ("บันทึก 4 คำที่เลือก", "06_vocab_list", 20, 706, 353, 54),
        ],
        "09_practice_setup": [
            ("ปิดชีต", "04_home_hub", 0, 40, 393, 90),
            ("เริ่มรอบการฝึก (10 ข้อ)", "10_quiz_meaning_wallpaper", 24, 732, 345, 54),
        ],
        "10_quiz_meaning_wallpaper": [
            ("ออก", "09_practice_setup", 16, 52, 70, 44),
            ("ไปฝึกพูดออกเสียงคำนี้", "11_speak_practice", 34, 716, 325, 48),
        ],
        "11_speak_practice": [
            ("ย้อนกลับ", "10_quiz_meaning_wallpaper", 16, 52, 48, 46),
            ("ไปต่อเกมเรียงคำ", "12_word_scramble", 20, 612, 353, 54),
            ("ข้ามขั้นตอนนี้", "12_word_scramble", 20, 682, 353, 44),
        ],
        "12_word_scramble": [
            ("ย้อนกลับ", "11_speak_practice", 16, 52, 48, 46),
            ("ตรวจสอบคำตอบและไปต่อ", "13_sentence_builder", 20, 616, 353, 54),
        ],
        "13_sentence_builder": [
            ("ย้อนกลับ", "12_word_scramble", 16, 52, 48, 46),
            ("ตรวจสอบประโยค", "14_score_history", 20, 610, 353, 54),
        ],
        "14_score_history": [
            ("ย้อนกลับ", "04_home_hub", 16, 52, 48, 46),
            ("ฝึกหมวดนี้อีกครั้ง", "10_quiz_meaning_wallpaper", 20, 626, 353, 54),
            ("กลับหน้าหลักเรียนรู้", "04_home_hub", 20, 696, 353, 46),
        ],
        "15_motivational_shop": [
            ("ทดลองดูบนหน้า Quiz", "10_quiz_meaning_wallpaper", 16, 216, 174, 216),
            *nav_tabs,
        ],
        "16_profile_settings": [
            ("แก้ไขชื่อ-นามสกุล", "02_register", 16, 452, 361, 52),
            ("เปลี่ยนวอลเปเปอร์", "15_motivational_shop", 16, 510, 361, 52),
            ("ประวัติการฝึก", "14_score_history", 16, 568, 361, 52),
            ("ออกจากระบบ", "01_login", 16, 692, 361, 46),
            *nav_tabs,
        ],
    }

    frames_dir = out_dir / "frames"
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
    proto_html = out_dir / "LexiQuest-Thesis-Prototype.html"
    proto_html.write_text(
        f"""<!doctype html>
<html lang="th">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>LexiQuest-Thesis · Definitive 16-Screen Prototype</title>
<style>
*{{box-sizing:border-box;font-family:'Noto Sans Thai',system-ui,sans-serif}}
body{{margin:0;background:#F4F5FB;color:#1F2441;min-height:100vh;display:flex;flex-direction:column;align-items:center;padding:18px;gap:14px}}
header{{max-width:980px;width:100%;background:#fff;border:1px solid #DADEEB;border-radius:18px;padding:12px 16px;display:flex;flex-wrap:wrap;gap:6px;align-items:center;box-shadow:0 4px 12px rgba(31,36,65,0.05)}}
header strong{{margin-right:8px;color:#3942AD}}
header button{{border:1px solid #DADEEB;background:#FBFBFE;color:#1F2441;border-radius:10px;padding:5px 10px;font-size:12px;cursor:pointer}}
header button:hover{{background:#EEF2FF;color:#3942AD;border-color:#3942AD}}
main{{width:393px;max-width:100%;background:#FBFBFE;border-radius:44px;overflow:hidden;box-shadow:0 20px 50px rgba(31,36,65,0.18);border:6px solid #CBD2E1;position:relative}}
section{{position:relative;aspect-ratio:393/852}}
img{{width:100%;height:100%;display:block}}
a{{position:absolute;border-radius:12px;transition:background .15s}}
a:hover{{background:rgba(57,66,173,0.12);outline:1.5px dashed rgba(57,66,173,0.55)}}
</style>
</head>
<body>
<header><strong>LexiQuest-Thesis · Definitive 16 Screens:</strong>{pills}</header>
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
</html>""",
        encoding="utf-8",
    )
    return proto_html


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    board = MasterBoard(width=1940, height=3860)

    board.text(73, 56, "LEXIQUEST THESIS · DEFINITIVE 16-SCREEN UNDERGRADUATE MASTER BLUEPRINT", 26, "#1F2441", 900)
    board.text(
        73, 84,
        "ถอดมาตรฐาน Porcelain Light M3 + iOS 18 จาก Definitive 2026 · คุมสเกล 100% ตามปริญญานิพนธ์ ป.ตรี (คำศัพท์ A1 · ฝึก 4 ทักษะ · แรงจูงใจ & ร้านค้าวอลเปเปอร์)",
        14, "#525B73", 500,
    )

    row_headers = [
        (106, "ROW 1: AUTHENTICATION & ERGONOMIC HOME HUB (การเข้าสู่ระบบ, ยืนยันอีเมล & หน้าหลักเรียนรู้ พร้อมวงแหวนความก้าวหน้า)"),
        (1026, "ROW 2: PERSONALIZED VOCABULARY STUDIO (คลังหมวดหมู่, รายการคำศัพท์, เพิ่ม/แก้ไขคำ และดึงคำศัพท์ A1 · UC-05 ถึง UC-07)"),
        (1946, "ROW 3: 4-SKILL VOCABULARY RETENTION LOOP (ตั้งค่าก่อนฝึก, Quiz วอลเปเปอร์กระจกฝ้า, ฝึกพูด STT/TTS & เรียงตัวอักษร · UC-08)"),
        (2866, "ROW 4: CONTEXTUAL SENTENCE, RESULTS & MOTIVATIONAL SYSTEM (เรียงประโยค Offline, สรุปผล/ประวัติ, ร้านค้าวอลเปเปอร์ & โปรไฟล์ · UC-08..10)"),
    ]
    for ry, rlabel in row_headers:
        board.text(73, ry, rlabel, 14, "#3942AD", 800)

    xs = [73, 540, 1007, 1474]
    ys = [150, 1070, 1990, 2910]

    screens = [
        ("01_login", "เข้าสู่ระบบ", "SCREEN 01", "UC-01 · ภาพ 4-1", "iOS 18 Centered Auth", draw_01_login),
        ("02_register", "สมัครสมาชิก", "SCREEN 02", "UC-02 · ภาพ 4-2", "2-Step Registration", draw_02_register),
        ("03_verify_email", "ยืนยันอีเมล", "SCREEN 03", "UC-03 · ภาพ 4-3", "Email Verification", draw_03_verify_email),
        ("04_home_hub", "หน้าหลักเรียนรู้", "SCREEN 04", "Home · ภาพ 4-5", "Sapphire Hub & Ring", draw_04_home_hub),
        ("05_categories", "คลังหมวดหมู่", "SCREEN 05", "UC-05/06 · ภาพ 4-6", "AllTCAS Catalog", draw_05_categories),
        ("06_vocab_list", "รายการคำศัพท์", "SCREEN 06", "UC-07-04 · ภาพ 4-8", "Search EN/TH + TTS", draw_06_vocab_list),
        ("07_add_edit_word", "เพิ่ม/แก้ไขคำศัพท์", "SCREEN 07", "UC-07-01/02 · 4-9", "Add & Edit Word", draw_07_add_edit_word),
        ("08_datamuse_batch", "ดึงชุดคำ A1", "SCREEN 08", "Datamuse · ภาพ 4-10", "Batch Select 1-50", draw_08_datamuse_batch),
        ("09_practice_setup", "ตั้งค่าก่อนฝึก", "SCREEN 09", "Mode · ภาพ 4-11/12", "AllTCAS Setup Sheet", draw_09_practice_setup_sheet),
        ("10_quiz_meaning_wallpaper", "Quiz วอลเปเปอร์", "SCREEN 10", "UC-08 · ภาพ 4-13/21", "Frosted Wallpaper Quiz", draw_10_quiz_meaning_wallpaper),
        ("11_speak_practice", "ฝึกออกเสียง", "SCREEN 11", "STT/TTS · ภาพ 4-15", "Acoustic Voice Check", draw_11_speak_practice),
        ("12_word_scramble", "เรียงตัวอักษร", "SCREEN 12", "Scramble · ภาพ 4-16", "Tactile 3D Keycaps", draw_12_word_scramble),
        ("13_sentence_builder", "เรียงประโยค", "SCREEN 13", "Context · ภาพ 4-17", "Offline A1 Sentence", draw_13_sentence_builder),
        ("14_score_history", "ผลลัพธ์และประวัติ", "SCREEN 14", "UC-08-03 · ภาพ 4-18", "Score & History Log", draw_14_score_and_history),
        ("15_motivational_shop", "ร้านค้ารางวัล", "SCREEN 15", "UC-10 · ภาพ 4-19", "Points & Stars Shop", draw_15_motivational_shop),
        ("16_profile_settings", "โปรไฟล์และตั้งค่า", "SCREEN 16", "UC-04/09 · ภาพ 4-20", "Profile & Wallpapers", draw_16_profile_settings),
    ]

    for idx, (_, _, code, badge, pillar, fn) in enumerate(screens):
        r, c = divmod(idx, 4)
        phone = PhoneScreen(board, xs[c], ys[r], code, badge, pillar)
        fn(phone)

    svg_path = OUT / "definitive-thesis-16-screens.svg"
    png_path = OUT / "definitive-thesis-16-screens.png"
    fc_path = OUT / "LexiQuest-Thesis.figcraft"

    svg_text = board.to_svg()
    svg_path.write_text(svg_text, encoding="utf-8")

    # Convert to native FigCraft (with normalized temp SVG fallback if needed)
    res = subprocess.run([CLI, "convert", str(svg_path), str(fc_path)], capture_output=True, encoding="utf-8")
    if res.returncode != 0:
        with tempfile.TemporaryDirectory(prefix="lq-svg-fc-") as td:
            clean_svg = Path(td) / "clean.svg"
            clean_svg.write_text(normalize_svg_for_figcraft(svg_text), encoding="utf-8")
            res2 = subprocess.run([CLI, "convert", str(clean_svg), str(fc_path)], capture_output=True, encoding="utf-8")
            if res2.returncode != 0:
                raise RuntimeError(f"figcraft-cli convert failed:\n1) {res.stderr}\n2) {res2.stderr}")
    info = subprocess.run([CLI, "info", str(fc_path)], capture_output=True, encoding="utf-8").stdout

    render_svg_to_png_playwright(svg_path, png_path, board.width, board.height)
    names = [s[0] for s in screens]
    slice_frames_and_build_boards(png_path, OUT, names)
    proto_html = build_interactive_html(OUT, [(s[0], s[1]) for s in screens])

    print("=== DEFINITIVE 16-SCREEN THESIS BLUEPRINT SUCCESS ===")
    print(info.strip()[:1200])
    print(f"Master PNG: {png_path} ({png_path.stat().st_size:,} bytes)")
    print(f"Native FigCraft: {fc_path} ({fc_path.stat().st_size:,} bytes)")
    print(f"Interactive Prototype: {proto_html} ({proto_html.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
