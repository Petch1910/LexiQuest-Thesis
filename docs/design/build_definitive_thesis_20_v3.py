#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LexiQuest-Thesis 2569 · VERSION 3 ("iOS 26 Spatial Liquid Glass · Serpentine Path · Live Pop-ups")
Strictly non-destructive: outputs only *_v3 / *-v3 artifacts alongside V1 and V2.

Reuses crisp vector helpers (EditorialBoard, draw_icon, draw_medallion, draw_lexi_mascot)
from build_definitive_thesis_20_v2.py without modifying V1 or V2.

Signature V3 Innovations:
  - Cool Alabaster (#F4F6FA) + Electric Cobalt (#2563EB) + Single-Layer Liquid Glass Chrome
  - Screen 04: Floating HUD Island + Expandable 2-Tile Bento Strip (OpenContainer ⤢) +
    Vertical Serpentine Learning Path + Live Anchored Node Preview Popover
  - Screen 07: wolt_modal_sheet Morphing Glass Word Detail rising over dimmed Vocab List
  - Screen 10: OverlayPortal Dynamic Island Combo Toast (x1.5 COMBO · +15 XP)
  - Screen 15: showGeneralDialog Glass Celebration Modal + Confetti + 3D Gold Medallion
  - Screen 16: OpenContainer Hero-Expanded Analytics Dashboard + 28-Day Streak Heatmap
  - Screen 18: Storefront with Floating Liquid Glass Quick-Confirm Shield Pop-up
"""
from __future__ import annotations

import base64
import html
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

OUT = Path(__file__).resolve().parent
if str(OUT) not in sys.path:
    sys.path.insert(0, str(OUT))

from build_definitive_thesis_20_v2 import (  # noqa: E402
    BOARD_H,
    BOARD_W,
    CLI,
    XS,
    YS,
    EditorialBoard,
    draw_icon,
    draw_lexi_mascot,
    draw_medallion,
    normalize_svg_for_figcraft,
    render_svg_to_png_playwright,
)


def init_v3_gradients(b: EditorialBoard) -> None:
    """Append V3 Electric Cobalt & Spatial Liquid Glass defs."""
    b.defs.append("""
    <linearGradient id="cobalt_cta" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#3B82F6"/>
        <stop offset="55%" stop-color="#2563EB"/>
        <stop offset="100%" stop-color="#1D4ED8"/>
    </linearGradient>
    <linearGradient id="cobalt_deep" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#1E3A8A"/>
        <stop offset="60%" stop-color="#172554"/>
        <stop offset="100%" stop-color="#0F172A"/>
    </linearGradient>
    <linearGradient id="alabaster_wash" x1="0%" y1="0%" x2="0%" y2="100%">
        <stop offset="0%" stop-color="#E7EEFA"/>
        <stop offset="48%" stop-color="#F0F4FA"/>
        <stop offset="100%" stop-color="#F4F6FA"/>
    </linearGradient>
    <linearGradient id="bar_cobalt" x1="0%" y1="0%" x2="0%" y2="100%">
        <stop offset="0%" stop-color="#60A5FA"/>
        <stop offset="100%" stop-color="#1D4ED8"/>
    </linearGradient>
    <filter id="glass_pop" x="-14%" y="-14%" width="128%" height="134%">
        <feDropShadow dx="0" dy="10" stdDeviation="16" flood-color="#0F172A" flood-opacity="0.16"/>
        <feDropShadow dx="0" dy="2" stdDeviation="4" flood-color="#2563EB" flood-opacity="0.08"/>
    </filter>
    """)


class PhoneV3:
    def __init__(self, board: EditorialBoard, x: float, y: float, sid: str, code: str, badge: str,
                 pillar: str, wash: bool = True) -> None:
        self.b = board
        self.x = x
        self.y = y
        self.w = 393
        self.h = 852
        self.sid = sid
        self.bg = "#F4F6FA"
        self.surface = "#FFFFFF"
        self.container = "#EAEFF7"
        self.ink = "#0F172A"
        self.muted = "#526078"
        self.brand = "#2563EB"
        self.brand_deep = "#1E3A8A"
        self.teal = "#0D9488"
        self.amber = "#D97706"
        self.coral = "#E11D48"
        self.violet = "#6D28D9"
        self._draw_shell(code, badge, pillar, wash)

    def _draw_shell(self, code: str, badge: str, pillar: str, wash: bool) -> None:
        self.b.rect(self.x, self.y - 34, 96, 22, "url(#cobalt_cta)", 6)
        self.b.text(self.x + 48, self.y - 19, code, 10, "#FFFFFF", 800, anchor="middle", latin_display=True)
        self.b.rect(self.x + 102, self.y - 34, 140, 22, "#DBEAFE", 6)
        self.b.text(self.x + 172, self.y - 19, badge, 9.6, self.brand_deep, 700, anchor="middle")
        self.b.rect(self.x + 248, self.y - 34, 145, 22, "#FEF3C7", 6)
        self.b.text(self.x + 320.5, self.y - 19, pillar, 9.4, "#B45309", 700, anchor="middle")

        self.b.rect(self.x - 4, self.y - 4, self.w + 8, self.h + 8, "#C6D0E0", 48, filter_id="phone_elev")
        self.b.rect(self.x, self.y, self.w, self.h, self.bg, 44, stroke="#BFCAD9", stroke_w=1.8)
        if wash:
            self.b.clip_open(f"v3w_{self.sid}", self.x + 1, self.y + 1, self.w - 2, self.h - 2, 43)
            self.b.rect(self.x, self.y, self.w, 250, "url(#alabaster_wash)")
            self.b.circle(self.x + 340, self.y + 34, 118, "#BFDBFE", opacity=0.22)
            self.b.circle(self.x + 46, self.y + 84, 92, "#99F6E4", opacity=0.14)
            self.b.clip_close()

    def draw_status_bar(self, dark_text: bool = True) -> None:
        fg = self.ink if dark_text else "#FFFFFF"
        self.b.text(self.x + 36, self.y + 25, "09:41", 12.8, fg, 700, anchor="middle", latin_display=True)
        self.b.rect(self.x + 136, self.y + 11, 120, 26, "#090D16", 13)
        self.b.circle(self.x + 238, self.y + 24, 4.5, "#1E293B")
        for i in range(4):
            bh = 4 + i * 2.5
            self.b.rect(self.x + 316 + i * 4, self.y + 26 - bh, 2.5, bh, fg, 1)
        self.b.path(f"M{self.x+338} {self.y+24} A6 6 0 0 1 {self.x+348} {self.y+24}", stroke=fg, stroke_w=2)
        self.b.rect(self.x + 355, self.y + 16, 22, 11, "none", 3, stroke=fg, stroke_w=1.5)
        self.b.rect(self.x + 357, self.y + 18, 15, 7, fg, 1.5)
        self.b.rect(self.x + 377, self.y + 19, 2, 5, fg, 1)
        self.b.rect(self.x + 126, self.y + 838, 140, 4.5, "#94A3B8" if dark_text else "rgba(255,255,255,0.55)", 2.2)

    def draw_glass_dock(self, active_tab: int = 1) -> None:
        """iOS 26 Detached Inset Floating Liquid Glass 4-Tab Capsule (16px inset)."""
        ny = self.y + self.h - 76
        self.b.rect(self.x + 16, ny, self.w - 32, 58, "rgba(255,255,255,0.78)", 29,
                    stroke="rgba(255,255,255,0.95)", stroke_w=1.6, filter_id="glass_pop")
        self.b.path(f"M{self.x+46} {ny+1.6} L{self.x+self.w-46} {ny+1.6}", stroke="#FFFFFF", stroke_w=2.0)
        tabs = ["หมวดหมู่", "เรียนรู้", "ร้านค้า", "ตั้งค่า"]
        dw = self.w - 32
        tw = dw / len(tabs)
        for idx, lbl in enumerate(tabs):
            tx = self.x + 16 + idx * tw + tw / 2
            is_act = idx == active_tab
            col = self.brand if is_act else self.muted
            if is_act:
                self.b.rect(tx - 34, ny + 6, 68, 46, "#DBEAFE", 23, stroke="#FFFFFF", stroke_w=1.2)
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
                   right_bg: str = "#DBEAFE", right_fg: str = "#1D4ED8",
                   dark: bool = False) -> None:
        bg = "rgba(255,255,255,0.14)" if dark else "rgba(255,255,255,0.82)"
        bd = "rgba(255,255,255,0.28)" if dark else "#FFFFFF"
        fg = "#FFFFFF" if dark else self.ink
        self.b.rect(self.x + 16, self.y + 52, 361, 46, bg, 23, stroke=bd, stroke_w=1.3,
                    filter_id="none" if dark else "card_elev")
        self.b.circle(self.x + 39, self.y + 75, 14, "rgba(255,255,255,0.16)" if dark else self.container)
        self.b.path(f"M{self.x+42} {self.y+70} L{self.x+36} {self.y+75} L{self.x+42} {self.y+80}", stroke=fg, stroke_w=2)
        self.b.text(self.x + 196.5, self.y + 80, title, 13.6, fg, 800, anchor="middle")
        if right_pill:
            pw = max(68, len(right_pill) * 6.8 + 20)
            self.b.rect(self.x + 367 - pw, self.y + 62, pw, 26, right_bg, 13)
            self.b.text(self.x + 367 - pw / 2, self.y + 79, right_pill, 9.8, right_fg, 800, anchor="middle")

    def tactile_btn(self, bx: float, by: float, bw: float, bh: float, label: str,
                    fill: str, lip: str, fg: str = "#FFFFFF", size: float = 13.5, radius: float = 18) -> None:
        self.b.rect(bx, by + 4, bw, bh, lip, radius)
        self.b.rect(bx, by, bw, bh, fill, radius)
        self.b.path(f"M{bx+radius} {by+1.2} L{bx+bw-radius} {by+1.2}", stroke="#FFFFFF", stroke_w=1.2, opacity=0.36)
        self.b.text(bx + bw / 2, by + bh / 2 + 4.8, label, size, fg, 800, anchor="middle")


def draw_expand_badge(b: EditorialBoard, cx: float, cy: float, col: str = "#526078") -> None:
    """Crisp corner-expand vector icon signaling OpenContainer Bento → Dashboard."""
    b.circle(cx, cy, 11, "#F1F5F9")
    b.path(f"M{cx-4} {cy+4} L{cx+4} {cy-4} M{cx+0.5} {cy-4} L{cx+4} {cy-4} L{cx+4} {cy-0.5} M{cx-0.5} {cy+4} L{cx-4} {cy+4} L{cx-4} {cy+0.5}",
           stroke=col, stroke_w=1.6)


# ==============================================================================
# ROW 1: AUTH & SIGNATURE V3 SPATIAL LIQUID GLASS HOME + LEARNING PATH
# ==============================================================================

def draw_01_login(p: PhoneV3) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    b.specular_card(x + 56, y + 54, 281, 28, 14, fill="rgba(255,255,255,0.82)")
    draw_icon(b, "sparkle", x + 78, y + 68, 13, p.brand, "#93C5FD")
    b.text(x + 206, y + 72, "iOS 26 Spatial · FSRS 5-Level", 10, p.brand_deep, 800, anchor="middle", latin_display=True)

    draw_lexi_mascot(b, x + 196.5, y + 146, scale=1.20, mood="happy")
    b.text(x + 196.5, y + 218, "LexiQuest", 32, p.ink, 900, anchor="middle", letter_spacing=-0.6, latin_display=True)
    b.text(x + 196.5, y + 241, "จำคำศัพท์แม่นขึ้น ด้วยเส้นทางการเรียนรู้มีชีวิต", 11.6, p.muted, 500, anchor="middle")

    b.specular_card(x + 20, y + 268, 353, 284, 28)
    b.text(x + 196.5, y + 302, "เข้าสู่ระบบบัญชีผู้เรียน", 15.8, p.ink, 900, anchor="middle")
    b.text(x + 196.5, y + 322, "ซิงค์เส้นทางฝึก ระดับความจำ และสตรีคอัตโนมัติ", 10.8, p.muted, 500, anchor="middle")

    b.text(x + 38, y + 352, "อีเมลผู้ใช้งาน", 10.8, p.muted, 700)
    b.rect(x + 36, y + 360, 321, 44, p.container, 14)
    b.text(x + 50, y + 387, "natapong@kmutnb.ac.th", 12.6, p.ink, 600, latin_display=True)

    b.text(x + 38, y + 424, "รหัสผ่าน", 10.8, p.muted, 700)
    b.rect(x + 36, y + 432, 321, 44, p.container, 14)
    b.text(x + 50, y + 459, "••••••••••••", 12.6, p.ink, 600)
    p.tactile_btn(x + 36, y + 492, 321, 46, "เข้าสู่ระบบ  →", "url(#cobalt_cta)", "#1E3A8A", size=14)

    b.path(f"M{x+46} {y+584} L{x+148} {y+584}", stroke="#CBD5E1", stroke_w=1)
    b.text(x + 196.5, y + 588, "ยังไม่มีบัญชี?", 11, p.muted, 600, anchor="middle")
    b.path(f"M{x+245} {y+584} L{x+347} {y+584}", stroke="#CBD5E1", stroke_w=1)

    b.specular_card(x + 24, y + 606, 345, 48, 18, fill="#DBEAFE")
    b.text(x + 196.5, y + 635, "สมัครสมาชิกใหม่ (2 ขั้นตอน)", 13, p.brand_deep, 800, anchor="middle")
    b.text(x + 196.5, y + 682, "ยังไม่ได้ยืนยันอีเมล? ตรวจสอบสถานะที่นี่", 11.2, p.muted, 600, anchor="middle")

    b.clip_open("v3_ls", x + 24, y + 712, 345, 90, 22)
    b.rect(x + 24, y + 712, 345, 90, "url(#cobalt_deep)", 22, filter_id="indigo_elev")
    b.circle(x + 332, y + 738, 44, "#3B82F6", opacity=0.28)
    b.clip_close()
    draw_icon(b, "lock", x + 48, y + 740, 15, "#FFFFFF", "#93C5FD")
    b.text(x + 64, y + 744, "Offline-First & ไร้โฆษณา 100%", 11.6, "#FFFFFF", 800)
    b.text(x + 42, y + 766, "• ทบทวน Golden Time และ FSRS 5 ระดับได้ทุกที่", 10, "#CBD5E1", 500)
    b.text(x + 42, y + 785, "• กดขยาย Bento Widget เป็น Dashboard เต็มจอได้ทันที", 10, "#99F6E4", 600)


def draw_02_register(p: PhoneV3) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("สมัครสมาชิกใหม่", "ขั้นที่ 1/2", "#DBEAFE", p.brand_deep)
    b.rect(x + 24, y + 114, 345, 6, "#E2E8F0", 3)
    b.rect(x + 24, y + 114, 172, 6, "url(#cobalt_cta)", 3)
    b.text(x + 24, y + 154, "สร้างบัญชีผู้เรียน", 21, p.ink, 900)
    b.text(x + 24, y + 176, "เริ่มต้นคลังคำศัพท์ A1 และเส้นทางการเรียนรู้ของคุณ", 11.6, p.muted, 500)

    b.specular_card(x + 20, y + 200, 353, 302, 26)
    fy = y + 228
    for lbl, val, is_lat in [
        ("อีเมลผู้ใช้งาน", "natapong@kmutnb.ac.th", True),
        ("รหัสผ่าน (อย่างน้อย 6 ตัวอักษร)", "••••••••••••", False),
        ("ยืนยันรหัสผ่านอีกครั้ง", "••••••••••••", False),
    ]:
        b.text(x + 38, fy, lbl, 11, p.muted, 700)
        b.rect(x + 36, fy + 8, 321, 44, p.container, 13)
        b.text(x + 50, fy + 35, val, 12.6, p.ink, 600, latin_display=is_lat)
        fy += 74

    b.rect(x + 36, y + 444, 321, 42, "#ECFDF5", 13)
    draw_icon(b, "check", x + 54, y + 465, 13, p.teal, p.teal)
    b.text(x + 68, y + 469, "ส่งลิงก์ยืนยันอัตโนมัติ ป้องกันบัญชีซ้ำซ้อน", 10.8, "#065F46", 700)

    p.tactile_btn(x + 24, y + 530, 345, 50, "ส่งลิงก์ยืนยันทางอีเมล  →", "url(#cobalt_cta)", "#1E3A8A")
    b.specular_card(x + 24, y + 598, 345, 46, 16)
    b.text(x + 196.5, y + 626, "มีบัญชีอยู่แล้ว? กลับไปเข้าสู่ระบบ", 12.5, p.muted, 700, anchor="middle")

    b.specular_card(x + 24, y + 670, 345, 114, 22, fill="#EFF6FF")
    draw_lexi_mascot(b, x + 76, y + 727, scale=0.80, mood="happy")
    b.text(x + 124, y + 714, "สวัสดี เราชื่อ Lexi", 13.5, p.brand_deep, 900)
    b.text(x + 124, y + 736, "จะคอยเตือนช่วง Golden Time", 10.8, p.ink, 600)
    b.text(x + 124, y + 754, "และเด้ง Pop-up ฉลองทุก milestone!", 10.8, p.muted, 500)


def draw_03_verify_email(p: PhoneV3) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("ยืนยันอีเมล", "ขั้นที่ 2/2", "#ECFDF5", p.teal)
    b.rect(x + 24, y + 114, 345, 6, "#E2E8F0", 3)
    b.rect(x + 24, y + 114, 345, 6, "url(#teal_accent)", 3)

    b.specular_card(x + 20, y + 150, 353, 354, 28)
    draw_lexi_mascot(b, x + 196.5, y + 226, scale=1.20, mood="cheering")
    b.rect(x + 118, y + 276, 157, 26, "#ECFDF5", 13)
    draw_icon(b, "check", x + 138, y + 289, 12, p.teal, p.teal)
    b.text(x + 204, y + 293, "ส่งลิงก์ยืนยันแล้ว", 10.8, "#065F46", 800, anchor="middle")
    b.text(x + 196.5, y + 334, "เช็กกล่องจดหมายของคุณ", 19, p.ink, 900, anchor="middle")
    b.text(x + 196.5, y + 360, "natapong@kmutnb.ac.th", 13.5, p.brand, 800, anchor="middle", latin_display=True)
    b.text(x + 196.5, y + 386, "กดลิงก์ในอีเมลเพื่อเริ่มเส้นทางการฝึก A1", 11.4, p.muted, 500, anchor="middle")
    b.text(x + 196.5, y + 404, "และปลดล็อก Golden Time + ภารกิจรายวัน", 11.4, p.muted, 500, anchor="middle")

    b.rect(x + 42, y + 428, 309, 52, "#FEF3C7", 15)
    draw_icon(b, "clock", x + 82, y + 448, 13, "#B45309", "#FDE68A")
    b.text(x + 204, y + 451, "สถานะ: รอการกดลิงก์ยืนยัน", 11.2, "#B45309", 800, anchor="middle")
    b.text(x + 196.5, y + 469, "ส่งลิงก์ใหม่ได้อีกใน 00:45 วินาที", 10, "#92400E", 600, anchor="middle")

    p.tactile_btn(x + 24, y + 532, 345, 52, "ฉันยืนยันอีเมลแล้ว — ไปต่อ  →", "url(#teal_accent)", "#065F46")
    b.specular_card(x + 24, y + 602, 345, 46, 16)
    b.text(x + 196.5, y + 630, "ส่งอีเมลยืนยันใหม่อีกครั้ง", 12.6, p.brand, 700, anchor="middle")
    b.text(x + 196.5, y + 680, "กลับสู่หน้าเข้าสู่ระบบ", 11.6, p.muted, 600, anchor="middle")


def draw_04_spatial_home_path(p: PhoneV3) -> None:
    """SIGNATURE V3 HOME: Floating Glass HUD Island + Expandable Bento Strip + Serpentine Path + Live Popover."""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()

    # SINGLE FLOATING LIQUID GLASS TOP HUD ISLAND
    b.rect(x + 16, y + 50, 361, 46, "rgba(255,255,255,0.78)", 23,
           stroke="#FFFFFF", stroke_w=1.5, filter_id="glass_pop")
    draw_lexi_mascot(b, x + 42, y + 73, scale=0.46, mood="happy")
    b.text(x + 64, y + 77, "Lv.4", 12, p.ink, 900, latin_display=True)

    # Compact telemetry chips inside top HUD
    draw_icon(b, "flame", x + 122, y + 73, 14, p.coral, "#FDE68A")
    b.text(x + 134, y + 77, "5", 12, p.coral, 900, latin_display=True)

    draw_icon(b, "star", x + 176, y + 73, 14, "#D97706", "#FEF08A")
    b.text(x + 188, y + 77, "53", 12, p.ink, 900, latin_display=True)

    draw_icon(b, "sparkle", x + 236, y + 73, 13.5, p.teal, "#99F6E4")
    b.text(x + 248, y + 77, "3", 12, p.ink, 900, latin_display=True)

    b.rect(x + 286, y + 60, 78, 26, "#FEF3C7", 13)
    draw_icon(b, "clock", x + 301, y + 73, 11.5, "#B45309", "#FDE68A")
    b.text(x + 334, y + 77, "7 รอ", 10, "#B45309", 800, anchor="middle")

    # COMPACT 2-TILE EXPANDABLE BENTO TELEMETRY STRIP (Hero-Expand → Screen 16 Dashboard!)
    # Left Tile: Golden Time Focus (Warm accent ring)
    b.specular_card(x + 16, y + 110, 174, 108, 24)
    draw_expand_badge(b, x + 172, y + 128, p.muted)
    b.circle(x + 48, y + 152, 21, "none", stroke="#FEF3C7", stroke_w=5)
    b.circle(x + 48, y + 152, 21, "none", stroke="url(#golden_focal)", stroke_w=5,
             stroke_dash="92, 136", transform=f"rotate(-90 {x+48} {y+152})")
    b.text(x + 48, y + 157, "7", 14, "#C2410C", 900, anchor="middle", latin_display=True)
    b.text(x + 78, y + 148, "Golden Time", 11.6, p.ink, 900, latin_display=True)
    b.text(x + 78, y + 165, "ทวนด่วน ~2 น.", 9.8, "#D97706", 700)
    b.text(x + 28, y + 201, "แตะเพื่อทบทวนทันที →", 9.6, "#C2410C", 800)

    # Right Tile: Mini Retention Bento (Tap ⤢ → OpenContainer Full Dashboard!)
    b.specular_card(x + 203, y + 110, 174, 108, 24)
    draw_expand_badge(b, x + 359, y + 128, p.brand)
    b.text(x + 217, y + 132, "WMR 68%", 15, p.ink, 900, latin_display=True)
    b.text(x + 217, y + 148, "กดขยายดู Dashboard", 9.2, p.brand, 700)
    # 7-day mini spark dots/bars
    for di, (dh, met) in enumerate([(14, True), (22, True), (10, False), (26, True), (18, True), (28, True), (20, True)]):
        b.rect(x + 219 + di * 20, y + 194 - dh, 11, dh, "url(#bar_cobalt)" if met else "#CBD5E1", 4)
    b.text(x + 217, y + 208, "จ   อ   พ  พฤ  ศ   ส  อา", 7.8, p.muted, 600)

    # SERPENTINE LEARNING PATH (Duolingo + Kinnu Spatial Focus Canvas)
    b.text(x + 24, y + 246, "เส้นทางการเรียนรู้ (A1 Path)", 13.5, p.ink, 900)
    b.rect(x + 266, y + 229, 111, 24, "#DBEAFE", 12)
    b.text(x + 321.5, y + 245, "บทที่ 2 จาก 5", 9.8, p.brand_deep, 800, anchor="middle")

    # Dotted curved path spine
    b.path(f"M{x+132} {y+308} Q{x+196} {y+370} {x+124} {y+420} Q{x+60} {y+470} {x+156} {y+570} Q{x+240} {y+630} {x+196} {y+706}",
           stroke="#CBD5E1", stroke_w=5, stroke_dash="10,10")

    # Node 1: Completed (Travel)
    b.circle(x + 132, y + 308, 36, "#ECFDF5")
    b.circle(x + 132, y + 312, 28, "#065F46")
    b.circle(x + 132, y + 308, 28, "url(#teal_accent)")
    draw_icon(b, "plane", x + 132, y + 308, 22, "#FFFFFF", "#CCFBF1")
    b.rect(x + 178, y + 292, 134, 34, p.surface, 14, filter_id="card_elev")
    b.text(x + 190, y + 307, "การท่องเที่ยว", 11, p.ink, 800)
    b.text(x + 190, y + 321, "จำแม่น 9/12 คำ ✓", 9.2, p.teal, 700)

    # Node 2: ACTIVE FOCUS (Food) with glowing cobalt halo
    b.circle(x + 124, y + 422, 44, "#93C5FD", opacity=0.35)
    b.circle(x + 124, y + 422, 35, "none", stroke="#2563EB", stroke_w=4,
             stroke_dash="160, 230", transform=f"rotate(-90 {x+124} {y+422})")
    b.circle(x + 124, y + 426, 28, "#1E3A8A")
    b.circle(x + 124, y + 422, 28, "url(#cobalt_cta)")
    draw_icon(b, "food", x + 124, y + 422, 22, "#FFFFFF", "#FEF08A")

    # LIVE ANCHORED LIQUID GLASS NODE PREVIEW POPOVER (Zero jarring full-page push!)
    b.path(f"M{x+164} {y+424} L{x+182} {y+412} L{x+182} {y+436} Z", fill="rgba(255,255,255,0.92)")
    b.rect(x + 176, y + 368, 200, 142, "rgba(255,255,255,0.92)", 22,
           stroke="#FFFFFF", stroke_w=1.8, filter_id="glass_pop")
    b.rect(x + 190, y + 382, 74, 20, "#DBEAFE", 10)
    b.text(x + 227, y + 395, "กำลังเรียน", 9, p.brand_deep, 800, anchor="middle")
    b.text(x + 362, y + 396, "~3 น.", 9.8, p.muted, 700, anchor="end")
    b.text(x + 190, y + 422, "อาหาร (Food)", 14.5, p.ink, 900)
    b.text(x + 190, y + 440, "10 คำ · รอทวน 2 คำ", 10, p.muted, 600)
    p.tactile_btn(x + 190, y + 454, 172, 42, "เริ่มบทเรียน  →", "url(#cobalt_cta)", "#1E3A8A", size=12, radius=14)

    # Node 3: Next (Animals)
    b.circle(x + 156, y + 572, 32, "#FFFFFF", stroke="#CBD5E1", stroke_w=2)
    draw_icon(b, "paw", x + 156, y + 572, 20, "#64748B", "#CBD5E1")
    b.rect(x + 200, y + 556, 132, 34, p.surface, 14, filter_id="card_elev")
    b.text(x + 212, y + 571, "สัตว์ (Animals)", 10.8, p.ink, 800)
    b.text(x + 212, y + 585, "10 คำ · ถัดไป", 9.2, p.muted, 600)

    # Node 4: Peeking underneath Liquid Glass Dock (Shows depth scrolling!)
    b.circle(x + 196, y + 706, 30, "#F1F5F9", stroke="#CBD5E1", stroke_w=2)
    draw_icon(b, "code", x + 196, y + 706, 18, "#64748B", "#CBD5E1")
    b.text(x + 196, y + 750, "ศัพท์ไอทีของฉัน", 9.8, p.muted, 700, anchor="middle")

    # Floating Liquid Glass 4-Tab Dock over the path!
    p.draw_glass_dock(active_tab=1)


# ==============================================================================
# ROW 2: VOCAB STUDIO & MORPHING WORD DETAIL SHEET (wolt_modal_sheet)
# ==============================================================================

def draw_05_categories(p: PhoneV3) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    b.rect(x + 16, y + 54, 266, 44, "rgba(255,255,255,0.82)", 22, stroke="#FFFFFF", stroke_w=1.4, filter_id="card_elev")
    draw_icon(b, "search", x + 38, y + 76, 15, p.muted, "#94A3B8")
    b.text(x + 56, y + 81, "ค้นหาหมวดหมู่คำศัพท์...", 11.6, p.muted, 500)
    b.rect(x + 290, y + 54, 87, 44, "url(#cobalt_cta)", 22)
    b.text(x + 333.5, y + 80, "+ เพิ่มหมวด", 11, "#FFFFFF", 800, anchor="middle")

    cx = x + 16
    for lbl, sel in [("ทั้งหมด (6)", True), ("เรียนแล้ว (3)", False), ("สร้างเอง (1)", False)]:
        cw = len(lbl) * 7.2 + 24
        b.rect(cx, y + 112, cw, 30, "url(#cobalt_deep)" if sel else "#FFFFFF", 15,
               filter_id="none" if sel else "card_elev")
        b.text(cx + cw / 2, y + 131, lbl, 10.6, "#FFFFFF" if sel else p.ink, 700, anchor="middle")
        cx += cw + 8

    dy = y + 156
    for title, desc, ico, ibg, ifg, isec, cnt, badge, done, total in [
        ("การท่องเที่ยว (Travel)", "สนามบิน โรงแรม การเดินทาง A1", "plane", "#DBEAFE", p.brand_deep, "#60A5FA", "12 คำ", "รอทวน 3", 9, 12),
        ("อาหาร (Food)", "เมนูอาหาร เครื่องดื่ม รสชาติ", "food", "#FEF3C7", "#B45309", "#FBBF24", "10 คำ", "รอทวน 2", 6, 10),
        ("สัตว์ (Animals)", "สัตว์เลี้ยงและสัตว์ป่าพื้นฐาน", "paw", "#CCFBF1", p.teal, "#5EEAD4", "10 คำ", "รอทวน 2", 4, 10),
        ("ศัพท์ไอทีของฉัน", "หมวดสร้างเอง · แก้ชื่อ/ลบได้", "code", "#EDE9FE", p.violet, "#C4B5FD", "6 คำ", "สร้างเอง", 2, 6),
    ]:
        b.specular_card(x + 16, dy, 361, 132, 24)
        b.rect(x + 30, dy + 16, 48, 48, ibg, 16)
        draw_icon(b, ico, x + 54, dy + 40, 22, ifg, isec)
        b.text(x + 90, dy + 35, title, 14, p.ink, 900)
        b.text(x + 90, dy + 54, desc, 10.4, p.muted, 500)
        b.rect(x + 30, dy + 74, 58, 22, p.container, 8)
        b.text(x + 59, dy + 89, cnt, 9.8, p.ink, 700, anchor="middle")
        b.rect(x + 94, dy + 74, 68, 22, ibg, 8)
        b.text(x + 128, dy + 89, badge, 9.8, ifg, 800, anchor="middle")
        seg_x = x + 30
        for col in ["#0D9488", "#2563EB", "#F59E0B", "#FB7185", "#CBD5E1"]:
            b.rect(seg_x, dy + 108, 30, 5.5, col, 2.8)
            seg_x += 34
        b.text(x + 200, dy + 114, f"{done}/{total}", 9.5, p.muted, 700, latin_display=True)
        b.rect(x + 236, dy + 93, 54, 28, p.container, 14)
        b.text(x + 263, dy + 111, "แก้ไข", 10.4, p.muted, 700, anchor="middle")
        b.rect(x + 296, dy + 93, 68, 28, ifg, 14)
        b.text(x + 330, dy + 111, "เปิด →", 10.4, "#FFFFFF", 800, anchor="middle")
        dy += 146

    p.draw_glass_dock(active_tab=0)


def draw_06_vocab_list(p: PhoneV3) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("การท่องเที่ยว (12 คำ)", "เริ่มฝึก →", "#CCFBF1", p.teal)

    b.specular_card(x + 16, y + 110, 361, 42, 21)
    draw_icon(b, "search", x + 38, y + 131, 14.5, p.muted, "#94A3B8")
    b.text(x + 56, y + 136, "ค้นหาคำศัพท์ EN / TH หรือระดับ FSRS...", 11.2, p.muted, 500)

    b.rect(x + 16, y + 164, 174, 38, "url(#cobalt_cta)", 16)
    b.text(x + 103, y + 188, "+ เพิ่มคำศัพท์เอง", 11.6, "#FFFFFF", 800, anchor="middle")
    b.specular_card(x + 203, y + 164, 174, 38, 16)
    draw_icon(b, "sparkle", x + 228, y + 183, 13, p.brand, "#93C5FD")
    b.text(x + 298, y + 188, "ดึงชุดคำ A1 (API)", 11.4, p.brand, 800, anchor="middle")

    pos_colors = {"noun": ("#DBEAFE", p.brand_deep), "verb": ("#CCFBF1", p.teal)}
    wy = y + 216
    for en, ipa, th, pos, lv, due in [
        ("airport", "/ˈeə.pɔːt/", "สนามบิน", "noun", 4, "ทวนอีก 6 วัน"),
        ("platform", "/ˈplæt.fɔːm/", "ชานชาลา", "noun", 3, "ทวนอีก 2 วัน"),
        ("ticket", "/ˈtɪk.ɪt/", "ตั๋วโดยสาร", "noun", 5, "จำแม่นถาวร"),
        ("travel", "/ˈtræv.əl/", "เดินทาง", "verb", 2, "Golden Time"),
        ("luggage", "/ˈlʌɡ.ɪdʒ/", "กระเป๋าเดินทาง", "noun", 1, "คำใหม่"),
    ]:
        pbg, pfg = pos_colors.get(pos, ("#DBEAFE", p.brand_deep))
        b.specular_card(x + 16, wy, 361, 108, 22)
        b.text(x + 32, wy + 29, en, 17, p.ink, 900, latin_display=True)
        b.rect(x + 118, wy + 13, 46, 20, pbg, 8)
        b.text(x + 141, wy + 26.5, pos, 9.6, pfg, 800, anchor="middle", latin_display=True)
        for di in range(5):
            b.circle(x + 180 + di * 10, wy + 23, 3.5, pfg if di < lv else "#E2E8F0")
        b.text(x + 232, wy + 26.5, f"Lv.{lv}", 9.5, pfg, 800, latin_display=True)
        b.text(x + 32, wy + 54, f"{th}  ·  {ipa}", 11.8, p.ink, 600)
        b.text(x + 32, wy + 79, f"● {due}  ·  แตะเปิด Morph Sheet", 9.8,
               "#D97706" if due == "Golden Time" else p.muted, 700 if due == "Golden Time" else 500)
        b.circle(x + 274, wy + 31, 15, "#CCFBF1")
        draw_icon(b, "speaker", x + 274, wy + 31, 14, p.teal, "#5EEAD4")
        b.rect(x + 298, wy + 18, 66, 26, p.container, 10)
        b.text(x + 331, wy + 35, "แก้ไข", 10, p.brand_deep, 700, anchor="middle")
        b.rect(x + 298, wy + 56, 66, 26, "#FFF1F2", 10)
        b.text(x + 331, wy + 73, "ลบ", 10, p.coral, 700, anchor="middle")
        wy += 120


def draw_07_word_detail_morph(p: PhoneV3) -> None:
    """SIGNATURE V3: wolt_modal_sheet Morphing Glass Word Detail rising over dimmed Vocab List."""
    b, x, y = p.b, p.x, p.y
    b.clip_open("v3_s07", x + 1, y + 1, p.w - 2, p.h - 2, 43)
    b.rect(x, y, p.w, p.h, "#0F172A", 0, opacity=0.42)
    b.clip_close()
    p.draw_status_bar(dark_text=False)

    # Peeking blurred parent title for spatial continuity
    b.text(x + 196.5, y + 74, "การท่องเที่ยว (12 คำ)", 13, "#FFFFFF", 700, anchor="middle", opacity=0.72)

    # Morphing Sheet Container (Sticky Action Bar pattern!)
    b.specular_card(x + 8, y + 102, 377, 728, 32, fill="rgba(255,255,255,0.97)")
    b.rect(x + 170, y + 114, 52, 5, "#CBD5E1", 2.5)
    b.rect(x + 24, y + 132, 134, 22, "#DBEAFE", 11)
    b.text(x + 91, y + 146.5, "wolt_modal_sheet", 9, p.brand_deep, 800, anchor="middle", latin_display=True)
    b.circle(x + 356, y + 142, 14, p.container)
    b.text(x + 356, y + 147, "✕", 11, p.muted, 800, anchor="middle")

    # Hero word card inside sheet
    b.clip_open("v3_wd", x + 22, y + 166, 349, 174, 24)
    b.rect(x + 22, y + 166, 349, 174, "url(#cobalt_deep)", 24, filter_id="indigo_elev")
    b.circle(x + 338, y + 196, 72, "#3B82F6", opacity=0.28)
    b.clip_close()
    b.rect(x + 38, y + 182, 52, 21, "rgba(255,255,255,0.18)", 10.5)
    b.text(x + 64, y + 196, "noun", 10, "#FFFFFF", 800, anchor="middle", latin_display=True)
    b.text(x + 196.5, y + 242, "air · port", 38, "#FFFFFF", 900, anchor="middle", latin_display=True)
    b.text(x + 196.5, y + 268, "/ˈeə.pɔːt/  ·  สนามบิน", 13.5, "#DBEAFE", 700, anchor="middle")
    for bx_s, lbl in [(x + 86, "เสียง US"), (x + 202, "เสียง UK")]:
        b.rect(bx_s, y + 288, 102, 34, "rgba(255,255,255,0.16)", 17)
        draw_icon(b, "speaker", bx_s + 24, y + 305, 13.5, "#FFFFFF", "#99F6E4")
        b.text(bx_s + 60, y + 309, lbl, 11, "#FFFFFF", 800, anchor="middle")

    # FSRS 5-Level Gauge
    b.rect(x + 22, y + 356, 349, 106, p.container, 20)
    b.text(x + 38, y + 381, "ความจำ FSRS (ระดับ 4 / 5)", 12.2, p.ink, 900)
    b.text(x + 355, y + 381, "อีก 6 วันทวน", 10, p.teal, 800, anchor="end")
    gx = x + 38
    for lv, col, active in [(1, "#CBD5E1", True), (2, "#FB7185", True), (3, "#FBBF24", True), (4, "#2563EB", True), (5, "#0D9488", False)]:
        b.rect(gx, y + 396, 56, 10, col if active else "#FFFFFF", 5)
        b.text(gx + 28, y + 422, f"Lv.{lv}", 9.2, col if active else p.muted, 700, anchor="middle", latin_display=True)
        gx += 64
    b.text(x + 38, y + 446, "Stability 6.4d  ·  Recall 94%  ·  ถูกต่อเนื่อง 4 ครั้ง", 9.8, p.muted, 600, latin_display=True)

    # Lemma Chips
    b.text(x + 24, y + 488, "ตระกูลคำศัพท์ & รูปผัน (Lemma)", 11.8, p.ink, 800)
    lx = x + 22
    for wlbl, wbg, wfg in [("airport (n)", "#DBEAFE", p.brand_deep), ("airports (pl)", "#EDE9FE", p.violet), ("airline (n)", "#CCFBF1", p.teal)]:
        b.rect(lx, y + 500, 109, 34, wbg, 12)
        b.text(lx + 54.5, y + 521, wlbl, 10.6, wfg, 800, anchor="middle", latin_display=True)
        lx += 119

    # Context Example
    b.rect(x + 22, y + 550, 349, 98, "#FFFBEB", 20)
    draw_icon(b, "bulb", x + 46, y + 574, 15, "#B45309", "#FDE68A")
    b.text(x + 62, y + 578, "ประโยคตัวอย่างระดับ A1", 11.5, "#B45309", 800)
    b.text(x + 38, y + 608, "We arrive at the airport at 8 AM.", 14, p.ink, 800, latin_display=True)
    b.text(x + 38, y + 631, "พวกเราถึงสนามบินเวลา 8 โมงเช้า", 11.4, p.muted, 500)

    # Longdo external link
    b.rect(x + 22, y + 662, 349, 48, "#EFF6FF", 16)
    draw_icon(b, "book", x + 46, y + 686, 15, p.brand, "#93C5FD")
    b.text(x + 62, y + 690, "เปิดดูความหมายเพิ่มใน Longdo Dict", 11.6, p.brand_deep, 800)
    b.text(x + 354, y + 691, "↗", 15, p.brand, 800, anchor="middle")

    # Sticky Action Bar CTA
    p.tactile_btn(x + 22, y + 730, 349, 50, "ฝึกคำนี้ทันที (Flashcard / Quiz)  →", "url(#cobalt_cta)", "#1E3A8A")


def draw_08_add_edit_import(p: PhoneV3) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("เพิ่ม / ดึงชุดคำศัพท์", "Travel")
    b.specular_card(x + 16, y + 110, 361, 44, 16, fill=p.container)
    b.rect(x + 20, y + 114, 176, 36, "url(#cobalt_cta)", 13)
    b.text(x + 108, y + 136, "เพิ่ม / แก้ไขคำเอง", 11.4, "#FFFFFF", 800, anchor="middle")
    b.text(x + 286, y + 136, "ดึง API (1–50 คำ)", 11.4, p.muted, 700, anchor="middle")

    b.specular_card(x + 16, y + 168, 361, 254, 24)
    b.text(x + 34, y + 196, "ข้อมูลคำศัพท์ภาษาอังกฤษ", 10.8, p.muted, 700)
    b.rect(x + 32, y + 204, 329, 42, p.container, 13, stroke=p.brand, stroke_w=1.4)
    b.text(x + 46, y + 230, "passport", 13.8, p.ink, 800, latin_display=True)
    b.text(x + 34, y + 266, "ความหมายภาษาไทย (แปลอัตโนมัติ / แก้เองได้)", 10.8, p.muted, 700)
    b.rect(x + 32, y + 274, 329, 42, p.container, 13)
    b.text(x + 46, y + 300, "หนังสือเดินทาง", 13.4, p.ink, 600)
    b.text(x + 34, y + 336, "ชนิดคำ (POS Color-Coding)", 10.8, p.muted, 700)
    cx = x + 32
    for lbl, cbg, cfg in [("noun", p.brand, "#FFFFFF"), ("verb", "#CCFBF1", p.teal),
                          ("adj", "#FEF3C7", "#B45309"), ("adv", "#EDE9FE", p.violet)]:
        b.rect(cx, y + 346, 76, 32, cbg, 10)
        b.text(cx + 38, y + 366, lbl, 11, cfg, 800, anchor="middle", latin_display=True)
        cx += 84
    b.text(x + 34, y + 404, "ตรวจคำซ้ำอัตโนมัติ  ·  Offline A1 Template", 10, p.teal, 700)
    p.tactile_btn(x + 16, y + 436, 361, 48, "บันทึกคำศัพท์ลงหมวดหมู่  →", "url(#cobalt_cta)", "#1E3A8A")

    draw_icon(b, "sparkle", x + 30, y + 514, 14, p.brand, "#93C5FD")
    b.text(x + 44, y + 518, "แนะนำจาก Datamuse API (ติ๊กเพิ่มพร้อมกันได้)", 11.8, p.ink, 800)
    b.specular_card(x + 16, y + 530, 361, 186, 22)
    for idx, (en, th, pos, chk) in enumerate([
        ("luggage", "กระเป๋าเดินทาง", "noun", True),
        ("boarding", "การขึ้นเครื่อง", "noun", True),
        ("flight", "เที่ยวบิน", "noun", False),
    ]):
        iy = y + 544 + idx * 56
        b.rect(x + 30, iy, 333, 46, "#DBEAFE" if chk else p.container, 13)
        b.rect(x + 42, iy + 13, 20, 20, p.brand if chk else "#FFFFFF", 6)
        if chk:
            draw_icon(b, "check", x + 52, iy + 23, 12, "#FFFFFF", "#FFFFFF")
        b.text(x + 74, iy + 23, en, 13.2, p.ink, 800, latin_display=True)
        b.text(x + 74, iy + 39, f"{th} · {pos}", 10, p.muted, 500)

    b.specular_card(x + 16, y + 730, 361, 56, 18, fill="#EFF6FF")
    draw_icon(b, "book", x + 42, y + 758, 16, p.brand, "#93C5FD")
    b.text(x + 58, y + 754, "เช็กคำอ่าน / ตัวอย่างเพิ่มใน Longdo Dict", 11.6, p.brand_deep, 800)
    b.text(x + 58, y + 772, "timeout 5s + fallback ไป A1 Bank ออฟไลน์อัตโนมัติ", 9.6, p.muted, 500)


# ==============================================================================
# ROW 3: FLASHCARD SWIPE + DYNAMIC ISLAND TOAST & PRACTICE
# ==============================================================================

def draw_09_practice_setup(p: PhoneV3) -> None:
    b, x, y = p.b, p.x, p.y
    b.clip_open("v3_s09", x + 1, y + 1, p.w - 2, p.h - 2, 43)
    b.rect(x, y, p.w, 175, "#0F172A", 0, opacity=0.45)
    b.clip_close()
    p.draw_status_bar(dark_text=False)
    b.specular_card(x + 1, y + 120, p.w - 2, 712, 32)
    b.rect(x + 170, y + 132, 52, 5, "#CBD5E1", 2.5)
    b.rect(x + 126, y + 838, 140, 4.5, "#94A3B8", 2.2)

    b.text(x + 24, y + 172, "ตั้งค่าก่อนเริ่มฝึกคำศัพท์", 18.5, p.ink, 900)
    b.text(x + 24, y + 194, "เลือกแหล่งคำศัพท์ หมวดหมู่ และโหมดการฝึก", 11, p.muted, 500)

    b.text(x + 24, y + 228, "1. แหล่งคำศัพท์", 12, p.ink, 800)
    for idx, (ttl, dsc, sel) in enumerate([
        ("คิว Golden Time (FSRS แนะนำ)", "7 คำที่กำลังจะลืม · ประหยัดเวลา 30%", True),
        ("คลังคำศัพท์ส่วนตัว / A1", "เลือกหมวดที่ต้องการฝึก (ขั้นต่ำ 5 คำ)", False),
    ]):
        my = y + 240 + idx * 66
        b.rect(x + 24, my, 345, 58, "#FFFBEB" if sel else p.container, 16,
               stroke="#F59E0B" if sel else "none", stroke_w=1.5)
        b.circle(x + 46, my + 29, 8.5, "#F59E0B" if sel else "#FFFFFF", stroke="#F59E0B" if sel else "#CBD5E1", stroke_w=2)
        if sel:
            b.circle(x + 46, my + 29, 3.2, "#FFFFFF")
        b.text(x + 66, my + 25, ttl, 12.4, p.ink, 800)
        b.text(x + 66, my + 43, dsc, 9.8, "#92400E" if sel else p.muted, 600)

    b.text(x + 24, y + 394, "2. เลือกหมวดหมู่", 12, p.ink, 800)
    for idx, (cname, ccnt, sel) in enumerate([
        ("การท่องเที่ยว (Travel)", "12 คำ · รอทวน 3", True),
        ("อาหาร (Food)", "10 คำ · รอทวน 2", False),
        ("สัตว์ (Animals)", "10 คำ · รอทวน 2", False),
    ]):
        cy = y + 406 + idx * 54
        b.rect(x + 24, cy, 345, 46, "#CCFBF1" if sel else p.container, 14, stroke=p.teal if sel else "none", stroke_w=1.4)
        b.text(x + 40, cy + 21, cname, 12.2, p.ink, 800)
        b.text(x + 40, cy + 37, ccnt, 9.8, p.teal if sel else p.muted, 600)
        if sel:
            b.rect(x + 298, cy + 11, 56, 24, p.teal, 12)
            b.text(x + 326, cy + 27, "เลือกอยู่", 9.6, "#FFFFFF", 800, anchor="middle")

    b.text(x + 24, y + 586, "3. เลือกโหมดการฝึก (ประมาณเวลา)", 12, p.ink, 800)
    b.rect(x + 24, y + 598, 166, 110, "url(#cobalt_cta)", 22, filter_id="indigo_elev")
    b.rect(x + 87, y + 612, 40, 40, "rgba(255,255,255,0.18)", 13)
    draw_icon(b, "cards", x + 107, y + 632, 20, "#FFFFFF", "#BFDBFE")
    b.text(x + 107, y + 670, "Flashcard ปัดการ์ด", 11.8, "#FFFFFF", 900, anchor="middle")
    b.text(x + 107, y + 688, "Quizlet Swipe · ~1 นาที", 9.6, "#DBEAFE", 600, anchor="middle")

    b.specular_card(x + 203, y + 598, 166, 110, 22, fill="#ECFDF5")
    b.rect(x + 266, y + 612, 40, 40, "#CCFBF1", 13)
    draw_icon(b, "target", x + 286, y + 632, 20, p.teal, "#5EEAD4")
    b.text(x + 286, y + 670, "ฝึกครบ 4 ทักษะ", 11.8, p.teal, 900, anchor="middle")
    b.text(x + 286, y + 688, "ทาย·พูด·สะกด · ~3 น.", 9.6, p.muted, 600, anchor="middle")

    p.tactile_btn(x + 24, y + 730, 345, 52, "เริ่มรอบการฝึก (7 คำ · ~1 นาที)  →", "url(#golden_focal)", "#B45309")


def draw_10_flashcard_swipe(p: PhoneV3) -> None:
    """SIGNATURE V3: OverlayPortal Dynamic Island Combo Toast floating over Swipe Deck."""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()

    # OVERLAY PORTAL: DYNAMIC ISLAND EXPANDED COMBO TOAST!
    b.rect(x + 42, y + 48, 309, 52, "#0F172A", 26, stroke="rgba(255,255,255,0.18)", stroke_w=1, filter_id="glass_pop")
    b.circle(x + 70, y + 74, 15, "rgba(251,191,36,0.22)")
    draw_icon(b, "flame", x + 70, y + 74, 16, "#FBBF24", "#FEF08A")
    b.text(x + 96, y + 70, "x1.5 COMBO!  ตอบถูกต่อเนื่อง 4 ข้อ", 11.2, "#FFFFFF", 900, latin_display=True)
    b.text(x + 96, y + 87, "OverlayPortal · AnimatedContainer Toast", 8.8, "#94A3B8", 500, latin_display=True)
    b.rect(x + 282, y + 61, 56, 26, "#10B981", 13)
    b.text(x + 310, y + 78, "+15 XP", 9.8, "#FFFFFF", 900, anchor="middle", latin_display=True)

    b.rect(x + 24, y + 116, 345, 6, "#E2E8F0", 3)
    b.rect(x + 24, y + 116, 138, 6, "url(#cobalt_cta)", 3)

    b.rect(x + 20, y + 140, 128, 28, "#FFF1F2", 14)
    b.text(x + 84, y + 158, "← ปัดซ้าย: ทวนใหม่", 10, p.coral, 800, anchor="middle")
    b.rect(x + 245, y + 140, 128, 28, "#CCFBF1", 14)
    b.text(x + 309, y + 158, "ปัดขวา: จำได้แล้ว →", 10, p.teal, 800, anchor="middle")

    b.rect(x + 48, y + 202, 297, 360, "#DBEAFE", 30, transform=f"rotate(-4 {x+196.5} {y+382})")
    b.rect(x + 38, y + 198, 317, 368, "#EFF6FF", 30, transform=f"rotate(-1.8 {x+196.5} {y+382})")

    b.group_open(transform=f"rotate(2.2 {x+196.5} {y+382})")
    b.rect(x + 30, y + 194, 333, 384, p.surface, 30, stroke="#10B981", stroke_w=2.4, filter_id="glass_pop")
    b.rect(x + 30, y + 194, 333, 12, "url(#teal_accent)", 6)
    b.rect(x + 194, y + 222, 148, 28, "#ECFDF5", 14)
    draw_icon(b, "check", x + 210, y + 236, 12, p.teal, p.teal)
    b.text(x + 276, y + 240, "จำได้แล้ว +15 XP", 10.2, p.teal, 900, anchor="middle")
    b.rect(x + 48, y + 222, 56, 26, "#DBEAFE", 13)
    b.text(x + 76, y + 239, "noun", 10.2, p.brand_deep, 800, anchor="middle", latin_display=True)
    b.text(x + 196.5, y + 322, "Map", 48, p.ink, 900, anchor="middle", latin_display=True)
    b.text(x + 196.5, y + 352, "/mæp/", 14, p.muted, 600, anchor="middle", latin_display=True)
    b.path(f"M{x+74} {y+380} L{x+319} {y+380}", stroke="#E2E8F0", stroke_w=1.2)
    b.text(x + 196.5, y + 418, "แผนที่", 24, p.teal, 900, anchor="middle")
    b.text(x + 196.5, y + 450, "“ I use a map to travel. ”", 13, p.ink, 700, anchor="middle", latin_display=True)
    b.text(x + 196.5, y + 472, "ฉันใช้แผนที่สำหรับการเดินทาง", 11, p.muted, 500, anchor="middle")
    b.rect(x + 122, y + 502, 149, 36, "#DBEAFE", 18)
    draw_icon(b, "speaker", x + 148, y + 520, 14, p.brand_deep, "#60A5FA")
    b.text(x + 206, y + 524, "ฟังเสียงออกเสียง", 11, p.brand_deep, 800, anchor="middle")
    b.group_close()

    b.text(x + 196.5, y + 632, "หรือแตะประเมิน FSRS เอง (flutter_card_swiper)", 10.2, p.muted, 600, anchor="middle")
    rx = x + 18
    for lbl, sub, rbg, rfg in [("ลืม", "10 น.", "#FFF1F2", p.coral), ("ยาก", "1 วัน", "#FEF3C7", "#B45309"),
                               ("พอได้", "4 วัน", "#CCFBF1", p.teal), ("ง่าย", "10 วัน", "#DBEAFE", p.brand_deep)]:
        b.specular_card(rx, y + 648, 84, 54, 16, fill=rbg)
        b.text(rx + 42, y + 672, lbl, 12.8, rfg, 900, anchor="middle")
        b.text(rx + 42, y + 690, sub, 9.6, p.muted, 600, anchor="middle")
        rx += 91
    p.tactile_btn(x + 20, y + 724, 353, 50, "สลับไปโหมดฝึกครบ 4 ทักษะ  →", "url(#cobalt_cta)", "#1E3A8A")


def draw_11_quiz_wallpaper(p: PhoneV3) -> None:
    b, x, y = p.b, p.x, p.y
    b.clip_open("v3_s11", x + 1, y + 1, p.w - 2, p.h - 2, 43)
    b.rect(x, y, p.w, p.h, "url(#wp_sunset)")
    b.circle(x + 320, y + 128, 72, "#FFF7ED", opacity=0.72)
    b.circle(x + 42, y + 648, 220, "#F472B6", opacity=0.25)
    b.circle(x + 345, y + 740, 230, "#2563EB", opacity=0.18)
    b.clip_close()
    p.draw_status_bar()
    b.rect(x + 16, y + 52, 361, 44, "rgba(255,255,255,0.84)", 22, stroke="#FFFFFF", stroke_w=1.4)
    b.text(x + 34, y + 79, "‹ ออก", 12, p.ink, 700)
    b.text(x + 196.5, y + 79, "ขั้น 1/4 · 1 / 10", 12.5, "#C2410C", 800, anchor="middle", latin_display=True)
    b.rect(x + 292, y + 62, 72, 24, "#FEF3C7", 12)
    draw_icon(b, "flame", x + 308, y + 74, 11.5, "#EA580C", "#FDE68A")
    b.text(x + 338, y + 78, "x1.5", 10, "#C2410C", 800, anchor="middle", latin_display=True)
    b.rect(x + 24, y + 106, 345, 6, "rgba(255,255,255,0.65)", 3)
    b.rect(x + 24, y + 106, 86, 6, "url(#golden_focal)", 3)

    b.specular_card(x + 16, y + 124, 361, 146, 26, fill="rgba(255,255,255,0.92)")
    b.rect(x + 164, y + 140, 65, 22, "#FFF7ED", 11)
    b.text(x + 196.5, y + 155, "noun", 10.2, "#C2410C", 800, anchor="middle", latin_display=True)
    b.text(x + 196.5, y + 206, "Map", 38, p.ink, 900, anchor="middle", latin_display=True)
    b.rect(x + 122, y + 224, 149, 28, "#FFF7ED", 14)
    draw_icon(b, "speaker", x + 146, y + 238, 12.5, "#C2410C", "#FDBA74")
    b.text(x + 206, y + 242, "ฟังเสียงออกเสียง", 10.6, "#C2410C", 800, anchor="middle")

    oy = y + 286
    for lbl, right in [("01  หนังสือเดินทาง", False), ("02  แผนที่", True), ("03  จุดหมายปลายทาง", False), ("04  กระเป๋าเดินทาง", False)]:
        b.rect(x + 16, oy, 361, 50, "#ECFDF5" if right else "rgba(255,255,255,0.90)", 16,
               stroke=p.teal if right else "#FFFFFF", stroke_w=2 if right else 1.2)
        b.text(x + 34, oy + 30, lbl, 13, p.teal if right else p.ink, 800 if right else 600)
        if right:
            b.rect(x + 286, oy + 13, 76, 24, p.teal, 12)
            b.text(x + 324, oy + 29, "✓ ถูกต้อง", 10, "#FFFFFF", 800, anchor="middle")
        oy += 60

    b.specular_card(x + 16, y + 542, 361, 248, 28, fill="rgba(255,255,255,0.96)")
    b.rect(x + 34, y + 558, 186, 24, "#ECFDF5", 12)
    b.text(x + 127, y + 574, "✓ Elastic Feedback Sheet", 9.8, p.teal, 800, anchor="middle")
    b.text(x + 34, y + 604, "Map = แผนที่ (noun)", 14.5, p.ink, 900)
    b.rect(x + 34, y + 616, 156, 48, "#ECFDF5", 13)
    b.text(x + 46, y + 634, "คำตอบที่คุณเลือก", 9.4, p.muted, 600)
    b.text(x + 46, y + 653, "แผนที่ ✓", 12.2, p.teal, 800)
    b.rect(x + 202, y + 616, 156, 48, "#FFF7ED", 13)
    b.text(x + 214, y + 634, "รางวัล (Combo x1.5)", 9.4, p.muted, 600)
    b.text(x + 214, y + 653, "+1 แต้ม · +15 XP", 11.8, "#C2410C", 800, latin_display=True)
    b.rect(x + 34, y + 672, 324, 34, "#FEF3C7", 11)
    draw_icon(b, "bulb", x + 50, y + 689, 13, "#B45309", "#FDE68A")
    b.text(x + 64, y + 693, "Ex: I use a map to travel. (ใช้คู่กับคำว่า a)", 10.6, "#92400E", 700)
    p.tactile_btn(x + 34, y + 716, 325, 48, "ไปฝึกพูดออกเสียงคำนี้  →", "url(#teal_accent)", "#065F46")


def draw_12_speak_practice(p: PhoneV3) -> None:
    b, x, y = p.b, p.x, p.y
    b.clip_open("v3_s12", x + 1, y + 1, p.w - 2, p.h - 2, 43)
    b.rect(x, y, p.w, p.h, "url(#nebula_stage)")
    b.circle(x + 340, y + 150, 145, "#2563EB", opacity=0.28)
    b.circle(x + 56, y + 530, 155, "#0D9488", opacity=0.22)
    b.clip_close()
    p.draw_status_bar(dark_text=False)
    p.sub_header("ฝึกออกเสียงคำศัพท์", "ขั้น 2/4", "rgba(96,165,250,0.22)", "#93C5FD", dark=True)
    b.text(x + 196.5, y + 148, "ออกเสียงคำศัพท์ภาษาอังกฤษนี้", 11.6, "#CBD5E1", 600, anchor="middle")
    b.text(x + 196.5, y + 202, "Map", 48, "#FFFFFF", 900, anchor="middle", latin_display=True)
    b.text(x + 196.5, y + 232, "/mæp/  ·  แผนที่ (noun)", 13.5, "#6EE7B7", 700, anchor="middle")

    bx = x + 106
    for idx, bh in enumerate([14, 26, 44, 22, 38, 58, 34, 20, 48, 30, 18, 40, 26, 14, 24]):
        b.rect(bx + idx * 12, y + 292 - bh / 2, 5.5, bh, "#38BDF8" if idx < 5 else ("#60A5FA" if idx < 10 else "#34D399"), 2.8)

    b.rect(x + 16, y + 348, 361, 212, "rgba(255,255,255,0.08)", 26, stroke="rgba(255,255,255,0.20)", stroke_w=1.2)
    b.text(x + 196.5, y + 376, "ผลการตรวจจับเสียงพูด (Speech-to-Text)", 12.2, "#DBEAFE", 700, anchor="middle")
    b.circle(x + 196.5, y + 426, 32, "rgba(52,211,153,0.20)")
    b.circle(x + 196.5, y + 426, 22, "#10B981")
    draw_icon(b, "check", x + 196.5, y + 426, 16, "#FFFFFF", "#FFFFFF")
    b.text(x + 196.5, y + 480, "ได้ยินคำว่า “ map ” · ออกเสียงชัดเจน!", 13.2, "#6EE7B7", 800, anchor="middle")
    px = x + 66.5
    for lbl, cw, bg, fg in [("M ✓", 46, "rgba(16,185,129,0.20)", "#A7F3D0"), ("a ✓", 46, "rgba(16,185,129,0.20)", "#A7F3D0"),
                            ("p ✓", 46, "rgba(16,185,129,0.20)", "#A7F3D0"), ("96% ชัดเจน", 96, "rgba(96,165,250,0.24)", "#DBEAFE")]:
        b.rect(px, y + 498, cw, 28, bg, 14, stroke=fg, stroke_w=0.8)
        b.text(px + cw / 2, y + 516, lbl, 10.2, fg, 800, anchor="middle", latin_display=True)
        px += cw + 8
    b.text(x + 196.5, y + 546, "แตะปุ่มด้านล่างเพื่อฝึกพูดซ้ำ หรือไปต่อเกมเรียงตัวอักษร", 10, "#94A3B8", 500, anchor="middle")

    b.rect(x + 20, y + 586, 353, 46, "rgba(255,255,255,0.10)", 16, stroke="rgba(255,255,255,0.20)")
    draw_icon(b, "speaker", x + 114, y + 609, 15, "#DBEAFE", "#7DD3FC")
    b.text(x + 208, y + 613, "ฟังเสียงต้นฉบับอีกครั้ง (TTS)", 12.4, "#DBEAFE", 800, anchor="middle")
    p.tactile_btn(x + 20, y + 650, 353, 52, "ไปต่อเกมเรียงตัวอักษร  →", "url(#cobalt_cta)", "#1E3A8A")
    b.rect(x + 20, y + 720, 353, 42, "none", 14, stroke="rgba(255,255,255,0.20)")
    b.text(x + 196.5, y + 745, "ข้ามขั้นตอนนี้ชั่วคราว (ไม่สะดวกใช้ไมค์)", 11.4, "#CBD5E1", 600, anchor="middle")


# ==============================================================================
# ROW 4: LETTER-DIFF, POS SENTENCE, CELEBRATION POP-UP & EXPANDED DASHBOARD
# ==============================================================================

def draw_13_word_scramble_diff(p: PhoneV3) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("เกมเรียงตัวอักษร", "ขั้น 3/4", "#FEF3C7", "#B45309")
    b.rect(x + 24, y + 112, 345, 6, "#E2E8F0", 3)
    b.rect(x + 24, y + 112, 258, 6, "url(#cobalt_cta)", 3)

    b.specular_card(x + 16, y + 136, 361, 108, 24)
    b.text(x + 196.5, y + 166, "เรียงตัวอักษรให้ตรงกับความหมาย", 11.6, p.muted, 600, anchor="middle")
    b.text(x + 196.5, y + 202, "“ แผนที่ ”", 24, p.ink, 900, anchor="middle")
    b.text(x + 196.5, y + 228, "noun · 3 ตัวอักษร · Bokseub Letter-Diff", 10.4, p.brand, 700, anchor="middle", latin_display=True)

    b.text(x + 196.5, y + 280, "คำตอบที่ตรวจแล้ว (ไฮไลต์เฉพาะตัวที่ผิด)", 11.2, p.muted, 700, anchor="middle")
    for idx, (ch, mark, top, lip, bc) in enumerate([
        ("M", "✓", "#0D9488", "#065F46", "#ECFDF5"),
        ("p", "⇄", "#E11D48", "#9F1239", "#FFF1F2"),
        ("a", "⇄", "#F59E0B", "#B45309", "#FEF3C7"),
    ]):
        sx = x + 76 + idx * 84
        b.rect(sx, y + 298 + 4, 72, 72, lip, 20)
        b.rect(sx, y + 298, 72, 72, top, 20)
        b.text(sx + 36, y + 347, ch, 30, "#FFFFFF", 900, anchor="middle", latin_display=True)
        b.circle(sx + 60, y + 310, 10, bc)
        b.text(sx + 60, y + 314, mark, 10, top, 900, anchor="middle")

    b.specular_card(x + 20, y + 394, 353, 58, 18, fill="#FFF1F2")
    draw_icon(b, "swap", x + 46, y + 418, 15, p.coral, "#FDA4AF")
    b.text(x + 208, y + 419, "เกือบถูกแล้ว! ตัว “p” และ “a” สลับตำแหน่งกัน", 11.4, p.coral, 800, anchor="middle")
    b.text(x + 196.5, y + 439, "แตะสลับเพื่อแก้ให้เป็น “ M - a - p ” แล้วตรวจอีกครั้ง", 10.2, "#9F1239", 500, anchor="middle")

    b.text(x + 196.5, y + 482, "ตัวอักษรที่สุ่มไว้ (แตะเพื่อสลับ)", 11, p.muted, 600, anchor="middle")
    for idx, ch in enumerate(["a", "M", "p"]):
        sx = x + 76 + idx * 84
        b.rect(sx, y + 500 + 3, 72, 66, "#CBD5E1", 20)
        b.specular_card(sx, y + 500, 72, 66, 20, filter_id="none")
        b.text(sx + 36, y + 542, ch, 25, p.ink, 800, anchor="middle", latin_display=True)

    p.tactile_btn(x + 20, y + 606, 353, 52, "สลับเป็น M-a-p และตรวจคำตอบ  →", "url(#cobalt_cta)", "#1E3A8A")
    b.specular_card(x + 20, y + 676, 353, 46, 16)
    b.text(x + 196.5, y + 704, "เริ่มเรียงตัวอักษรใหม่", 12.6, p.muted, 700, anchor="middle")


def draw_14_sentence_builder(p: PhoneV3) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("เรียงประโยคบริบท", "ขั้น 4/4", "#CCFBF1", p.teal)
    b.rect(x + 24, y + 112, 345, 6, "#E2E8F0", 3)
    b.rect(x + 24, y + 112, 345, 6, "url(#teal_accent)", 3)

    b.specular_card(x + 16, y + 134, 361, 102, 24)
    b.text(x + 34, y + 162, "ความหมายประโยคเป้าหมาย:", 10.6, p.muted, 700)
    b.text(x + 34, y + 191, "“ ฉันใช้แผนที่สำหรับการเดินทาง ”", 16.5, p.ink, 900)
    b.text(x + 34, y + 217, "Offline A1 Sentence Engine · ทำงานได้ 100%", 10.2, p.teal, 700)

    b.specular_card(x + 16, y + 250, 361, 148, 24)
    b.text(x + 34, y + 278, "ประโยคที่เรียง (สีแยกตามชนิดคำ POS):", 11, p.muted, 700)
    pos_chip = {"noun": ("#DBEAFE", p.brand_deep, "#93C5FD"), "verb": ("#CCFBF1", p.teal, "#5EEAD4"), "fn": ("#F1F5F9", "#475569", "#CBD5E1")}
    px, py = x + 34, y + 296
    for w_txt, ww, kind in [("I", 44, "fn"), ("use", 58, "verb"), ("a", 40, "fn"), ("map", 62, "noun"), ("to", 44, "fn"), ("travel", 72, "verb")]:
        if px + ww > x + 356:
            px, py = x + 34, py + 46
        cbg, cfg, clip = pos_chip[kind]
        b.rect(px, py + 3, ww, 36, clip, 12)
        b.rect(px, py, ww, 36, cbg, 12)
        b.text(px + ww / 2, py + 23, w_txt, 13.2, cfg, 800, anchor="middle", latin_display=True)
        px += ww + 8

    b.text(x + 20, y + 432, "คลังคำศัพท์ที่เหลือ (แตะเพื่อเพิ่มลงประโยค):", 11.4, p.ink, 700)
    bx = x + 20
    for w_txt, ww in [("map", 62), ("travel", 72), ("use", 58), ("I", 44), ("to", 44)]:
        b.rect(bx, y + 448 + 3, ww, 38, "#CBD5E1", 12)
        b.specular_card(bx, y + 448, ww, 38, 12, filter_id="none")
        b.text(bx + ww / 2, y + 472, w_txt, 13, p.muted, 700, anchor="middle", latin_display=True)
        bx += ww + 8

    b.specular_card(x + 16, y + 516, 361, 68, 18, fill="#FFFBEB")
    draw_icon(b, "bulb", x + 42, y + 540, 14, "#B45309", "#FDE68A")
    b.text(x + 58, y + 544, "โครงสร้าง A1: Subject + Verb + Object", 11.4, "#92400E", 800)
    b.text(x + 34, y + 566, "● น้ำเงิน = คำนาม (noun)  ·  ● เขียว = คำกริยา (verb)", 10.2, "#78350F", 700)

    p.tactile_btn(x + 20, y + 612, 353, 52, "ตรวจสอบความถูกต้องของประโยค  →", "url(#teal_accent)", "#065F46")
    b.specular_card(x + 20, y + 682, 353, 46, 16)
    b.text(x + 196.5, y + 710, "ล้างประโยคเพื่อเรียงใหม่", 12.6, p.muted, 700, anchor="middle")


def draw_15_celebration_popup(p: PhoneV3) -> None:
    """SIGNATURE V3: showGeneralDialog Glass Celebration Modal + Confetti + 3D Gold Medallion."""
    b, x, y = p.b, p.x, p.y
    b.clip_open("v3_s15_bg", x + 1, y + 1, p.w - 2, p.h - 2, 43)
    b.rect(x, y, p.w, p.h, "url(#cobalt_deep)")
    b.circle(x + 60, y + 140, 120, "#2563EB", opacity=0.35)
    b.circle(x + 330, y + 680, 150, "#0D9488", opacity=0.28)
    # Vector Confetti Particles (capped 18 pieces per Impeller guardrail!)
    for cx_d, cy_d, w_d, h_d, rot, col in [
        (56, 118, 12, 5, 25, "#FBBF24"), (320, 134, 14, 5, -35, "#34D399"),
        (94, 174, 8, 8, 45, "#FB7185"), (286, 182, 10, 5, 15, "#60A5FA"),
        (46, 290, 10, 5, -20, "#A78BFA"), (342, 310, 12, 5, 40, "#FBBF24"),
        (68, 690, 11, 5, 30, "#34D399"), (318, 704, 10, 10, 20, "#FBBF24"),
        (132, 104, 9, 5, -15, "#60A5FA"), (246, 112, 8, 8, 35, "#FB7185"),
    ]:
        b.rect(x + cx_d, y + cy_d, w_d, h_d, col, 2.5, transform=f"rotate({rot} {x+cx_d} {y+cy_d})")
    b.clip_close()
    p.draw_status_bar(dark_text=False)

    # Top tag indicating Flutter implementation
    b.rect(x + 88, y + 62, 217, 24, "rgba(255,255,255,0.14)", 12)
    b.text(x + 196.5, y + 78, "showGeneralDialog · Spring + Confetti", 9, "#DBEAFE", 700, anchor="middle", latin_display=True)

    # FLOATING SPRING CELEBRATION MODAL POP-UP
    b.specular_card(x + 24, y + 148, 345, 536, 32, fill="rgba(255,255,255,0.96)")
    draw_lexi_mascot(b, x + 158, y + 226, scale=1.10, mood="proud")
    draw_medallion(b, x + 236, y + 234, 28, "gold", "star")

    b.rect(x + 108, y + 286, 177, 26, "#FEF3C7", 13)
    b.text(x + 196.5, y + 303, "ปลดล็อกเหรียญ Perfect 10!", 10.4, "#B45309", 800, anchor="middle")
    b.text(x + 196.5, y + 344, "ยอดเยี่ยมมาก! จบรอบฝึก", 20, p.ink, 900, anchor="middle")
    b.text(x + 196.5, y + 368, "หมวด: การท่องเที่ยว (Travel)", 11.2, p.muted, 500, anchor="middle")

    cx, cy = x + 196.5, y + 436
    b.circle(cx, cy, 46, "none", stroke="#E2E8F0", stroke_w=9)
    b.circle(cx, cy, 46, "none", stroke="url(#teal_accent)", stroke_w=9,
             stroke_dash="232, 296", transform=f"rotate(-90 {cx} {cy})")
    b.text(cx, cy + 5, "8/10", 24, p.ink, 900, anchor="middle", latin_display=True)
    b.text(cx, cy + 22, "80%", 10, p.teal, 800, anchor="middle", latin_display=True)

    for bx_p, val, sub, vc, bgp in [
        (x + 42, "+120 XP", "Combo x1.5", p.brand_deep, "#DBEAFE"),
        (x + 148, "5 วัน", "สตรีคต่อเนื่อง", p.coral, "#FFF1F2"),
        (x + 254, "+3 คำ", "จำได้แล้ว!", p.teal, "#CCFBF1"),
    ]:
        b.rect(bx_p, y + 502, 96, 52, bgp, 15)
        b.text(bx_p + 48, y + 525, val, 14, vc, 900, anchor="middle", latin_display=True)
        b.text(bx_p + 48, y + 543, sub, 8.8, p.muted, 600, anchor="middle")

    p.tactile_btn(x + 42, y + 572, 309, 48, "แชร์การ์ดความสำเร็จ (9:16)  ↗", "url(#cobalt_cta)", "#1E3A8A", size=12.6)
    b.rect(x + 42, y + 632, 309, 36, p.container, 14)
    b.text(x + 196.5, y + 654, "ดูกราฟสถิติความจำเต็มจอ  →", 11.4, p.brand_deep, 800, anchor="middle")

    b.text(x + 196.5, y + 738, "แตะพื้นหลังเพื่อปิดและกลับหน้าหลัก", 11, "#CBD5E1", 600, anchor="middle")


def draw_16_expanded_dashboard(p: PhoneV3) -> None:
    """SIGNATURE V3: OpenContainer Hero-Expanded Analytics Dashboard + 28-Day Streak Heatmap."""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("สถิติ & Dashboard", "⤡ ย่อกลับ", "#DBEAFE", p.brand_deep)

    for idx, (val, lbl, col, bg) in enumerate([
        ("68%", "WMR จำแม่น", p.teal, "#CCFBF1"),
        ("92%", "SCR จบรอบ", p.brand_deep, "#DBEAFE"),
        ("84%", "ความแม่นยำ", "#B45309", "#FEF3C7"),
    ]):
        kx = x + 16 + idx * 124
        b.specular_card(kx, y + 110, 113, 66, 20, fill=bg)
        b.text(kx + 56.5, y + 144, val, 22, col, 900, anchor="middle", latin_display=True)
        b.text(kx + 56.5, y + 163, lbl, 9.4, p.muted, 700, anchor="middle")

    # 5-Level FSRS Bar Chart
    b.specular_card(x + 16, y + 190, 361, 188, 24)
    b.text(x + 34, y + 218, "กราฟระดับความจำ FSRS (5 ระดับ)", 12.8, p.ink, 900)
    b.text(x + 355, y + 218, "48 คำรวม", 10, p.muted, 700, anchor="end")
    bx = x + 38
    for l1, l2, cnt, bh, fill in [("Lv.1", "ใหม่", "10", 42, "#CBD5E1"), ("Lv.2", "เริ่ม", "6", 30, "#FB7185"),
                                  ("Lv.3", "คุ้น", "10", 54, "url(#golden_focal)"), ("Lv.4", "ดี", "12", 76, "url(#bar_cobalt)"), ("Lv.5", "แม่น", "10", 64, "url(#bar_teal)")]:
        b.text(bx + 23, y + 332 - bh - 6, cnt, 10, p.ink, 800, anchor="middle", latin_display=True)
        b.rect(bx, y + 332 - bh, 46, bh, fill, 11)
        b.text(bx + 23, y + 349, l1, 9.4, p.ink, 700, anchor="middle", latin_display=True)
        b.text(bx + 23, y + 362, l2, 8.6, p.muted, 500, anchor="middle")
        bx += 66

    # 7-Day Study Activity Bar Chart
    b.specular_card(x + 16, y + 392, 361, 178, 24)
    b.text(x + 34, y + 420, "กิจกรรม 7 วันย้อนหลัง", 12.8, p.ink, 900)
    b.rect(x + 300, y + 406, 60, 20, "#FEF3C7", 10)
    b.text(x + 330, y + 419.5, "เป้า 10/วัน", 8.6, "#B45309", 800, anchor="middle")
    b.path(f"M{x+34} {y+498} L{x+358} {y+498}", stroke="#F59E0B", stroke_w=1.4, stroke_dash="4,4")
    dx = x + 42
    for dl, dh, met in [("จ", 36, True), ("อ", 58, True), ("พ", 24, False), ("พฤ", 70, True), ("ศ", 48, True), ("ส", 78, True), ("อา", 52, True)]:
        b.rect(dx, y + 536 - dh, 28, dh, "url(#bar_cobalt)" if met else "#CBD5E1", 9)
        b.text(dx + 14, y + 554, dl, 10, p.ink if met else p.muted, 700, anchor="middle")
        dx += 46

    # 28-DAY STREAK HEATMAP GRID (Github / YPT / Elevate Signature!)
    b.specular_card(x + 16, y + 584, 361, 198, 24)
    b.text(x + 34, y + 612, "ปฏิทินความสม่ำเสมอ (28 วันล่าสุด)", 12.8, p.ink, 900)
    b.text(x + 356, y + 612, "OpenContainer", 9, p.brand, 700, anchor="end", latin_display=True)
    heat = [
        [0, 1, 2, 3, 2, 1, 3],
        [2, 3, 3, 0, 2, 3, 4],
        [1, 2, 4, 3, 2, 1, 3],
        [3, 4, 2, 4, 4, 3, 2],
    ]
    hcols = ["#E2E8F0", "#BFDBFE", "#60A5FA", "#2563EB", "#0D9488"]
    for rr, row_vals in enumerate(heat):
        for cc, lv in enumerate(row_vals):
            b.rect(x + 38 + cc * 46, y + 628 + rr * 31, 36, 23, hcols[lv], 6)
    b.text(x + 38, y + 764, "น้อย", 9, p.muted, 600)
    for li, col in enumerate(hcols):
        b.rect(x + 68 + li * 16, y + 754, 12, 12, col, 3)
    b.text(x + 152, y + 764, "มาก  ·  ฝึกแล้ว 25 / 28 วัน", 9, p.ink, 700)


# ==============================================================================
# ROW 5: QUESTS/MEDALLIONS, SHOP CONFIRM POP-UP, CYBER PREVIEW & COMFORT MODE
# ==============================================================================

def draw_17_quests_badges(p: PhoneV3) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("ภารกิจ & เหรียญตรา", "Lv.4", "#FEF3C7", "#B45309")
    b.clip_open("v3_lv", x + 16, y + 112, 361, 128, 26)
    b.rect(x + 16, y + 112, 361, 128, "url(#cobalt_deep)", 26, filter_id="indigo_elev")
    b.circle(x + 344, y + 138, 66, "#3B82F6", opacity=0.28)
    b.clip_close()
    draw_lexi_mascot(b, x + 70, y + 176, scale=0.90, mood="cheering")
    b.text(x + 122, y + 150, "Lv.4 · Word Explorer", 17.5, "#FFFFFF", 900, latin_display=True)
    b.text(x + 122, y + 172, "420 / 500 XP  ·  อีก 80 XP ขึ้น Lv.5", 10.6, "#CBD5E1", 600)
    b.rect(x + 122, y + 188, 234, 10, "rgba(255,255,255,0.18)", 5)
    b.rect(x + 122, y + 188, 196, 10, "url(#golden_focal)", 5)
    b.text(x + 122, y + 220, "เก็บแล้ว 2/4 เหรียญตรา  ·  ภารกิจวันนี้ 2/3", 9.8, "#99F6E4", 700)

    b.text(x + 20, y + 266, "ภารกิจรายวัน (Daily Quests)", 13.2, p.ink, 900)
    qy = y + 280
    for ico, ic, qt, qs, prog, bl, bbg, bfg in [
        ("clock", "#D97706", "ทบทวนช่วง Golden Time 5 คำ", "5 / 5 สำเร็จแล้ว!", 1.0, "รับ +15 แต้ม", "url(#golden_focal)", "#FFFFFF"),
        ("target", p.brand, "ฝึกครบ 4 ทักษะ 1 รอบ", "กำลังดำเนินการ 2 / 3", 0.66, "กำลังทำ", "#DBEAFE", p.brand_deep),
        ("flame", p.teal, "รักษาความแม่นยำ ≥ 80%", "1 / 1 รับรางวัลแล้ว ✓", 1.0, "รับแล้ว", "#CCFBF1", p.teal),
    ]:
        b.specular_card(x + 16, qy, 361, 82, 22)
        b.rect(x + 28, qy + 18, 36, 36, "#F4F6FA", 12)
        draw_icon(b, ico, x + 46, qy + 36, 18, ic, "#CBD5E1")
        b.text(x + 76, qy + 28, qt, 12, p.ink, 800)
        b.text(x + 76, qy + 46, qs, 9.8, p.muted, 500)
        b.rect(x + 76, qy + 57, 174, 7, "#E2E8F0", 3.5)
        b.rect(x + 76, qy + 57, round(174 * prog), 7, "url(#teal_accent)" if prog == 1.0 else "url(#cobalt_cta)", 3.5)
        b.rect(x + 266, qy + 25, 96, 32, bbg, 16)
        b.text(x + 314, qy + 45, bl, 10, bfg, 800, anchor="middle")
        qy += 94

    b.text(x + 20, y + 584, "เหรียญตราความสำเร็จ (3D Medallions)", 13.2, p.ink, 900)
    for idx, (tier, ico, nm, st, fg, earned) in enumerate([
        ("locked", "flame", "7-Day Fire", "สตรีค 5 / 7 วัน", p.muted, False),
        ("gold", "star", "Perfect 10", "ปลดล็อกแล้ว ✓", "#B45309", True),
        ("locked", "brain", "50 Mastered", "จำได้ 22 / 50 คำ", p.muted, False),
        ("emerald", "clock", "Golden Timer", "ปลดล็อกแล้ว ✓", p.teal, True),
    ]):
        br, bc = divmod(idx, 2)
        bx, by = x + 16 + bc * 187, y + 598 + br * 98
        b.specular_card(bx, by, 174, 86, 22, fill="#FFFFFF" if earned else "#F8FAFC")
        draw_medallion(b, bx + 38, by + 43, 24, tier, ico)
        b.text(bx + 72, by + 39, nm, 12.2, p.ink if earned else p.muted, 900, latin_display=True)
        b.text(bx + 72, by + 58, st, 9.6, fg, 700)


def draw_18_shop_freeze_popup(p: PhoneV3) -> None:
    """SIGNATURE V3: Storefront with Floating Liquid Glass Quick-Confirm Shield Pop-up."""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    b.text(x + 20, y + 74, "ร้านค้ารางวัล & ไอเทม", 20, p.ink, 900)

    b.clip_open("v3_wallet", x + 16, y + 88, 361, 64, 22)
    b.rect(x + 16, y + 88, 361, 64, "url(#cobalt_deep)", 22, filter_id="indigo_elev")
    b.circle(x + 344, y + 120, 50, "#3B82F6", opacity=0.28)
    b.clip_close()
    draw_icon(b, "star", x + 40, y + 113, 15, "#FBBF24", "#FEF08A")
    b.text(x + 56, y + 117, "แต้มใช้แลก: 53", 13.5, "#FFFFFF", 900)
    b.text(x + 34, y + 136, "ไม่หักจากคะแนนวิจัย (128)", 9.4, "#CBD5E1", 500)
    b.rect(x + 218, y + 104, 68, 32, "rgba(255,255,255,0.14)", 16)
    draw_icon(b, "sparkle", x + 239, y + 120, 13, "#FDE68A", "#FFFFFF")
    b.text(x + 260, y + 124, "3", 11.5, "#FDE68A", 800, anchor="middle", latin_display=True)
    b.rect(x + 294, y + 104, 68, 32, "rgba(255,255,255,0.14)", 16)
    draw_icon(b, "shield", x + 315, y + 120, 13, "#60A5FA", "#FFFFFF")
    b.text(x + 336, y + 124, "1", 11.5, "#93C5FD", 800, anchor="middle", latin_display=True)

    # 2×2 Wallpaper Grid (dimmed slightly below confirm sheet)
    for name, status, grad, fg, bgp, eq, wx, wy in [
        ("Sunset Aurora", "ใช้งานอยู่ ✓", "url(#wp_sunset)", p.teal, "#CCFBF1", True, x + 16, y + 168),
        ("Cyber Midnight", "40 แต้ม", "url(#wp_cyber)", p.brand_deep, "#DBEAFE", False, x + 203, y + 168),
        ("Sakura Breeze", "กดใช้", "url(#wp_sakura)", p.violet, "#EDE9FE", False, x + 16, y + 368),
        ("Starlight Gold", "3 ดาว", "url(#wp_starlight)", "#B45309", "#FEF3C7", False, x + 203, y + 368),
    ]:
        b.specular_card(wx, wy, 174, 188, 22)
        if eq:
            b.rect(wx, wy, 174, 188, "none", 22, stroke=p.teal, stroke_w=2.0)
        b.rect(wx + 10, wy + 10, 154, 102, grad, 16)
        b.text(wx + 14, wy + 136, name, 12.6, p.ink, 900, latin_display=True)
        b.rect(wx + 12, wy + 148, 150, 28, p.teal if eq else bgp, 11)
        b.text(wx + 87, wy + 166, status, 9.8, "#FFFFFF" if eq else fg, 800, anchor="middle")

    # FLOATING LIQUID GLASS QUICK-CONFIRM SHIELD POP-UP (Above 4-Tab Dock!)
    b.rect(x + 14, y + 572, 365, 190, "rgba(255,255,255,0.95)", 28,
           stroke="#FFFFFF", stroke_w=2, filter_id="glass_pop")
    b.rect(x + 170, y + 584, 52, 4, "#CBD5E1", 2)
    b.circle(x + 56, y + 634, 26, "#DBEAFE")
    draw_icon(b, "shield", x + 56, y + 634, 24, "#2563EB", "#93C5FD")
    b.text(x + 94, y + 626, "ยืนยันแลก Streak Freeze?", 14, p.ink, 900)
    b.text(x + 94, y + 646, "ใช้ 25 แต้ม · กันสตรีคหลุดอัตโนมัติ 1 วัน", 10.4, p.muted, 600)
    b.text(x + 94, y + 663, "คงเหลือหลังแลก: 28 แต้ม (ไม่กระทบคะแนนวิจัย)", 9.6, p.teal, 700)

    b.rect(x + 30, y + 688, 104, 46, p.container, 15)
    b.text(x + 82, y + 716, "ยกเลิก", 12.2, p.muted, 700, anchor="middle")
    p.tactile_btn(x + 146, y + 688, 217, 46, "ยืนยันแลก · 25 แต้ม", "url(#cobalt_cta)", "#1E3A8A", size=12.4, radius=15)

    p.draw_glass_dock(active_tab=2)


def draw_19_wallpaper_preview(p: PhoneV3) -> None:
    b, x, y = p.b, p.x, p.y
    b.clip_open("v3_s19", x + 1, y + 1, p.w - 2, p.h - 2, 43)
    b.rect(x, y, p.w, p.h, "url(#wp_cyber)")
    b.circle(x + 332, y + 168, 155, "#2563EB", opacity=0.36)
    b.circle(x + 48, y + 622, 195, "#2DD4BF", opacity=0.28)
    b.clip_close()
    p.draw_status_bar(dark_text=False)
    p.sub_header("พรีวิว: Cyber Midnight", "40 แต้ม", "rgba(45,212,191,0.22)", "#99F6E4", dark=True)
    b.rect(x + 74, y + 114, 245, 26, "rgba(255,255,255,0.14)", 13)
    draw_icon(b, "sparkle", x + 94, y + 127, 12, "#7DD3FC", "#FFFFFF")
    b.text(x + 204, y + 131, "สีปุ่ม & แถบดูดเฉดจากธีมอัตโนมัติ", 10, "#E0F2FE", 700, anchor="middle")

    b.specular_card(x + 20, y + 164, 353, 190, 28, fill="rgba(255,255,255,0.92)")
    b.rect(x + 162, y + 184, 69, 22, "#E0F2FE", 11)
    b.text(x + 196.5, y + 199, "noun", 10.5, "#0369A1", 800, anchor="middle", latin_display=True)
    b.text(x + 196.5, y + 260, "Aurora", 40, p.ink, 900, anchor="middle", latin_display=True)
    b.text(x + 196.5, y + 286, "/ɔːˈrɔː.rə/", 13, p.muted, 600, anchor="middle", latin_display=True)
    b.rect(x + 122, y + 306, 149, 32, "#E0F2FE", 16)
    draw_icon(b, "speaker", x + 148, y + 322, 13, "#0369A1", "#38BDF8")
    b.text(x + 206, y + 326, "ฟังเสียงออกเสียง", 10.8, "#0369A1", 800, anchor="middle")

    for idx, (lbl, right) in enumerate([("01  แสงเหนือ", True), ("02  รุ้งกินน้ำ", False), ("03  พายุหิมะ", False)]):
        cy = y + 378 + idx * 58
        b.rect(x + 20, cy, 353, 48, "#CCFBF1" if right else "rgba(255,255,255,0.88)", 16,
               stroke="#14B8A6" if right else "#FFFFFF", stroke_w=1.8 if right else 1.2)
        b.text(x + 38, cy + 29, lbl, 13, "#0F766E" if right else p.ink, 800 if right else 600)
        if right:
            b.rect(x + 282, cy + 12, 74, 24, "#0D9488", 12)
            b.text(x + 319, cy + 28, "✓ ผ่าน AA", 9.6, "#FFFFFF", 800, anchor="middle")

    b.rect(x + 16, y + 636, 361, 166, "rgba(9,17,36,0.74)", 28, stroke="rgba(255,255,255,0.22)", stroke_w=1.2)
    b.text(x + 36, y + 668, "Cyber Midnight Aurora", 15, "#FFFFFF", 900, latin_display=True)
    b.text(x + 36, y + 688, "Seed Color Cyan-Teal · ผ่านคอนทราสต์ WCAG AA", 9.8, "#99F6E4", 600)
    p.tactile_btn(x + 32, y + 706, 329, 46, "✓  แลกและติดตั้งวอลเปเปอร์นี้ (40 แต้ม)", "url(#teal_accent)", "#065F46", size=12.6)
    b.text(x + 196.5, y + 782, "กลับไปยังร้านค้ารางวัล", 11.8, "#CBD5E1", 600, anchor="middle")


def draw_20_profile_comfort_settings(p: PhoneV3) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    b.specular_card(x + 16, y + 54, 361, 178, 26)
    draw_lexi_mascot(b, x + 196.5, y + 104, scale=0.84, mood="happy")
    b.text(x + 196.5, y + 158, "ณฐพงษ์ มณีรัตน์  (อายุ 21 ปี)", 15.2, p.ink, 900, anchor="middle")
    b.text(x + 196.5, y + 178, "natapong@kmutnb.ac.th · ยืนยันแล้ว", 10.8, p.teal, 700, anchor="middle", latin_display=True)
    b.rect(x + 38, y + 192, 317, 26, "#DBEAFE", 13)
    b.text(x + 196.5, y + 209, "Lv.4 Word Explorer  ·  สตรีค 5 วัน  ·  โล่ 1 ชิ้น", 10.2, p.brand_deep, 800, anchor="middle")

    for val, lbl, col, bg, sx, sy in [
        ("53 แต้ม", "แต้มใช้แลกรางวัล", p.brand_deep, "#DBEAFE", x + 16, y + 246),
        ("3 ดาว", "ดาวพิเศษ (10/10)", "#B45309", "#FEF3C7", x + 203, y + 246),
        ("128", "คะแนนสะสมวิจัย", p.teal, "#CCFBF1", x + 16, y + 328),
        ("68%", "WMR คำจำแม่น", p.violet, "#EDE9FE", x + 203, y + 328),
    ]:
        b.specular_card(sx, sy, 174, 70, 20, fill=bg)
        b.text(sx + 16, sy + 32, val, 19, col, 900, latin_display=True)
        b.text(sx + 16, sy + 53, lbl, 10, p.muted, 600)

    b.text(x + 20, y + 424, "การตั้งค่าและเครื่องมือการเรียนรู้", 12.4, p.ink, 800)
    ry = y + 436
    for ico, ic, rt, rs in [
        ("edit", p.brand, "แก้ไขชื่อ-นามสกุล และอายุ", "อัปเดตข้อมูลโปรไฟล์ส่วนตัว (UC-04)"),
        ("trophy", "#D97706", "ภารกิจรายวัน & เหรียญตรา", "2/3 ภารกิจ · 2/4 เหรียญตรา"),
        ("chart", p.teal, "Analytics Dashboard เต็มจอ", "OpenContainer · 28-Day Heatmap"),
    ]:
        b.specular_card(x + 16, ry, 361, 52, 16)
        b.rect(x + 26, ry + 10, 32, 32, "#F4F6FA", 10)
        draw_icon(b, ico, x + 42, ry + 26, 15.5, ic, "#CBD5E1")
        b.text(x + 68, ry + 23, rt, 12, p.ink, 800)
        b.text(x + 68, ry + 41, rs, 9.6, p.muted, 500)
        b.text(x + 354, ry + 32, "›", 18, p.muted, 700, anchor="middle")
        ry += 58

    b.specular_card(x + 16, y + 610, 361, 56, 18, fill="#FAF6EE")
    b.rect(x + 26, y + 622, 32, 32, "#F0E9DA", 10)
    draw_icon(b, "eye", x + 42, y + 638, 16, "#57534E", "#D6CFC0")
    b.text(x + 68, y + 634, "โหมดอ่านสบายตา (ครีมอุ่น + ตัวใหญ่)", 11.6, "#2B2620", 800)
    b.text(x + 68, y + 652, "Promova Comfort Mode · Reduce Transparency", 9.2, "#665E53", 500)
    b.rect(x + 318, y + 626, 42, 24, p.teal, 12)
    b.circle(x + 348, y + 638, 9.5, "#FFFFFF")

    b.specular_card(x + 16, y + 680, 361, 46, 16, fill="#FFF1F2")
    b.text(x + 196.5, y + 708, "ออกจากระบบ", 12.8, p.coral, 800, anchor="middle")
    p.draw_glass_dock(active_tab=3)


def slice_frames_and_boards(master_png: Path, out_dir: Path, names: list[str]) -> None:
    frames_dir = out_dir / "frames_20_v3"
    if frames_dir.exists():
        shutil.rmtree(frames_dir)
    frames_dir.mkdir(parents=True)
    board_groups = [
        ("board20_v3_1_spatial_home.png", 0),
        ("board20_v3_2_vocab_morph_sheet.png", 1),
        ("board20_v3_3_island_toast_practice.png", 2),
        ("board20_v3_4_celebration_dashboard.png", 3),
        ("board20_v3_5_popups_settings.png", 4),
    ]
    with Image.open(master_png) as board:
        for idx, name in enumerate(names):
            r, c = divmod(idx, 4)
            board.crop((XS[c], YS[r], XS[c] + 393, YS[r] + 852)).save(frames_dir / f"{name}.png", optimize=True)
        for bname, r in board_groups:
            board.crop((24, YS[r] - 78, 1916, YS[r] + 862)).save(out_dir / bname, optimize=True)


def build_interactive_html(out_dir: Path, screens_meta: list[tuple[str, str]]) -> Path:
    fw, fh = 393, 852
    nav_tabs = [
        ("หมวดหมู่", "05_categories", 16, 776, 90, 58),
        ("เรียนรู้", "04_spatial_home_path", 106, 776, 90, 58),
        ("ร้านค้า", "18_shop_freeze_popup", 196, 776, 90, 58),
        ("ตั้งค่า", "20_profile_comfort_settings", 286, 776, 91, 58),
    ]
    hotspots: dict[str, list[tuple[str, str, int, int, int, int]]] = {
        "01_login": [("เข้าสู่ระบบ", "04_spatial_home_path", 36, 492, 321, 48), ("สมัครสมาชิก", "02_register", 24, 606, 345, 48), ("ยืนยันอีเมล", "03_verify_email", 60, 668, 273, 28)],
        "02_register": [("ย้อนกลับ", "@back", 16, 52, 48, 46), ("ส่งลิงก์", "03_verify_email", 24, 530, 345, 52)],
        "03_verify_email": [("ย้อนกลับ", "@back", 16, 52, 48, 46), ("ไปต่อ", "04_spatial_home_path", 24, 532, 345, 54)],
        "04_spatial_home_path": [
            ("ขยาย Golden Time", "09_practice_setup", 16, 110, 174, 108),
            ("ขยาย Full Dashboard", "16_expanded_dashboard", 203, 110, 174, 108),
            ("เริ่มบทเรียน Food", "09_practice_setup", 190, 454, 172, 42),
            ("เปิด Travel", "06_vocab_list", 104, 280, 200, 56),
            *nav_tabs,
        ],
        "05_categories": [("เปิดคำ", "06_vocab_list", 296, 249, 68, 28), ("เปิดคำ", "06_vocab_list", 296, 395, 68, 28), *nav_tabs],
        "06_vocab_list": [("ย้อนกลับ", "05_categories", 16, 52, 48, 46), ("Morph Word Detail", "07_word_detail_morph", 16, 216, 240, 108), ("เพิ่ม/ดึง API", "08_add_edit_import", 16, 164, 361, 38)],
        "07_word_detail_morph": [("ปิดชีต", "06_vocab_list", 340, 128, 32, 32), ("ฝึกคำนี้ทันที", "10_flashcard_swipe", 22, 730, 349, 52)],
        "08_add_edit_import": [("ย้อนกลับ", "06_vocab_list", 16, 52, 48, 46), ("บันทึก", "06_vocab_list", 16, 436, 361, 50)],
        "09_practice_setup": [("ปิดชีต", "04_spatial_home_path", 0, 40, 393, 80), ("Flashcard", "10_flashcard_swipe", 24, 598, 166, 110), ("4 ทักษะ", "11_quiz_wallpaper", 203, 598, 166, 110), ("เริ่มฝึก", "10_flashcard_swipe", 24, 730, 345, 54)],
        "10_flashcard_swipe": [("ย้อนกลับ", "09_practice_setup", 16, 52, 48, 46), ("สลับไป 4 ทักษะ", "11_quiz_wallpaper", 20, 724, 353, 52)],
        "11_quiz_wallpaper": [("ออก", "09_practice_setup", 16, 52, 70, 44), ("ไปฝึกพูด", "12_speak_practice", 34, 716, 325, 48)],
        "12_speak_practice": [("ย้อนกลับ", "11_quiz_wallpaper", 16, 52, 48, 46), ("ไปต่อเรียงตัวอักษร", "13_word_scramble_diff", 20, 650, 353, 54)],
        "13_word_scramble_diff": [("ย้อนกลับ", "12_speak_practice", 16, 52, 48, 46), ("ตรวจคำตอบ", "14_sentence_builder", 20, 606, 353, 54)],
        "14_sentence_builder": [("ย้อนกลับ", "13_word_scramble_diff", 16, 52, 48, 46), ("ตรวจประโยค", "15_celebration_popup", 20, 612, 353, 54)],
        "15_celebration_popup": [("ดูกราฟสถิติ", "16_expanded_dashboard", 42, 632, 309, 36), ("ปิดกลับ Home", "04_spatial_home_path", 40, 718, 313, 40)],
        "16_expanded_dashboard": [("ย่อกลับ Home", "04_spatial_home_path", 16, 52, 361, 46)],
        "17_quests_badges": [("ย้อนกลับ", "04_spatial_home_path", 16, 52, 48, 46)],
        "18_shop_freeze_popup": [("พรีวิว Cyber Midnight", "19_wallpaper_preview", 203, 168, 174, 188), *nav_tabs],
        "19_wallpaper_preview": [("ย้อนกลับ", "18_shop_freeze_popup", 16, 52, 48, 46), ("ติดตั้ง", "11_quiz_wallpaper", 32, 706, 329, 48)],
        "20_profile_comfort_settings": [("ภารกิจ/เหรียญ", "17_quests_badges", 16, 494, 361, 52), ("Analytics Dashboard", "16_expanded_dashboard", 16, 552, 361, 52), ("ออกจากระบบ", "01_login", 16, 680, 361, 46), *nav_tabs],
    }

    frames_dir = out_dir / "frames_20_v3"
    sections = []
    for key, label in screens_meta:
        img_b64 = base64.b64encode((frames_dir / f"{key}.png").read_bytes()).decode("ascii")
        esc_title = html.escape(label, quote=True)
        sections.append(f'<section id="{key}" data-title="{esc_title}" hidden>')
        sections.append(f'<img alt="{esc_title}" src="data:image/png;base64,{img_b64}">')
        for h_label, target, hx, hy, hw, hh in hotspots.get(key, []):
            t_esc = html.escape(f"{h_label} → {target}", quote=True)
            sections.append(f'<a href="#{target}" title="{t_esc}" aria-label="{t_esc}" style="left:{hx/fw*100:.3f}%;top:{hy/fh*100:.3f}%;width:{hw/fw*100:.3f}%;height:{hh/fh*100:.3f}%"></a>')
        sections.append("</section>")

    pills = "".join(f'<button onclick="go(\'{k}\')">{html.escape(k[:2] + " " + lbl)}</button>' for k, lbl in screens_meta)
    proto_html = out_dir / "LexiQuest-Thesis-20-v3-Prototype.html"
    proto_html.write_text(
        f"""<!doctype html>
<html lang="th"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>LexiQuest-Thesis V3 · Spatial Liquid Glass Prototype</title>
<style>
*{{box-sizing:border-box;font-family:'Noto Sans Thai',system-ui,sans-serif}}
body{{margin:0;background:linear-gradient(160deg,#E7EEFA 0%,#F4F6FA 60%,#E2E8F0 100%);color:#0F172A;min-height:100vh;display:flex;flex-direction:column;align-items:center;padding:18px;gap:14px}}
header{{max-width:1040px;width:100%;background:rgba(255,255,255,0.82);backdrop-filter:blur(16px);border:1px solid #fff;border-radius:22px;padding:12px 16px;display:flex;flex-wrap:wrap;gap:6px;align-items:center;box-shadow:0 10px 28px rgba(15,23,42,0.08)}}
header strong{{margin-right:8px;color:#2563EB}}
header button{{border:none;background:#EAEFF7;color:#0F172A;border-radius:10px;padding:5px 10px;font-size:11.5px;cursor:pointer;font-weight:600}}
header button:hover{{background:#2563EB;color:#fff}}
main{{width:393px;max-width:100%;background:#F4F6FA;border-radius:44px;overflow:hidden;box-shadow:0 24px 60px rgba(15,23,42,0.22);border:6px solid #BFCAD9;position:relative}}
section{{position:relative;aspect-ratio:393/852}}
img{{width:100%;height:100%;display:block}}
a{{position:absolute;border-radius:14px;transition:background .15s}}
a:hover{{background:rgba(37,99,235,0.12);outline:1.5px dashed rgba(37,99,235,0.55)}}
</style></head>
<body>
<header><strong>LexiQuest V3 · iOS 26 Spatial Liquid Glass (20 Screens):</strong>{pills}</header>
<main>{''.join(sections)}</main>
<script>
const stack = ['04_spatial_home_path'];
function render(id) {{
  const el = document.getElementById(id) || document.getElementById('04_spatial_home_path');
  document.querySelectorAll('section').forEach(s => s.hidden = true);
  el.hidden = false;
  document.title = el.dataset.title + ' · LexiQuest V3';
}}
function go(t) {{
  if (t === '@back') {{ if (stack.length > 1) stack.pop(); render(stack[stack.length - 1]); return; }}
  if (stack[stack.length - 1] !== t) stack.push(t);
  render(t);
}}
document.addEventListener('click', e => {{ const a = e.target.closest('a'); if (!a) return; e.preventDefault(); go(a.getAttribute('href').slice(1)); }});
const init = location.hash.slice(1) || '04_spatial_home_path';
stack[0] = init; render(init);
</script></body></html>""",
        encoding="utf-8",
    )
    return proto_html


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    board = EditorialBoard(width=BOARD_W, height=BOARD_H)
    init_v3_gradients(board)

    board.text(73, 56, "LEXIQUEST THESIS 2569 · V3 iOS 26 SPATIAL LIQUID GLASS & LIVE POP-UPS", 26, "#0F172A", 900, latin_display=True)
    board.text(
        73, 84,
        "เวอร์ชัน 3 (ไม่ทับ V1/V2): Two-Layer Liquid Glass · Expandable Bento → Full Dashboard · Serpentine Learning Path + Live Popover · Dynamic Island Toast · Spring Celebration Modal",
        13.2, "#526078", 500,
    )

    for ry, rlabel in [
        (106, "ROW 1: AUTH & SPATIAL HOME (Floating Glass HUD Island · Expandable 2-Tile Bento ⤢ · Serpentine Path + Live Node Popover)"),
        (1026, "ROW 2: VOCAB STUDIO & MORPHING SHEET (Cool Alabaster Cards · wolt_modal_sheet Word Detail over Dimmed Parent)"),
        (1946, "ROW 3: DYNAMIC ISLAND TOAST & PRACTICE (OverlayPortal Combo Toast · 3D Swipe Deck · Elastic Feedback Sheet · Nebula Speak)"),
        (2866, "ROW 4: LETTER-DIFF, POS SENTENCE, CELEBRATION POP-UP & FULL DASHBOARD (showGeneralDialog Confetti · OpenContainer 28-Day Heatmap)"),
        (3786, "ROW 5: 3D MEDALLIONS, QUICK-CONFIRM POP-UP, CYBER SEED & COMFORT MODE (Floating Shield Confirm Sheet · Zero Emojis)"),
    ]:
        board.text(73, ry, rlabel, 12.8, "#1D4ED8", 800)

    screens = [
        ("01_login", "เข้าสู่ระบบ", "SCREEN 01", "V3 · UC-01", "Spatial + Lexi", draw_01_login, True),
        ("02_register", "สมัครสมาชิก", "SCREEN 02", "V3 · UC-02", "2-Step Flow", draw_02_register, True),
        ("03_verify_email", "ยืนยันอีเมล", "SCREEN 03", "V3 · UC-03", "Cheering Lexi", draw_03_verify_email, True),
        ("04_spatial_home_path", "Spatial Home", "SCREEN 04", "V3 · Path+HUD", "Live Popover", draw_04_spatial_home_path, True),
        ("05_categories", "คลังหมวดหมู่", "SCREEN 05", "V3 · UC-05/06", "Glass Dock", draw_05_categories, True),
        ("06_vocab_list", "รายการคำศัพท์", "SCREEN 06", "V3 · UC-07-04", "POS + 5-Dot", draw_06_vocab_list, True),
        ("07_word_detail_morph", "Morph Detail", "SCREEN 07", "V3 · Wolt", "Spatial Sheet", draw_07_word_detail_morph, False),
        ("08_add_edit_import", "เพิ่ม/ดึง API", "SCREEN 08", "V3 · Import", "Add & Datamuse", draw_08_add_edit_import, True),
        ("09_practice_setup", "ตั้งค่าก่อนฝึก", "SCREEN 09", "V3 · Setup", "Liquid Sheet", draw_09_practice_setup, False),
        ("10_flashcard_swipe", "Flashcard+Toast", "SCREEN 10", "V3 · Island", "OverlayPortal", draw_10_flashcard_swipe, True),
        ("11_quiz_wallpaper", "Quiz วอลเปเปอร์", "SCREEN 11", "V3 · Elastic", "Feedback Sheet", draw_11_quiz_wallpaper, False),
        ("12_speak_practice", "ฝึกออกเสียง", "SCREEN 12", "V3 · Speak", "Nebula + ELSA", draw_12_speak_practice, False),
        ("13_word_scramble_diff", "เรียงอักษร Diff", "SCREEN 13", "V3 · Diff", "Bokseub Keycaps", draw_13_word_scramble_diff, True),
        ("14_sentence_builder", "เรียงประโยค", "SCREEN 14", "V3 · POS", "Offline A1", draw_14_sentence_builder, True),
        ("15_celebration_popup", "Celebration", "SCREEN 15", "V3 · Modal", "Spring+Confetti", draw_15_celebration_popup, False),
        ("16_expanded_dashboard", "Full Dashboard", "SCREEN 16", "V3 · Expand", "28-Day Heatmap", draw_16_expanded_dashboard, True),
        ("17_quests_badges", "ภารกิจ/เหรียญ", "SCREEN 17", "V3 · UC-13", "3D Medallions", draw_17_quests_badges, True),
        ("18_shop_freeze_popup", "Shop+Confirm", "SCREEN 18", "V3 · Pop-up", "Shield Sheet", draw_18_shop_freeze_popup, True),
        ("19_wallpaper_preview", "พรีวิวธีม", "SCREEN 19", "V3 · Seed Cyan", "Cyber Midnight", draw_19_wallpaper_preview, False),
        ("20_profile_comfort_settings", "โปรไฟล์/ตั้งค่า", "SCREEN 20", "V3 · UC-04/14", "Comfort Mode", draw_20_profile_comfort_settings, True),
    ]

    for idx, (sid, _, code, badge, pillar, fn, wash) in enumerate(screens):
        r, c = divmod(idx, 4)
        phone = PhoneV3(board, XS[c], YS[r], sid, code, badge, pillar, wash=wash)
        fn(phone)

    svg_path = OUT / "definitive-thesis-20-v3.svg"
    png_path = OUT / "definitive-thesis-20-v3.png"
    fc_path = OUT / "LexiQuest-Thesis-20-v3.figcraft"

    svg_text = board.to_svg()
    svg_path.write_text(svg_text, encoding="utf-8")

    res = subprocess.run([CLI, "convert", str(svg_path), str(fc_path)], capture_output=True, encoding="utf-8")
    if res.returncode != 0:
        with tempfile.TemporaryDirectory(prefix="lqv3-svg-fc-") as td:
            clean_svg = Path(td) / "clean.svg"
            clean_svg.write_text(normalize_svg_for_figcraft(svg_text), encoding="utf-8")
            res2 = subprocess.run([CLI, "convert", str(clean_svg), str(fc_path)], capture_output=True, encoding="utf-8")
            if res2.returncode != 0:
                raise RuntimeError(f"figcraft-cli convert failed:\n1) {res.stderr}\n2) {res2.stderr}")
    info = subprocess.run([CLI, "info", str(fc_path)], capture_output=True, encoding="utf-8").stdout

    render_svg_to_png_playwright(svg_path, png_path, board.width, board.height)
    slice_frames_and_boards(png_path, OUT, [s[0] for s in screens])
    proto_html = build_interactive_html(OUT, [(s[0], s[1]) for s in screens])

    print("=== V3 SPATIAL LIQUID GLASS BLUEPRINT SUCCESS ===")
    print(info.strip()[:1200])
    print(f"Master PNG: {png_path} ({png_path.stat().st_size:,} bytes)")
    print(f"Native FigCraft: {fc_path} ({fc_path.stat().st_size:,} bytes)")
    print(f"Interactive Prototype: {proto_html} ({proto_html.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
