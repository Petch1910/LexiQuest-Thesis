#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LexiQuest-Thesis 2569 · VERSION 5.5 ("Lumina Unified Signature · Craft & Delight Edition")
Strictly non-destructive: outputs only *_v5_5 / *-v5-5 artifacts alongside V1, V2, V3, V4, and V5.

V5.5 High-Impact UX/UI Craft Upgrades over V5 (keeping 100% Unified Lumina Daylight Identity & Zero Dev-Jargon):
  1) Dual-Layer Porcelain-Specular Card Craft + Tactile 3D Keycap Bevels on Primary CTAs & Spelling Tiles.
  2) Screen 03 Auth Recovery: Adds 6-Digit OTP Code Boxes alongside Magic Link + 60s countdown ring.
  3) Screen 04 Daily Home: Adds 5-Day Micro-Streak Flame Strip, 3D Layered Physical Deck Peeks under
     Daily Word Card, and live countdown cue on Golden Time Capsule.
  4) Screen 05 Categories & 06 Vocab List: Mastery percentage rings + quick-filter pill bar (Due/New/Mastered).
  5) Screen 07 Word Detail: Pin/Favorite star toggle + 0.8x/1.0x audio speed switch.
  6) Screen 09 Exam Hub: Duration + Reward micro-tags on all 6 modes (Brainscape friction reduction).
  7) Screen 10 Flashcard & 11 Meaning Quiz: Kinetic +15 combo trail on tilted card + Lexi Mini Reaction
     peeking cheerfully on Quiz explanation sheet (emotional warmth!).
  8) Screen 12 Audio Dictation: Tactile 3D keycap spelling tiles + 0.8x/1.0x speed pill inside acoustic box.
  9) Screen 15 Celebration & 16 Analytics: Concrete Before->After Personal Best comparison pill +
     Actionable AI-free Smart Coaching Tip banner under the 28-day heatmap.
  10) Screen 18 Shop & 19 Theme Preview: Dual Lexi Wardrobe cards (Equipped Glasses + Locked Scholar Cap)
      + 3-Theme Live Swatch Switcher (Midnight Aurora / Sakura Study / Matcha Zen) inside Screen 19!
"""
from __future__ import annotations

import base64
import html
import math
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
    BOARD_W,
    CLI,
    XS,
    EditorialBoard,
    draw_icon,
    normalize_svg_for_figcraft,
    render_svg_to_png_playwright,
)
from build_definitive_thesis_20_v5 import (  # noqa: E402
    BOARD_H_V5,
    YS_V5,
    draw_heart,
    draw_lexi_v5,
    draw_medal_badge,
    draw_tick_ring,
    draw_wave_line,
    init_v5_defs,
)


def init_v5_5_defs(b: EditorialBoard) -> None:
    init_v5_defs(b)
    b.defs.append("""
    <linearGradient id="v55_specular_sheen" x1="0%" y1="0%" x2="0%" y2="100%">
        <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.95"/>
        <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0.0"/>
    </linearGradient>
    <linearGradient id="v55_indigo_bevel" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#635BFF"/>
        <stop offset="100%" stop-color="#4338CA"/>
    </linearGradient>
    <linearGradient id="v55_emerald_bevel" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#14B8A6"/>
        <stop offset="100%" stop-color="#059669"/>
    </linearGradient>
    <filter id="v55_hero_glow" x="-12%" y="-12%" width="124%" height="132%">
        <feDropShadow dx="0" dy="8" stdDeviation="14" flood-color="#4F46E5" flood-opacity="0.16"/>
    </filter>
    """)


class PhoneV55:
    """V5.5 Lumina Unified Signature Shell — Porcelain-Specular Depth + Tactile 3D CTAs."""
    NAV_Y = 772

    def __init__(self, board: EditorialBoard, x: float, y: float, sid: str,
                 code: str, title_tag: str, motion_tag: str, motion_footer: str,
                 is_theme_preview: bool = False) -> None:
        self.b = board
        self.x = x
        self.y = y
        self.w = 393
        self.h = 852
        self.sid = sid
        self.canvas = "#F6F7FB"
        self.surface = "#FFFFFF"
        self.container = "#EEF1F8"
        self.border = "#E2E7F2"
        self.ink = "#111827"
        self.muted = "#64748B"
        self.brand = "#4F46E5"
        self.brand_dark = "#312E81"
        self.brand_tint = "#EEF2FF"
        self.amber = "#F59E0B"
        self.amber_dark = "#B45309"
        self.amber_tint = "#FEF3C7"
        self.emerald = "#10B981"
        self.emerald_dark = "#047857"
        self.emerald_tint = "#ECFDF5"
        self.rose = "#F43F5E"
        self.rose_dark = "#BE123C"
        self.rose_tint = "#FFF1F2"
        self._draw_shell(code, title_tag, motion_tag, motion_footer, is_theme_preview)

    def _draw_shell(self, code: str, title_tag: str, motion_tag: str,
                    motion_footer: str, is_theme_preview: bool) -> None:
        self.b.rect(self.x, self.y - 34, 86, 22, "#1E1B4B", 11)
        self.b.text(self.x + 43, self.y - 19, code, 9.8, "#FFFFFF", 800, anchor="middle", latin_display=True)
        self.b.rect(self.x + 92, self.y - 34, 142, 22, "#EEF2FF", 11)
        self.b.text(self.x + 163, self.y - 19, title_tag, 9.8, "#3E36C9", 800, anchor="middle")
        self.b.rect(self.x + 240, self.y - 34, 153, 22, "#FEF3C7", 11)
        self.b.text(self.x + 316.5, self.y - 19, f"✦ {motion_tag}", 9.2, "#B45309", 800, anchor="middle")

        self.b.rect(self.x - 4, self.y - 4, self.w + 8, self.h + 8, "#CBD2E1", 44, filter_id="phone_elev")
        self.b.rect(self.x, self.y, self.w, self.h, self.canvas, 40, stroke="#B8C1D6", stroke_w=1.8)

        if not is_theme_preview:
            self.b.clip_open(f"v55w_{self.sid}", self.x + 1, self.y + 1, self.w - 2, self.h - 2, 39)
            self.b.rect(self.x, self.y, self.w, 224, "url(#v5_daylight_top)")
            self.b.circle(self.x + 345, self.y + 52, 118, "#4F46E5", opacity=0.055)
            self.b.circle(self.x + 44, self.y + 112, 84, "#10B981", opacity=0.035)
            self.b.clip_close()

        self.b.rect(self.x, self.y + self.h + 10, self.w, 26, "#FFFFFF", 13, stroke="#E2E7F2", stroke_w=1.0)
        self.b.text(self.x + 12, self.y + self.h + 27, f"Motion: {motion_footer}", 9.2, "#475569", 700, latin_display=True)

    def card(self, x: float, y: float, w: float, h: float, r: float = 24,
             fill: str | None = None, stroke: str | None = None, stroke_w: float = 1.0,
             shadow: bool = True, specular: bool = False) -> None:
        self.b.rect(
            x, y, w, h,
            fill or self.surface,
            r,
            stroke=stroke if stroke is not None else self.border,
            stroke_w=stroke_w,
            filter_id="v5_card" if shadow else None,
        )
        if specular:
            # Subtle top porcelain rim sheen
            self.b.path(f"M{x + r:.1f} {y + 1.2:.1f} L{x + w - r:.1f} {y + 1.2:.1f}",
                        stroke="#FFFFFF", stroke_w=1.5, opacity=0.85)

    def draw_status_bar(self, dark_text: bool = True) -> None:
        fg = self.ink if dark_text else "#FFFFFF"
        self.b.text(self.x + 36, self.y + 24, "09:41", 12.6, fg, 700, anchor="middle", latin_display=True)
        self.b.circle(self.x + 196.5, self.y + 21, 6.8, "#0F172A")
        self.b.circle(self.x + 198.2, self.y + 19.6, 1.8, "#334155")
        self.b.text(self.x + 306, self.y + 24, "5G", 10.2, fg, 800, anchor="middle", latin_display=True)
        for i in range(4):
            bh = 4 + i * 2.4
            self.b.rect(self.x + 322 + i * 3.8, self.y + 25 - bh, 2.4, bh, fg, 1)
        self.b.rect(self.x + 344, self.y + 15, 22, 11, "none", 3, stroke=fg, stroke_w=1.4)
        self.b.rect(self.x + 346, self.y + 17, 16, 7, fg, 1.4)
        self.b.rect(self.x + 366, self.y + 18.5, 2, 4, fg, 1)
        self.b.rect(self.x + 148, self.y + 840, 97, 3.6, "#94A3B8" if dark_text else "rgba(255,255,255,0.45)", 2)

    def sub_header(self, title: str, right_badge: str | None = None,
                   badge_bg: str | None = None, badge_fg: str | None = None,
                   dark: bool = False) -> None:
        cbg = "rgba(255,255,255,0.14)" if dark else self.surface
        cfg = "#FFFFFF" if dark else self.ink
        self.b.circle(self.x + 38, self.y + 68, 22, cbg,
                      stroke="none" if dark else self.border, stroke_w=1.0)
        self.b.text(self.x + 38, self.y + 74, "‹", 22, cfg, 700, anchor="middle")
        self.b.text(self.x + 196.5, self.y + 73, title, 15.6, cfg, 800, anchor="middle")
        if right_badge:
            bw = max(72, len(right_badge) * 7.4 + 22)
            self.b.rect(self.x + 377 - bw, self.y + 53, bw, 30, badge_bg or self.brand_tint, 15)
            self.b.text(self.x + 377 - bw / 2, self.y + 72.5, right_badge, 10.8, badge_fg or self.brand, 800, anchor="middle")

    def tactile_cta(self, x: float, y: float, w: float, h: float, label: str,
                    fill: str = "url(#v55_indigo_bevel)", lip: str = "#2E2699",
                    fg: str = "#FFFFFF", r: float = 20) -> None:
        """Tactile 3D-pressable CTA button (subtle 3px bottom lip like Duolingo/Elevate without looking childish!)."""
        self.b.rect(x, y + 3, w, h, lip, r)
        self.b.rect(x, y, w, h, fill, r, filter_id="v5_cta" if "indigo" in fill else "v5_card")
        self.b.path(f"M{x + r:.1f} {y + 1.4:.1f} L{x + w - r:.1f} {y + 1.4:.1f}",
                    stroke="#FFFFFF", stroke_w=1.1, opacity=0.32)
        self.b.text(x + w / 2, y + h / 2 + 5.2, label, 13.8, fg, 800, anchor="middle")

    def draw_bottom_nav(self, active_tab: int = 0) -> None:
        """Identical Floating Frosted Capsule Bottom Navigation Bar across 04, 05, 18, 20."""
        ny = self.y + self.NAV_Y
        self.b.rect(self.x + 16, ny, 361, 60, "#FFFFFF", 30, stroke=self.border, stroke_w=1.1, filter_id="v5_nav")
        tabs = [
            ("หน้าหลัก", "home"),
            ("คลังคำ", "library"),
            ("ร้านค้า", "shop"),
            ("โปรไฟล์", "profile"),
        ]
        tw = 345 / 4
        for idx, (lbl, ico) in enumerate(tabs):
            cx = self.x + 24 + tw * idx + tw / 2
            cy = ny + 22
            act = idx == active_tab
            fg = self.brand if act else self.muted
            sec = "#A5B4FC" if act else "#CBD5E1"
            if act:
                self.b.rect(cx - 38, ny + 6, 76, 48, self.brand_tint, 24)
            self.b.group_open(transform=f"translate({cx} {cy})")
            if ico == "home":
                self.b.path("M-8.5 1 L0 -7.5 L8.5 1 L6.5 1 L6.5 7.5 L2 7.5 L2 3 L-2 3 L-2 7.5 L-6.5 7.5 L-6.5 1 Z",
                            fill=sec if act else "none", stroke=fg, stroke_w=1.9)
            elif ico == "library":
                self.b.rect(-8.5, -7.5, 7, 7, sec if act else "none", 2.2, stroke=fg, stroke_w=1.8)
                self.b.rect(1.5, -7.5, 7, 7, "none", 2.2, stroke=fg, stroke_w=1.8)
                self.b.rect(-8.5, 1.5, 7, 7, "none", 2.2, stroke=fg, stroke_w=1.8)
                self.b.rect(1.5, 1.5, 7, 7, sec if act else "none", 2.2, stroke=fg, stroke_w=1.8)
            elif ico == "shop":
                self.b.path("M-4.5 -3 L-4.5 -5.5 A4.5 4.5 0 0 1 4.5 -5.5 L4.5 -3", stroke=fg, stroke_w=1.9)
                self.b.rect(-8, -3, 16, 11.5, sec if act else "none", 3.5, stroke=fg, stroke_w=1.9)
                self.b.circle(0, 2.5, 1.6, fg)
            elif ico == "profile":
                self.b.circle(0, -4.2, 4.2, sec if act else "none", stroke=fg, stroke_w=1.9)
                self.b.path("M-7.8 8.2 C-7.8 3.6 -4.5 1.6 0 1.6 C4.5 1.6 7.8 3.6 7.8 8.2",
                            fill=sec if act else "none", stroke=fg, stroke_w=1.9)
            self.b.group_close()
            self.b.text(cx, ny + 48, lbl, 10.6, fg, 800 if act else 600, anchor="middle")


# ==============================================================================
# ROW 1: POLISHED AUTH, 6-DIGIT OTP RECOVERY & LIVING DAILY HOME (01–04)
# ==============================================================================

def draw_01_login(p: PhoneV55) -> None:
    """Clean Flagship Login: Studio Lexi Emblem + Tactile CTA + Forgot Password + Create Account."""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()

    # Soft studio orbital rings behind Lexi
    b.circle(x + 196.5, y + 148, 62, p.brand_tint, opacity=0.55)
    b.circle(x + 196.5, y + 148, 48, "#FFFFFF", stroke="#D4DAFC", stroke_w=1.4)
    draw_lexi_v5(b, x + 196.5, y + 148, scale=1.20, mood="happy")
    b.text(x + 196.5, y + 236, "LexiQuest", 30, p.ink, 900, anchor="middle", letter_spacing=-0.5, latin_display=True)
    b.text(x + 196.5, y + 261, "ฝึกและจดจำคำศัพท์ภาษาอังกฤษอย่างมีแรงจูงใจ", 12.2, p.muted, 500, anchor="middle")

    p.card(x + 20, y + 288, 353, 338, 26, specular=True)
    b.text(x + 40, y + 324, "เข้าสู่ระบบ", 18, p.ink, 900)
    b.text(x + 40, y + 346, "ยินดีต้อนรับกลับมา! พร้อมเก็บสตรีควันนี้หรือยัง", 11.8, p.muted, 500)

    b.text(x + 40, y + 379, "อีเมลผู้ใช้งาน", 12, p.ink, 700)
    b.rect(x + 38, y + 389, 317, 48, "#FFFFFF", 16, stroke=p.brand, stroke_w=1.6)
    b.text(x + 54, y + 418, "natapong@kmutnb.ac.th", 13.2, p.ink, 600, latin_display=True)

    b.text(x + 40, y + 461, "รหัสผ่าน", 12, p.ink, 700)
    b.rect(x + 38, y + 471, 317, 48, p.container, 16)
    b.text(x + 54, y + 501, "••••••••••••", 14.5, p.ink, 700)
    draw_icon(b, "eye", x + 332, y + 495, 16, p.muted, "#CBD5E1")

    b.text(x + 353, y + 541, "ลืมรหัสผ่าน?", 12.4, p.brand, 800, anchor="end")

    p.tactile_cta(x + 38, y + 558, 317, 48, "เข้าสู่ระบบ", r=18)

    b.path(f"M{x+36} {y+656} L{x+164} {y+656}", stroke=p.border, stroke_w=1.2)
    b.text(x + 196.5, y + 660, "หรือ", 11.6, p.muted, 600, anchor="middle")
    b.path(f"M{x+229} {y+656} L{x+357} {y+656}", stroke=p.border, stroke_w=1.2)

    p.card(x + 20, y + 680, 353, 50, 18, fill=p.surface, stroke=p.brand, stroke_w=1.3, shadow=False)
    b.text(x + 196.5, y + 710, "สร้างบัญชีใหม่", 13.8, p.brand, 800, anchor="middle")

    b.text(x + 196.5, y + 772, "ยังไม่ได้รับอีเมลยืนยัน? ตรวจสอบสถานะบัญชี", 11.6, p.muted, 600, anchor="middle")
    b.text(x + 196.5, y + 802, "ข้อมูลความก้าวหน้าและคลังคำศัพท์ซิงก์อัตโนมัติ", 10.8, "#94A3B8", 500, anchor="middle")


def draw_02_register(p: PhoneV55) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("สร้างบัญชีใหม่")

    b.text(x + 24, y + 132, "เริ่มต้นเส้นทางคำศัพท์ของคุณ", 21, p.ink, 900)
    b.text(x + 24, y + 156, "สมัครง่ายในหน้าเดียว พร้อมชุดคำพื้นฐานเริ่มเรียนทันที", 12, p.muted, 500)

    p.card(x + 20, y + 178, 353, 392, 26, specular=True)
    fields = [
        ("ชื่อเล่นที่แสดงในแอป", "ณฐพงษ์", False),
        ("อีเมลผู้ใช้งาน", "natapong@kmutnb.ac.th", True),
        ("รหัสผ่าน (อย่างน้อย 6 ตัวอักษร)", "••••••••••••", False),
        ("ยืนยันรหัสผ่านอีกครั้ง", "••••••••••••", False),
    ]
    fy = y + 200
    for idx, (lbl, val, is_lat) in enumerate(fields):
        b.text(x + 40, fy + 10, lbl, 12, p.ink, 700)
        b.rect(x + 38, fy + 20, 317, 46, "#FFFFFF" if idx == 1 else p.container, 15,
               stroke=p.brand if idx == 1 else "none", stroke_w=1.5)
        b.text(x + 54, fy + 48, val, 13, p.ink, 600, latin_display=is_lat)
        fy += 82

    b.rect(x + 38, y + 528, 317, 28, p.emerald_tint, 12)
    b.text(x + 196.5, y + 546, "✓ ส่งลิงก์ยืนยันอีเมลอัตโนมัติเพื่อความปลอดภัย", 11, p.emerald_dark, 700, anchor="middle")

    p.tactile_cta(x + 20, y + 590, 353, 50, "สมัครสมาชิกและรับรหัสยืนยัน", r=18)

    p.card(x + 20, y + 662, 353, 48, 18, fill=p.surface, shadow=False)
    b.text(x + 196.5, y + 691, "มีบัญชีอยู่แล้ว? กลับเข้าสู่ระบบ", 13, p.ink, 700, anchor="middle")

    p.card(x + 20, y + 730, 353, 74, 22, fill=p.brand_tint, stroke="#D4DAFC", shadow=False)
    draw_lexi_v5(b, x + 64, y + 767, scale=0.72, mood="happy")
    b.text(x + 104, y + 762, "สวัสดี! เราชื่อ Lexi", 13.4, p.ink, 900)
    b.text(x + 104, y + 782, "พร้อมช่วยจำศัพท์และรักษาสตรีคไปด้วยกันทุกวัน", 11.2, p.muted, 500)


def draw_03_auth_recovery(p: PhoneV55) -> None:
    """V5.5 Upgrade: Dual-Mode Password Recovery / Verify Email WITH 6-Digit OTP Boxes + Countdown Pill!"""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("ยืนยันตัวตนและกู้รหัสผ่าน")

    b.rect(x + 20, y + 106, 353, 44, p.container, 22)
    b.rect(x + 24, y + 110, 172, 36, p.surface, 18, filter_id="v5_card")
    b.text(x + 110, y + 133, "กู้รหัสผ่าน", 12.2, p.brand, 800, anchor="middle")
    b.text(x + 284, y + 133, "ยืนยันอีเมลใหม่", 12.2, p.muted, 700, anchor="middle")

    p.card(x + 20, y + 166, 353, 372, 28, specular=True)
    b.circle(x + 196.5, y + 224, 40, p.brand_tint)
    draw_lexi_v5(b, x + 196.5, y + 224, scale=0.94, mood="cheering")

    b.rect(x + 116, y + 276, 161, 26, p.emerald_tint, 13)
    b.text(x + 196.5, y + 293, "✓ ส่งรหัสและลิงก์แล้ว", 11.2, p.emerald_dark, 800, anchor="middle")

    b.text(x + 196.5, y + 330, "กรอกรหัส 6 หลัก หรือกดลิงก์ในอีเมล", 16.5, p.ink, 900, anchor="middle")
    b.text(x + 196.5, y + 354, "natapong@kmutnb.ac.th", 13, p.brand, 800, anchor="middle", latin_display=True)

    # V5.5 NEW: 6-Digit Tactile OTP Boxes!
    ox = x + 38
    for idx, digit in enumerate(["4", "8", "2", "9", "", ""]):
        is_cur = idx == 4
        b.rect(ox, y + 374, 46, 54, "#FFFFFF" if (digit or is_cur) else p.container, 14,
               stroke=p.brand if is_cur else (p.emerald if digit else p.border),
               stroke_w=2.0 if is_cur else 1.2)
        if digit:
            b.text(ox + 23, y + 409, digit, 22, p.ink, 900, anchor="middle", latin_display=True)
        elif is_cur:
            b.rect(ox + 22, y + 389, 2.2, 24, p.brand, 1)
        ox += 54

    b.text(x + 196.5, y + 452, "หากไม่พบอีเมล โปรดตรวจในโฟลเดอร์อีเมลขยะ", 10.8, p.muted, 500, anchor="middle")

    b.rect(x + 42, y + 468, 309, 48, p.amber_tint, 16)
    draw_icon(b, "clock", x + 66, y + 492, 16, p.amber_dark, "#FCD34D")
    b.text(x + 206, y + 489, "ส่งรหัสใหม่อีกครั้งได้ใน 00:45 วินาที", 11.6, p.amber_dark, 800, anchor="middle")
    b.text(x + 206, y + 506, "รหัสยืนยันมีอายุใช้งาน 10 นาที", 10.5, "#92400E", 600, anchor="middle")

    p.tactile_cta(x + 20, y + 558, 353, 50, "ยืนยันรหัสและตั้งรหัสผ่านใหม่", "url(#v55_emerald_bevel)", "#047857", r=18)

    p.card(x + 20, y + 626, 353, 48, 18, fill=p.surface, shadow=False)
    b.text(x + 196.5, y + 655, "แก้ไขอีเมลที่กรอก", 13, p.ink, 700, anchor="middle")
    b.text(x + 196.5, y + 706, "กลับสู่หน้าเข้าสู่ระบบ", 12.6, p.brand, 800, anchor="middle")


def draw_04_unified_home(p: PhoneV55) -> None:
    """V5.5 Living Daily Home: 5-Day Streak Flame Strip + 3D Layered Daily Deck + Swipeable Stack + Countdown Capsule!"""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()

    # Hero Greeting + Equipped Lexi + 24-Tick Goal Ring
    draw_lexi_v5(b, x + 46, y + 80, scale=0.64, mood="happy", accessory="glasses")
    b.text(x + 82, y + 72, "สวัสดี, ณฐพงษ์", 20.5, p.ink, 900)
    b.text(x + 82, y + 94, "Lv.4 นักสำรวจคำ  ·  53 แต้ม  ·  ⭐ 3", 11.2, p.muted, 600)

    draw_tick_ring(b, x + 338, y + 80, 30, 24, 17, p.brand, "#DCE1EE", tick_len=6.5, stroke_w=2.8)
    b.text(x + 338, y + 83, "14/20", 11.8, p.ink, 900, anchor="middle", latin_display=True)
    b.text(x + 338, y + 96, "วันนี้", 10.5, p.muted, 700, anchor="middle")

    # V5.5 NEW: Compact 5-Day Living Streak Flame Strip (Instant Daily Motivation!)
    p.card(x + 16, y + 116, 361, 40, 20, fill=p.surface, shadow=False)
    draw_icon(b, "flame", x + 36, y + 136, 15, p.amber, "#FDE68A")
    b.text(x + 50, y + 140.5, "สตรีค 5 วัน", 11.4, p.amber_dark, 900)
    sx = x + 136
    for dl, st in [("จ", "done"), ("อ", "done"), ("พ", "done"), ("พฤ", "done"), ("ศ", "today"), ("ส", "off"), ("อา", "off")]:
        cbg = p.amber if st == "today" else (p.amber_tint if st == "done" else p.container)
        cfg = "#FFFFFF" if st == "today" else (p.amber_dark if st == "done" else p.muted)
        b.circle(sx, y + 136, 12.5, cbg)
        b.text(sx, y + 140, dl, 10.5, cfg, 800 if st != "off" else 600, anchor="middle")
        sx += 32

    # V5.5 3D LAYERED INTERACTIVE DAILY WORD CARD (Physical rear-card deck depth!)
    b.rect(x + 36, y + 360, 321, 14, "#DCE1EE", 10)
    b.rect(x + 26, y + 354, 341, 14, "#E6EAF5", 12)
    p.card(x + 16, y + 168, 361, 192, 24, specular=True)
    b.rect(x + 30, y + 182, 122, 24, p.brand_tint, 12)
    b.text(x + 91, y + 198, "คำศัพท์วันนี้ · 1/7", 10.8, p.brand, 800, anchor="middle")
    b.rect(x + 298, y + 182, 62, 24, p.container, 12)
    b.text(x + 329, y + 198, "คำนาม", 10.8, p.ink, 700, anchor="middle")

    b.text(x + 32, y + 242, "airport", 31, p.ink, 900, letter_spacing=-0.5, latin_display=True)
    b.text(x + 32, y + 264, "/ˈeə.pɔːt/  ·  สนามบิน", 12.6, p.muted, 600)

    b.rect(x + 248, y + 216, 112, 42, p.brand_tint, 21)
    draw_icon(b, "speaker", x + 272, y + 237, 16, p.brand, "#818CF8")
    for bi, bh in enumerate([6, 15, 10, 18, 12, 8]):
        b.rect(x + 292 + bi * 9, y + 237 - bh / 2, 4, bh, p.brand if bi < 4 else "#C7D2FE", 2)

    b.text(x + 32, y + 290, "“ We arrive at the airport at 8 AM. ”", 11.6, p.ink, 600, latin_display=True)

    b.rect(x + 30, y + 304, 108, 44, p.rose_tint, 15)
    b.text(x + 84, y + 331, "↺ ทวนใหม่", 12, p.rose_dark, 800, anchor="middle")
    b.rect(x + 146, y + 304, 94, 44, p.container, 15)
    b.text(x + 193, y + 331, "พลิกคำ", 12, p.ink, 800, anchor="middle")
    b.rect(x + 248, y + 304, 114, 44, "url(#v55_emerald_bevel)", 15)
    b.text(x + 305, y + 331, "✓ จำได้แล้ว", 12, "#FFFFFF", 800, anchor="middle")

    # 2×2 BENTO ROW: Swipeable Memory Stack + Exam Hub
    b.rect(x + 28, y + 378, 150, 14, "#E2E7F2", 10)
    p.card(x + 16, y + 384, 174, 158, 24, specular=True)
    b.text(x + 30, y + 409, "ระดับความจำ", 13.2, p.ink, 900)
    b.text(x + 30, y + 427, "จำแม่น 68% · ปัดสลับ", 10.6, p.muted, 600)
    bx = x + 31
    for lbl, bh, col in [("1", 18, "#CBD5E1"), ("2", 28, p.rose), ("3", 40, p.amber),
                         ("4", 58, "url(#v5_indigo)"), ("5", 48, "url(#v5_emerald)")]:
        b.rect(bx, y + 502 - bh, 22, bh, col, 7)
        b.text(bx + 11, y + 518, lbl, 10.5, p.muted, 700, anchor="middle", latin_display=True)
        bx += 30
    b.rect(x + 83, y + 528, 14, 5, p.brand, 2.5)
    b.circle(x + 104, y + 530.5, 2.5, "#CBD5E1")
    b.circle(x + 114, y + 530.5, 2.5, "#CBD5E1")

    p.card(x + 203, y + 384, 174, 158, 24, fill=p.brand_tint, stroke="#D4DAFC")
    b.circle(x + 236, y + 416, 18, p.brand)
    draw_icon(b, "target", x + 236, y + 416, 16, "#FFFFFF", "#C7D2FE")
    b.text(x + 219, y + 458, "คลังแบบฝึกหัด", 14.4, "#1E1B4B", 900)
    b.text(x + 219, y + 477, "6 โหมด · ซ่อม 5 คำผิด", 10.8, "#4338CA", 600)
    b.rect(x + 219, y + 492, 142, 36, "url(#v55_indigo_bevel)", 18)
    b.text(x + 290, y + 515, "เลือกโหมดฝึก →", 11.4, "#FFFFFF", 800, anchor="middle")

    # Quick Action Strip: Quests + 4-Way Import
    p.card(x + 16, y + 554, 174, 58, 20)
    b.circle(x + 42, y + 583, 16, p.amber_tint)
    draw_icon(b, "trophy", x + 42, y + 583, 16, p.amber_dark, "#FDE68A")
    b.text(x + 65, y + 579, "ภารกิจ 2/3", 12.4, p.ink, 800)
    b.text(x + 65, y + 596, "รับเพิ่ม +25 แต้ม", 10.6, p.muted, 600)

    p.card(x + 203, y + 554, 174, 58, 20)
    b.circle(x + 229, y + 583, 16, p.emerald_tint)
    draw_icon(b, "book", x + 229, y + 583, 15, p.emerald_dark, "#6EE7B7")
    b.text(x + 252, y + 579, "เพิ่มคำ 4 วิธี", 12.4, p.ink, 800)
    b.text(x + 252, y + 596, "CSV · คลัง A1", 10.6, p.muted, 600)

    p.tactile_cta(x + 16, y + 624, 361, 48, "เริ่มทบทวนอัจฉริยะ 5 นาที  →", r=22)

    # Golden Time Live Countdown Capsule
    p.card(x + 16, y + 688, 361, 66, 24, fill=p.amber_tint, stroke="#FDE68A")
    b.circle(x + 48, y + 721, 18, "#FFFFFF")
    draw_icon(b, "clock", x + 48, y + 721, 17, p.amber_dark, "#FCD34D")
    b.text(x + 76, y + 716, "ช่วงเวลาทอง · ทวน 7 คำ (เหลือ 18 น.)", 12.2, "#78350F", 900)
    b.text(x + 76, y + 735, "ทบทวนก่อนลืม ใช้เวลา ~2 นาที · +20 แต้ม", 10.6, "#92400E", 600)
    b.rect(x + 298, y + 701, 66, 40, "url(#v5_amber)", 20)
    b.text(x + 331, y + 726, "ทวนเลย", 11.4, "#FFFFFF", 800, anchor="middle")

    p.draw_bottom_nav(active_tab=0)


# ==============================================================================
# ROW 2: MASTERY-RING CATEGORIES (05), FILTERABLE LIST (06), PIN/SPEED DETAIL (07) & IMPORT (08)
# ==============================================================================

def draw_05_categories(p: PhoneV55) -> None:
    """V5.5 Upgrade: Mastery % Mini-Rings + Direct-Launch Pills on Hero Deck."""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    b.text(x + 20, y + 76, "คลังหมวดหมู่คำศัพท์", 22, p.ink, 900)
    b.rect(x + 278, y + 52, 99, 38, "url(#v55_indigo_bevel)", 19)
    b.text(x + 327.5, y + 76, "+ เพิ่มหมวด", 11.6, "#FFFFFF", 800, anchor="middle")

    cx = x + 16
    for lbl, sel in [("ทั้งหมด (6)", True), ("กำลังเรียน (3)", False), ("สร้างเอง (1)", False)]:
        cw = len(lbl) * 7.6 + 26
        b.rect(cx, y + 102, cw, 34, p.brand if sel else p.surface, 17, stroke="none" if sel else p.border)
        b.text(cx + cw / 2, y + 123.5, lbl, 11.2, "#FFFFFF" if sel else p.ink, 700, anchor="middle")
        cx += cw + 8

    decks = [
        ("การท่องเที่ยว (Travel)", "สนามบิน โรงแรม · พื้นฐาน A1", "plane", p.brand_tint, p.brand, "#818CF8", 9, 12, "75%", 18, True),
        ("อาหารและเครื่องดื่ม (Food)", "เมนูอาหาร รสชาติ การสั่งอาหาร", "food", p.amber_tint, p.amber_dark, "#FBBF24", 6, 10, "60%", 14, False),
        ("สัตว์โลก (Animals)", "สัตว์เลี้ยงและสัตว์ป่าน่ารู้", "paw", p.emerald_tint, p.emerald_dark, "#34D399", 4, 10, "40%", 10, False),
        ("ศัพท์ไอทีของฉัน", "หมวดคำศัพท์ที่สร้างเอง", "code", "#F3E8FF", "#6D28D9", "#C4B5FD", 2, 6, "33%", 8, False),
    ]
    dy = y + 150
    for title, desc, ico, ibg, ifg, isec, done, total, pct_s, ticks, show_quick in decks:
        h_card = 148 if show_quick else 120
        p.card(x + 16, dy, 361, h_card, 22, specular=True)
        b.rect(x + 30, dy + 16, 48, 48, ibg, 16)
        draw_icon(b, ico, x + 54, dy + 40, 22, ifg, isec)

        b.text(x + 90, dy + 35, title, 14.2, p.ink, 900)
        b.text(x + 90, dy + 55, desc, 11, p.muted, 500)

        # V5.5 Mini Mastery Tick Ring Top-Right of Every Category!
        draw_tick_ring(b, x + 344, dy + 38, 19, 24, ticks, ifg, "#E2E7F2", tick_len=4.5, stroke_w=2.0)
        b.text(x + 344, dy + 42, pct_s, 10.5, p.ink, 800, anchor="middle", latin_display=True)

        if show_quick:
            b.rect(x + 90, dy + 65, 86, 28, p.rose_tint, 14)
            b.text(x + 133, dy + 83.5, "ทวนด่วน 4", 10.6, p.rose_dark, 800, anchor="middle")
            b.rect(x + 182, dy + 65, 84, 28, p.brand_tint, 14)
            b.text(x + 224, dy + 83.5, "ฟัง-สะกด", 10.6, p.brand, 800, anchor="middle")
            b.rect(x + 272, dy + 65, 86, 28, p.emerald_tint, 14)
            b.text(x + 315, dy + 83.5, "เปิดดูคำ", 10.6, p.emerald_dark, 800, anchor="middle")

        bar_y = dy + h_card - 38
        tx = x + 30
        for ti in range(5):
            b.rect(tx, bar_y, 28, 7, ifg if ti < 3 else p.container, 3.5)
            tx += 32
        b.text(x + 30, bar_y + 24, f"จำแม่น {done}/{total} คำ", 10.8, p.muted, 700)

        b.rect(x + 278, bar_y - 6, 84, 34, p.container, 17)
        b.text(x + 320, bar_y + 15.5, "เปิดหมวด →", 10.8, p.ink, 800, anchor="middle")
        dy += h_card + 10

    p.card(x + 16, y + 706, 361, 48, 24, fill=p.surface, shadow=False)
    draw_icon(b, "search", x + 42, y + 730, 16, p.muted, "#94A3B8")
    b.text(x + 62, y + 735, "ค้นหาหมวดหมู่คำศัพท์...", 12, p.muted, 500)
    p.draw_bottom_nav(active_tab=1)


def draw_06_vocab_list(p: PhoneV55) -> None:
    """V5.5 Upgrade: Quick Filter Pills (ทั้งหมด · ถึงรอบทวน · คำใหม่ · จำแม่น) right below actions!"""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("การท่องเที่ยว (12 คำ)", "เริ่มฝึก →", p.brand_tint, p.brand)

    b.rect(x + 16, y + 104, 174, 44, "url(#v55_indigo_bevel)", 22)
    b.text(x + 103, y + 131, "+ เพิ่มคำ 4 วิธี", 12.2, "#FFFFFF", 800, anchor="middle")
    p.card(x + 203, y + 104, 174, 44, 22, fill=p.surface, stroke=p.brand, stroke_w=1.2, shadow=False)
    b.text(x + 290, y + 131, "โหลดชุดคำ A1", 12.2, p.brand, 800, anchor="middle")

    # V5.5 NEW: 1-Tap Word Filter Chips
    fx = x + 16
    for flbl, act in [("ทั้งหมด 12", True), ("ถึงรอบทวน 3", False), ("คำใหม่ 2", False), ("จำแม่น 5", False)]:
        fw = len(flbl) * 7.2 + 20
        b.rect(fx, y + 160, fw, 30, p.ink if act else p.surface, 15, stroke="none" if act else p.border)
        b.text(fx + fw / 2, y + 179.5, flbl, 10.6, "#FFFFFF" if act else p.muted, 700, anchor="middle")
        fx += fw + 6

    wy = y + 202
    for en, ipa, th, pos, lv, due, is_due in [
        ("airport", "/ˈeə.pɔːt/", "สนามบิน", "คำนาม", 4, "ทวนอีก 6 วัน", False),
        ("platform", "/ˈplæt.fɔːm/", "ชานชาลา", "คำนาม", 3, "ทวนอีก 2 วัน", False),
        ("ticket", "/ˈtɪk.ɪt/", "ตั๋วโดยสาร", "คำนาม", 5, "จำได้แม่นยำ", False),
        ("travel", "/ˈtræv.əl/", "เดินทาง", "คำกริยา", 2, "ถึงรอบทบทวนวันนี้", True),
        ("luggage", "/ˈlʌɡ.ɪdʒ/", "กระเป๋าเดินทาง", "คำนาม", 1, "คำศัพท์ใหม่", False),
    ]:
        pfg = p.emerald_dark if pos == "คำกริยา" else p.brand
        pbg = p.emerald_tint if pos == "คำกริยา" else p.brand_tint
        p.card(x + 16, wy, 361, 102, 20)
        b.text(x + 32, wy + 30, en, 17.5, p.ink, 900, latin_display=True)
        b.rect(x + 120, wy + 13, 58, 22, pbg, 11)
        b.text(x + 149, wy + 28, pos, 10.6, pfg, 800, anchor="middle")
        for di in range(5):
            b.rect(x + 188 + di * 11, wy + 20, 7, 10, pfg if di < lv else p.container, 2.5)
        b.text(x + 32, wy + 56, f"{th}  ·  {ipa}", 12.2, p.ink, 600)
        b.text(x + 32, wy + 80, f"● {due}", 10.8, p.rose_dark if is_due else p.muted, 700)

        b.circle(x + 286, wy + 51, 22, p.brand_tint)
        draw_icon(b, "speaker", x + 286, wy + 51, 17, p.brand, "#818CF8")
        b.circle(x + 340, wy + 51, 22, p.container)
        draw_icon(b, "edit", x + 340, wy + 51, 15, p.ink, "#94A3B8")
        wy += 109

    p.card(x + 16, y + 758, 361, 48, 24, fill=p.surface, shadow=False)
    draw_icon(b, "search", x + 42, y + 782, 16, p.muted, "#94A3B8")
    b.text(x + 62, y + 787, "ค้นหาคำศัพท์ภาษาอังกฤษ หรือภาษาไทย...", 12, p.muted, 500)


def draw_07_word_detail(p: PhoneV55) -> None:
    """V5.5 Upgrade: Pin/Favorite Star Toggle + 0.8x Slow / 1.0x Normal Speed Pill!"""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("รายละเอียดคำศัพท์", "ระดับ 4/5", p.emerald_tint, p.emerald_dark)

    b.rect(x + 16, y + 108, 361, 194, "url(#v5_indigo_deep)", 26, filter_id="v55_hero_glow")
    b.rect(x + 34, y + 124, 64, 24, "rgba(255,255,255,0.16)", 12)
    b.text(x + 66, y + 140, "คำนาม", 10.8, "#FFFFFF", 800, anchor="middle")
    b.rect(x + 106, y + 124, 78, 24, "rgba(251,191,36,0.22)", 12)
    b.text(x + 145, y + 140, "พื้นฐาน A1", 10.6, "#FDE68A", 800, anchor="middle")
    # V5.5 NEW: Bookmark / Pin Star Button Top-Right!
    b.circle(x + 346, y + 136, 18, "rgba(251,191,36,0.22)")
    draw_icon(b, "star", x + 346, y + 136, 16, "#FDE68A", "#F59E0B")

    b.text(x + 196.5, y + 194, "air · port", 38, "#FFFFFF", 900, anchor="middle", latin_display=True)
    b.text(x + 196.5, y + 221, "/ˈeə.pɔːt/  ·  สนามบิน", 14, "#E0E7FF", 700, anchor="middle")
    # US + UK + 0.8x Speed Pill!
    for bx_s, bw_s, lbl in [(x + 34, 106, "เสียง US"), (x + 148, 106, "เสียง UK")]:
        b.rect(bx_s, y + 240, bw_s, 42, "rgba(255,255,255,0.16)", 21)
        draw_icon(b, "speaker", bx_s + 24, y + 261, 15, "#FFFFFF", "#A5B4FC")
        b.text(bx_s + 64, y + 266, lbl, 11.8, "#FFFFFF", 800, anchor="middle")
    b.rect(x + 262, y + 240, 96, 42, "rgba(52,211,153,0.22)", 21)
    b.text(x + 310, y + 266, "ช้า 0.8x", 11.6, "#A7F3D0", 800, anchor="middle")

    p.card(x + 16, y + 316, 361, 110, 24, specular=True)
    b.text(x + 34, y + 343, "ระดับความแม่นยำของคำนี้", 13, p.ink, 800)
    b.rect(x + 262, y + 326, 98, 26, p.emerald_tint, 13)
    b.text(x + 311, y + 343, "ทวนอีก 6 วัน", 10.8, p.emerald_dark, 800, anchor="middle")
    for i in range(20):
        b.rect(x + 34 + i * 16.4, y + 362, 11, 20, p.emerald if i < 16 else p.container, 3.5)
    b.text(x + 34, y + 408, "ตอบถูกต่อเนื่อง 4 ครั้ง  ·  อัตราจำได้ 94%", 11.2, p.muted, 700)

    p.card(x + 16, y + 440, 361, 90, 24)
    b.text(x + 34, y + 467, "ตระกูลคำศัพท์และรูปผันที่เกี่ยวข้อง", 12.6, p.ink, 800)
    lx = x + 34
    for wlbl, wbg, wfg in [("airport (n)", p.brand_tint, p.brand), ("airports (pl)", "#F3E8FF", "#6D28D9"), ("airline (n)", p.emerald_tint, p.emerald_dark)]:
        b.rect(lx, y + 480, 102, 36, wbg, 14)
        b.text(lx + 51, y + 503, wlbl, 11.2, wfg, 800, anchor="middle", latin_display=True)
        lx += 111

    p.card(x + 16, y + 544, 361, 104, 24, fill=p.amber_tint, stroke="#FDE68A")
    draw_icon(b, "bulb", x + 42, y + 568, 16, p.amber_dark, "#FDE68A")
    b.text(x + 60, y + 573, "ประโยคตัวอย่างการใช้งานจริง", 12.2, p.amber_dark, 800)
    b.text(x + 34, y + 602, "We arrive at the airport at 8 AM.", 14.4, p.ink, 800, latin_display=True)
    b.text(x + 34, y + 626, "พวกเราถึงสนามบินเวลา 8 โมงเช้า", 12, "#78350F", 600)

    p.card(x + 16, y + 662, 361, 52, 20, fill=p.surface)
    draw_icon(b, "book", x + 42, y + 688, 17, p.brand, "#818CF8")
    b.text(x + 62, y + 693, "เปิดดูความหมายเพิ่มเติมใน Longdo Dict", 12.2, p.ink, 800)
    b.text(x + 354, y + 693, "↗", 16, p.brand, 800, anchor="middle")

    p.tactile_cta(x + 16, y + 730, 361, 50, "ฝึกคำศัพท์นี้ทันที  →", r=22)


def draw_08_4way_import(p: PhoneV55) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("เพิ่มคำศัพท์ (4 วิธี)", "Travel", p.brand_tint, p.brand)

    tabs = [("พิมพ์เอง", False, 82), ("CSV / JSON", True, 96), ("ดึงคำ 1-50", False, 86), ("ชุด A1", False, 82)]
    tx = x + 16
    for lbl, act, tw in tabs:
        b.rect(tx, y + 106, tw, 44, "url(#v55_indigo_bevel)" if act else p.surface, 16,
               stroke="none" if act else p.border)
        b.text(tx + tw / 2, y + 132.5, lbl, 11.2, "#FFFFFF" if act else p.ink, 800, anchor="middle")
        tx += tw + 5

    p.card(x + 16, y + 164, 361, 166, 24, specular=True)
    b.text(x + 32, y + 190, "วางรายการคำศัพท์จากชีทหรือไฟล์ CSV / JSON", 12.6, p.ink, 800)
    b.rect(x + 30, y + 202, 333, 84, "#171E36", 16)
    b.text(x + 44, y + 225, "airport, สนามบิน, We arrive at the airport.", 10.6, "#A7F3D0", 600, latin_display=True)
    b.text(x + 44, y + 246, "passport, หนังสือเดินทาง, Show your passport.", 10.6, "#A7F3D0", 600, latin_display=True)
    b.text(x + 44, y + 267, "luggage, กระเป๋าเดินทาง, Heavy luggage.", 10.6, "#A7F3D0", 600, latin_display=True)
    b.text(x + 32, y + 312, "✓ พบ 3 คำพร้อมนำเข้า · ไม่มีคำซ้ำในหมวดนี้", 11.2, p.emerald_dark, 800)

    b.text(x + 20, y + 356, "ตัวอย่างคำศัพท์ที่จะเพิ่ม (แตะเลือกได้)", 12.4, p.ink, 800)
    p.card(x + 16, y + 368, 361, 180, 24)
    for idx, (en, th, ex) in enumerate([
        ("airport", "สนามบิน", "We arrive at the airport."),
        ("passport", "หนังสือเดินทาง", "Show your passport."),
        ("luggage", "กระเป๋าเดินทาง", "Heavy luggage."),
    ]):
        iy = y + 380 + idx * 54
        b.rect(x + 28, iy, 337, 46, p.container, 14)
        b.rect(x + 40, iy + 13, 20, 20, p.emerald, 6)
        draw_icon(b, "check", x + 50, iy + 23, 12, "#FFFFFF", "#FFFFFF")
        b.text(x + 72, iy + 22, f"{en}  —  {th}", 12.4, p.ink, 800)
        b.text(x + 72, iy + 39, ex, 10.6, p.muted, 500, latin_display=True)

    p.tactile_cta(x + 16, y + 560, 361, 48, "บันทึก 3 คำลงหมวดการท่องเที่ยว  ✓", r=20)

    p.card(x + 16, y + 630, 361, 148, 24, fill=p.brand_tint, stroke="#D4DAFC")
    b.circle(x + 54, y + 670, 20, p.brand)
    draw_icon(b, "book", x + 54, y + 670, 17, "#FFFFFF", "#C7D2FE")
    b.text(x + 88, y + 664, "หรือโหลดชุดคำพื้นฐาน A1 ใน 1 แตะ", 13.2, "#1E1B4B", 900)
    b.text(x + 88, y + 684, "มีคำอ่าน เสียงออกเสียง และประโยคตัวอย่างครบ", 11, "#4338CA", 600)
    px = x + 28
    for plbl in ["+ Travel (30)", "+ Food (25)", "+ Daily (40)"]:
        b.rect(px, y + 712, 106, 44, "#FFFFFF", 20, stroke="#D4DAFC")
        b.text(px + 53, y + 739, plbl, 11.2, p.brand, 800, anchor="middle", latin_display=True)
        px += 115


# ==============================================================================
# ROW 3: DURATION-TAGGED EXAM HUB (09), KINETIC FLASHCARD (10), LEXI QUIZ (11) & KEYCAP DICTATION (12)
# ==============================================================================

def draw_09_exam_hub(p: PhoneV55) -> None:
    """V5.5 Upgrade: Every mode card shows clear Time + Reward micro-tag to lower start friction!"""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("คลังแบบฝึกและทดสอบ", "6 โหมด", p.brand_tint, p.brand)

    p.card(x + 16, y + 108, 174, 138, 24, fill=p.rose_tint, stroke="#FECDD3")
    b.circle(x + 48, y + 140, 18, p.rose)
    draw_icon(b, "flame", x + 48, y + 140, 16, "#FFFFFF", "#FEF08A")
    b.text(x + 30, y + 184, "คลินิกซ่อมคำผิด", 14, p.rose_dark, 900)
    b.text(x + 30, y + 204, "คัดเฉพาะ 5 คำที่ผิดบ่อย", 11, "#9F1239", 600)
    b.text(x + 30, y + 228, "เข้าซ่อมคำ →", 11.4, p.rose_dark, 800)

    b.rect(x + 203, y + 108, 174, 138, "url(#v5_indigo_deep)", 24, filter_id="v55_hero_glow")
    b.circle(x + 235, y + 140, 18, "rgba(255,255,255,0.16)")
    draw_icon(b, "clock", x + 235, y + 140, 16, "#FFFFFF", "#A5B4FC")
    b.text(x + 217, y + 184, "สอบจับเวลา", 14, "#FFFFFF", 900)
    b.text(x + 217, y + 204, "ท้าทายสถิติเวลาเดิม", 11, "#C7D2FE", 600)
    b.text(x + 217, y + 228, "เริ่มทดสอบ →", 11.4, "#FDE68A", 800)

    b.text(x + 20, y + 276, "เลือกโหมดแบบฝึกหัด (รู้เวลาและแต้มก่อนเริ่ม)", 12.8, p.ink, 900)

    modes = [
        ("แฟลชการ์ดปัด", "ปัดทบทวนเร็ว", "~1 น. · +10", "cards", p.brand_tint, p.brand, "#818CF8"),
        ("ควิซ 4 ตัวเลือก", "เลือกความหมาย", "~2 น. · +15", "target", p.emerald_tint, p.emerald_dark, "#34D399"),
        ("จับคู่ 3 หัวใจ", "จับคู่ EN-TH", "~1 น. · +20", "swap", p.rose_tint, p.rose_dark, "#FDA4AF"),
        ("ฟังและสะกดคำ", "ฟังแล้วสะกด", "~2 น. · +25", "speaker", "#F3E8FF", "#6D28D9", "#C4B5FD"),
        ("ฝึกออกเสียง", "เช็กสำเนียง", "~2 น. · +20", "mic", p.amber_tint, p.amber_dark, "#FCD34D"),
        ("เรียงประโยค A1", "ใช้ในประโยคจริง", "~3 น. · +25", "book", p.container, p.ink, "#94A3B8"),
    ]
    for idx, (ttl, sub, meta, ico, ibg, ifg, isec) in enumerate(modes):
        mr, mc = divmod(idx, 2)
        mx = x + 16 + mc * 187
        my = y + 292 + mr * 134
        p.card(mx, my, 174, 120, 22, specular=True)
        b.rect(mx + 14, my + 14, 42, 42, ibg, 14)
        draw_icon(b, ico, mx + 35, my + 35, 19, ifg, isec)
        # Duration + Reward Micro-Badge Top-Right!
        b.rect(mx + 86, my + 16, 74, 24, p.container, 12)
        b.text(mx + 123, my + 32, meta, 10.2, p.ink, 700, anchor="middle")
        b.text(mx + 14, my + 82, ttl, 13.4, p.ink, 900)
        b.text(mx + 14, my + 102, sub, 10.8, p.muted, 600)

    p.tactile_cta(x + 16, y + 714, 361, 50, "สุ่มแบบฝึกผสมอัตโนมัติ (~3 นาที)  →", r=22)


def draw_10_flashcard(p: PhoneV55) -> None:
    """V5.5 Upgrade: Kinetic Floating +15 Trail Badge + Tactile 3D Swipe Stack."""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("แฟลชการ์ดทบทวน", "คอมโบ x1.5", p.amber_tint, p.amber_dark)

    b.rect(x + 20, y + 106, 353, 7, p.container, 3.5)
    b.rect(x + 20, y + 106, 152, 7, "url(#v5_indigo)", 3.5)

    b.rect(x + 20, y + 128, 136, 30, p.rose_tint, 15)
    b.text(x + 88, y + 147.5, "← ปัดซ้าย: ทวนใหม่", 10.8, p.rose_dark, 800, anchor="middle")
    b.rect(x + 237, y + 128, 136, 30, p.emerald_tint, 15)
    b.text(x + 305, y + 147.5, "ปัดขวา: จำได้แล้ว →", 10.8, p.emerald_dark, 800, anchor="middle")

    # 3-Card Physical Deck Depth!
    b.rect(x + 56, y + 196, 281, 354, "#DCE1EE", 28, transform=f"rotate(-6 {x+196.5} {y+370})")
    b.rect(x + 46, y + 190, 301, 360, "#E8ECF6", 28, transform=f"rotate(-3 {x+196.5} {y+370})")
    b.group_open(transform=f"rotate(2.2 {x+196.5} {y+370})")
    p.card(x + 30, y + 184, 333, 378, 28, stroke=p.emerald, stroke_w=2.4, specular=True)
    b.rect(x + 48, y + 206, 62, 26, p.brand_tint, 13)
    b.text(x + 79, y + 223, "คำนาม", 10.8, p.brand, 800, anchor="middle")
    b.rect(x + 200, y + 206, 142, 26, p.emerald_tint, 13)
    b.text(x + 271, y + 223, "✓ จำได้แล้ว +15 แต้ม", 10.8, p.emerald_dark, 900, anchor="middle")
    b.text(x + 196.5, y + 312, "Map", 48, p.ink, 900, anchor="middle", latin_display=True)
    b.text(x + 196.5, y + 342, "/mæp/", 14.5, p.muted, 600, anchor="middle", latin_display=True)
    b.path(f"M{x+74} {y+370} L{x+319} {y+370}", stroke=p.border, stroke_w=1.4)
    b.text(x + 196.5, y + 410, "แผนที่", 26, p.emerald_dark, 900, anchor="middle")
    b.text(x + 196.5, y + 442, "“ I use a map to travel. ”", 13.2, p.ink, 700, anchor="middle", latin_display=True)
    b.rect(x + 114, y + 480, 165, 44, p.brand_tint, 22)
    draw_icon(b, "speaker", x + 142, y + 502, 16, p.brand, "#818CF8")
    b.text(x + 208, y + 507, "ฟังเสียงออกเสียง", 12, p.brand, 800, anchor="middle")
    b.group_close()

    # Kinetic Floating Sparkle Trail Top-Right of Tilted Card
    b.circle(x + 356, y + 178, 16, p.amber_tint, stroke=p.amber, stroke_w=1.4)
    draw_icon(b, "sparkle", x + 356, y + 178, 15, p.amber_dark, "#FDE68A")

    b.text(x + 196.5, y + 608, "ประเมินความแม่นยำเพื่อกำหนดรอบทบทวนถัดไป", 11.4, p.muted, 700, anchor="middle")
    b.rect(x + 16, y + 626, 74, 62, p.rose_tint, 16)
    b.text(x + 53, y + 654, "ลืม", 12.6, p.rose_dark, 900, anchor="middle")
    b.text(x + 53, y + 674, "10 นาที", 10.6, p.muted, 600, anchor="middle")

    b.rect(x + 95, y + 626, 74, 62, p.amber_tint, 16)
    b.text(x + 132, y + 654, "ยาก", 12.6, p.amber_dark, 900, anchor="middle")
    b.text(x + 132, y + 674, "1 วัน", 10.6, p.muted, 600, anchor="middle")

    b.rect(x + 174, y + 625, 124, 68, "#047857", 24)
    b.rect(x + 174, y + 622, 124, 68, "url(#v55_emerald_bevel)", 24, filter_id="v5_card")
    b.text(x + 236, y + 653, "พอได้ ✓", 14, "#FFFFFF", 900, anchor="middle")
    b.text(x + 236, y + 675, "ทวนอีก 4 วัน", 10.8, "#D1FAE5", 700, anchor="middle")

    b.rect(x + 303, y + 626, 74, 62, p.brand_tint, 16)
    b.text(x + 340, y + 654, "ง่าย", 12.6, p.brand, 900, anchor="middle")
    b.text(x + 340, y + 674, "10 วัน", 10.6, p.muted, 600, anchor="middle")

    p.tactile_cta(x + 16, y + 714, 361, 50, "ไปต่อแบบฝึกถัดไป  →", r=22)


def draw_11_meaning_quiz(p: PhoneV55) -> None:
    """V5.5 Upgrade: Lexi Mini Reaction Mascot peeking cheerfully inside the Instant Feedback Sheet!"""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("แบบทดสอบความหมาย · 1/10", "x1.5 🔥", p.amber_tint, p.amber_dark)

    b.rect(x + 20, y + 104, 353, 7, p.container, 3.5)
    b.rect(x + 20, y + 104, 110, 7, "url(#v5_indigo)", 3.5)

    p.card(x + 16, y + 124, 361, 148, 26, specular=True)
    b.rect(x + 162, y + 140, 69, 24, p.brand_tint, 12)
    b.text(x + 196.5, y + 156, "คำนาม", 10.8, p.brand, 800, anchor="middle")
    b.text(x + 196.5, y + 206, "Map", 40, p.ink, 900, anchor="middle", latin_display=True)
    b.rect(x + 114, y + 220, 165, 38, p.brand_tint, 19)
    draw_icon(b, "speaker", x + 142, y + 239, 15, p.brand, "#818CF8")
    b.text(x + 208, y + 244, "ฟังเสียงออกเสียง", 11.8, p.brand, 800, anchor="middle")

    oy = y + 286
    for lbl, right in [("1.  หนังสือเดินทาง", False), ("2.  แผนที่", True), ("3.  จุดหมายปลายทาง", False), ("4.  กระเป๋าเดินทาง", False)]:
        p.card(x + 16, oy, 361, 52, 18,
               fill=p.emerald_tint if right else p.surface,
               stroke=p.emerald if right else p.border,
               stroke_w=2.0 if right else 1.0)
        b.text(x + 34, oy + 31, lbl, 13.6, p.emerald_dark if right else p.ink, 800 if right else 600)
        if right:
            b.rect(x + 284, oy + 12, 80, 28, p.emerald, 14)
            b.text(x + 324, oy + 30.5, "✓ ถูกต้อง", 10.8, "#FFFFFF", 800, anchor="middle")
        oy += 60

    # Instant Explanation Sheet WITH Living Lexi Cheer Reaction!
    p.card(x + 16, y + 540, 361, 250, 26, stroke=p.emerald, stroke_w=1.5, specular=True)
    draw_lexi_v5(b, x + 336, y + 576, scale=0.64, mood="cheering", accessory="glasses")
    b.rect(x + 34, y + 556, 134, 26, p.emerald_tint, 13)
    b.text(x + 101, y + 573, "✓ เก่งมาก! ตอบถูก", 11.2, p.emerald_dark, 800, anchor="middle")
    b.text(x + 34, y + 604, "Map = แผนที่ (คำนาม)", 15, p.ink, 900)
    b.rect(x + 34, y + 618, 156, 48, p.emerald_tint, 14)
    b.text(x + 46, y + 636, "คำตอบที่เลือก", 10.6, p.muted, 600)
    b.text(x + 46, y + 656, "แผนที่ ✓", 12.6, p.emerald_dark, 800)
    b.rect(x + 202, y + 618, 156, 48, p.amber_tint, 14)
    b.text(x + 214, y + 636, "รางวัล (คอมโบ x1.5)", 10.6, p.muted, 600)
    b.text(x + 214, y + 656, "+15 แต้ม", 12.6, p.amber_dark, 800)
    b.rect(x + 34, y + 676, 324, 34, p.container, 12)
    b.text(x + 48, y + 698, "ตัวอย่าง: I use a map to travel.", 11.6, p.ink, 700, latin_display=True)
    p.tactile_cta(x + 34, y + 720, 325, 48, "ไปต่อโหมดฟังและสะกดคำ  →", "url(#v55_emerald_bevel)", "#047857", r=20)


def draw_12_audio_dictation(p: PhoneV55) -> None:
    """V5.5 Upgrade: Tactile 3D Keycap Spelling Tiles + Interactive 0.8x/1.0x Speed Pill inside Acoustic Box!"""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("ฝึกฟังและสะกดคำ", "ข้อ 3/10", p.brand_tint, p.brand)

    draw_wave_line(b, x + 24, y + 112, 345, 210, col=p.brand, track_col="#DCE1EE")

    # Nested Acoustic Studio Box with 0.8x Speed Pill
    b.rect(x + 16, y + 132, 361, 168, "url(#v5_acoustic)", 26, filter_id="v55_hero_glow")
    b.text(x + 34, y + 158, "ฟังเสียงแล้วสะกดให้ถูกต้อง", 12, "#C7D2FE", 700)
    b.rect(x + 280, y + 141, 82, 26, "rgba(52,211,153,0.20)", 13)
    b.text(x + 321, y + 158, "ช้า 0.8x", 10.6, "#A7F3D0", 800, anchor="middle")

    b.circle(x + 196.5, y + 218, 36, "url(#v55_indigo_bevel)")
    b.circle(x + 196.5, y + 218, 46, "#6366F1", opacity=0.22)
    draw_icon(b, "speaker", x + 196.5, y + 218, 26, "#FFFFFF", "#A5B4FC")
    for si, sh in enumerate([12, 24, 16, 28, 14]):
        b.rect(x + 64 + si * 14, y + 218 - sh / 2, 5, sh, "#818CF8", 2.5)
        b.rect(x + 264 + si * 14, y + 218 - sh / 2, 5, sh, "#34D399", 2.5)
    b.text(x + 196.5, y + 282, "แตะปุ่มกลางเพื่อฟังซ้ำได้ไม่จำกัด", 11, "#94A3B8", 600, anchor="middle")

    # V5.5 Tactile 3D Keycap Spelling Tiles!
    p.card(x + 16, y + 316, 361, 204, 26, specular=True)
    b.text(x + 196.5, y + 346, "คำใบ้ความหมาย: “ แผนที่ ” (3 ตัวอักษร)", 12.6, p.ink, 800, anchor="middle")
    for idx, (ch, st) in enumerate([("M", "ok"), ("a", "ok"), ("p", "cur")]):
        sx = x + 76 + idx * 84
        lip_col = p.emerald if st == "ok" else p.brand
        bg_col = p.emerald_tint if st == "ok" else p.brand_tint
        fg_col = p.emerald_dark if st == "ok" else p.brand
        b.rect(sx, y + 368, 72, 74, lip_col, 20)
        b.rect(sx, y + 364, 72, 74, bg_col, 20, stroke=lip_col, stroke_w=2.0)
        b.text(sx + 36, y + 413, ch, 32, fg_col, 900, anchor="middle", latin_display=True)

    px = x + 64
    for lbl, cw, bg, fg in [("M ✓", 48, p.emerald_tint, p.emerald_dark), ("a ✓", 48, p.emerald_tint, p.emerald_dark),
                            ("p ✓", 48, p.emerald_tint, p.emerald_dark), ("ชัด 96%", 98, p.brand_tint, p.brand)]:
        b.rect(px, y + 464, cw, 32, bg, 16)
        b.text(px + cw / 2, y + 484.5, lbl, 11.2, fg, 800, anchor="middle", latin_display=True)
        px += cw + 8

    p.card(x + 16, y + 538, 174, 50, 20)
    draw_icon(b, "mic", x + 48, y + 563, 17, p.brand, "#818CF8")
    b.text(x + 114, y + 568, "ฝึกพูดออกเสียง", 12, p.ink, 800, anchor="middle")

    p.card(x + 203, y + 538, 174, 50, 20, fill=p.amber_tint, stroke="#FDE68A")
    draw_icon(b, "bulb", x + 235, y + 563, 17, p.amber_dark, "#FCD34D")
    b.text(x + 300, y + 568, "ขอคำใบ้ 1 ตัว", 12, p.amber_dark, 800, anchor="middle")

    p.tactile_cta(x + 16, y + 608, 361, 50, "ตรวจคำตอบและไปต่อ  →", r=22)
    p.card(x + 16, y + 676, 361, 46, 20, fill=p.surface, shadow=False)
    b.text(x + 196.5, y + 704, "สลับเป็นโหมดพิมพ์ / ข้ามเสียงชั่วคราว", 12, p.muted, 700, anchor="middle")


# ==============================================================================
# ROW 4: MATCHING PAIRS (13), SENTENCE BUILDER (14), PB CELEBRATION (15) & COACHING ANALYTICS (16)
# ==============================================================================

def draw_13_matching_pairs(p: PhoneV55) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("จับคู่คำศัพท์", "00:24", p.container, p.ink)

    p.card(x + 16, y + 106, 361, 46, 23)
    for hi in range(3):
        draw_heart(b, x + 44 + hi * 24, y + 129, 18, p.rose if hi < 2 else "#DCE1EE")
    b.text(x + 128, y + 134, "เหลือ 2 / 3 หัวใจ", 11.6, p.ink, 700)
    b.rect(x + 286, y + 116, 78, 26, p.amber_tint, 13)
    b.text(x + 325, y + 133, "x1.5 🔥", 11, p.amber_dark, 800, anchor="middle")

    b.text(x + 196.5, y + 178, "แตะจับคู่คำภาษาอังกฤษกับความหมายภาษาไทย", 11.8, p.muted, 600, anchor="middle")

    left_words = [("airport", "matched"), ("ticket", "selected"), ("luggage", "idle"), ("platform", "idle"), ("travel", "idle")]
    right_words = [("กระเป๋าเดินทาง", "idle"), ("สนามบิน", "matched"), ("เดินทาง", "idle"), ("ตั๋วโดยสาร", "selected"), ("ชานชาลา", "idle")]
    ty = y + 196
    for idx in range(5):
        en, lst = left_words[idx]
        th, rst = right_words[idx]
        for col_x, txt, st, is_lat in [(x + 16, en, lst, True), (x + 203, th, rst, False)]:
            if st == "matched":
                bg, fg, bd = p.emerald_tint, p.emerald_dark, p.emerald
            elif st == "selected":
                bg, fg, bd = p.brand_tint, p.brand, p.brand
            else:
                bg, fg, bd = p.surface, p.ink, p.border
            if st == "selected":
                b.rect(col_x, ty + 3, 174, 72, p.brand, 20)
            p.card(col_x, ty, 174, 72, 20, fill=bg, stroke=bd, stroke_w=2.0 if st != "idle" else 1.0)
            b.text(col_x + 87, ty + 42, txt, 14.5 if is_lat else 13.8, fg, 800 if st != "idle" else 700,
                   anchor="middle", latin_display=is_lat)
            if st == "matched":
                b.text(col_x + 156, ty + 24, "✓", 12, p.emerald_dark, 900, anchor="middle")
        ty += 84

    p.card(x + 16, y + 630, 361, 58, 20, fill=p.brand_tint, stroke="#D4DAFC")
    b.text(x + 196.5, y + 655, "กำลังจับคู่: “ ticket ”  ↔  “ ตั๋วโดยสาร ”", 12.6, p.brand, 900, anchor="middle")
    b.text(x + 196.5, y + 675, "จับคู่ถูกแล้ว 2 / 5 คู่ · ตอบไวรับโบนัสคอมโบ", 10.8, p.muted, 600, anchor="middle")

    p.tactile_cta(x + 16, y + 704, 361, 50, "ยืนยันคู่ที่เลือก  →", r=22)


def draw_14_sentence_builder(p: PhoneV55) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("เรียงประโยคใช้งานจริง", "ออฟไลน์", p.emerald_tint, p.emerald_dark)
    b.rect(x + 20, y + 106, 353, 7, p.container, 3.5)
    b.rect(x + 20, y + 106, 353, 7, "url(#v5_emerald)", 3.5)

    p.card(x + 16, y + 128, 361, 102, 24, specular=True)
    b.text(x + 34, y + 156, "ความหมายประโยคเป้าหมาย:", 11.4, p.muted, 700)
    b.text(x + 34, y + 186, "“ ฉันใช้แผนที่สำหรับการเดินทาง ”", 16.5, p.ink, 900)
    b.text(x + 34, y + 212, "ระบบเรียงประโยคพื้นฐาน A1 · ใช้งานได้แม้ไม่มีอินเทอร์เน็ต", 10.8, p.emerald_dark, 700)

    p.card(x + 16, y + 244, 361, 152, 24)
    b.text(x + 34, y + 272, "ประโยคที่คุณเรียง (สีแยกตามหน้าที่คำ):", 11.6, p.muted, 700)
    pos_chip = {"noun": (p.brand_tint, p.brand, "#C7D2FE"), "verb": (p.emerald_tint, p.emerald_dark, "#A7F3D0"), "fn": (p.container, p.ink, "#CBD5E1")}
    px, py = x + 34, y + 292
    for w_txt, ww, kind in [("I", 46, "fn"), ("use", 60, "verb"), ("a", 42, "fn"), ("map", 64, "noun"), ("to", 46, "fn"), ("travel", 74, "verb")]:
        if px + ww > x + 356:
            px, py = x + 34, py + 48
        cbg, cfg, clip = pos_chip[kind]
        b.rect(px, py + 2.5, ww, 40, clip, 14)
        b.rect(px, py, ww, 40, cbg, 14)
        b.text(px + ww / 2, py + 25, w_txt, 13.4, cfg, 800, anchor="middle", latin_display=True)
        px += ww + 8

    b.text(x + 20, y + 428, "คลังคำศัพท์ให้เลือกแตะ:", 12, p.ink, 800)
    bx = x + 20
    for w_txt, ww in [("map", 62), ("travel", 72), ("use", 58), ("I", 44), ("to", 44)]:
        p.card(bx, y + 444, ww, 42, 14)
        b.text(bx + ww / 2, y + 470, w_txt, 13.2, p.muted, 700, anchor="middle", latin_display=True)
        bx += ww + 8

    p.card(x + 16, y + 514, 361, 68, 20, fill=p.amber_tint, stroke="#FDE68A")
    b.text(x + 34, y + 540, "โครงสร้างพื้นฐาน: ประธาน + กริยา + กรรม", 12, p.amber_dark, 800)
    b.text(x + 34, y + 563, "● สีน้ำเงิน = คำนาม  ·  ● สีเขียว = คำกริยา", 11, "#78350F", 700)

    p.tactile_cta(x + 16, y + 606, 361, 50, "ตรวจสอบประโยคและสรุปผล  →", "url(#v55_emerald_bevel)", "#047857", r=22)
    p.card(x + 16, y + 676, 361, 46, 20, fill=p.surface, shadow=False)
    b.text(x + 196.5, y + 704, "ล้างประโยคเพื่อเรียงใหม่", 12.6, p.muted, 700, anchor="middle")


def draw_15_celebration_score(p: PhoneV55) -> None:
    """V5.5 Upgrade: Concrete Before -> After Personal Best Comparison Pill inside Celebration Card!"""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("สรุปผลแบบฝึกหัด", "สถิติใหม่!", p.amber_tint, p.amber_dark)

    b.rect(x + 22, y + 106, 349, 520, "url(#v5_indigo_deep)", 30, filter_id="v55_hero_glow")
    for cx_c, cy_c, r_c, col_c in [
        (x + 64, y + 144, 4, "#FBBF24"), (x + 324, y + 150, 5, "#34D399"),
        (x + 92, y + 210, 3.5, "#F472B6"), (x + 308, y + 224, 4, "#60A5FA"),
        (x + 56, y + 276, 3, "#FDE68A"), (x + 338, y + 286, 3.5, "#A78BFA"),
    ]:
        b.circle(cx_c, cy_c, r_c, col_c, opacity=0.88)

    b.rect(x + 108, y + 124, 177, 26, "rgba(251,191,36,0.22)", 13)
    b.text(x + 196.5, y + 141, "ทำลายสถิติเวลาเดิมแล้ว!", 11, "#FDE68A", 800, anchor="middle")

    draw_lexi_v5(b, x + 196.5, y + 202, scale=1.04, mood="proud", accessory="scholar_cap")
    b.text(x + 196.5, y + 266, "เร็วขึ้น -4.2 วินาที!", 19, "#FFFFFF", 900, anchor="middle")

    # V5.5 NEW: Concrete Before -> After Comparison Pill!
    b.rect(x + 56, y + 280, 281, 30, "rgba(255,255,255,0.12)", 15)
    b.text(x + 196.5, y + 299.5, "สถิติเดิม 00:45  →  สถิติใหม่ 00:41", 11.4, "#A7F3D0", 800, anchor="middle")

    draw_tick_ring(b, x + 196.5, y + 374, 51, 24, 19, "#34D399", "rgba(255,255,255,0.16)", tick_len=9.5, stroke_w=3.5)
    b.text(x + 196.5, y + 379, "8/10", 26, "#FFFFFF", 900, anchor="middle", latin_display=True)
    b.text(x + 196.5, y + 399, "แม่นยำ 80%", 10.6, "#A7F3D0", 700, anchor="middle")

    for bx_p, val, sub, vc in [(x + 42, "+120 แต้ม", "คอมโบ x1.5", "#FDE68A"),
                               (x + 147, "5 วัน", "สตรีคต่อเนื่อง", "#FDA4AF"),
                               (x + 252, "+3 คำ", "จำแม่นขึ้น", "#A7F3D0")]:
        b.rect(bx_p, y + 452, 98, 56, "rgba(255,255,255,0.10)", 16)
        b.text(bx_p + 49, y + 477, val, 13.6, vc, 900, anchor="middle")
        b.text(bx_p + 49, y + 497, sub, 10.6, "#CBD5E1", 600, anchor="middle")

    b.rect(x + 42, y + 526, 309, 40, "rgba(16,185,129,0.20)", 16)
    b.text(x + 196.5, y + 551, "✓ บันทึกสถิติและปรับตารางทบทวนอัตโนมัติแล้ว", 11.2, "#A7F3D0", 800, anchor="middle")
    b.text(x + 196.5, y + 600, "@natapong  ·  LexiQuest", 10.6, "#94A3B8", 600, anchor="middle", latin_display=True)

    p.tactile_cta(x + 20, y + 644, 353, 50, "แชร์การ์ดความสำเร็จ (9:16)  ↗", r=22)
    p.card(x + 20, y + 712, 353, 48, 22, fill=p.surface, shadow=False)
    b.text(x + 196.5, y + 741, "ดูสถิติความจำและปฏิทินสตรีค  →", 12.6, p.brand, 800, anchor="middle")


def draw_16_analytics(p: PhoneV55) -> None:
    """V5.5 Upgrade: Actionable Smart Coaching Tip Banner turning charts into immediate motivation!"""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("สถิติการเรียนรู้", "28 วัน", p.brand_tint, p.brand)

    for idx, (val, lbl, col, bg) in enumerate([
        ("68%", "คำที่จำแม่น", p.emerald_dark, p.emerald_tint),
        ("92%", "เรียนจบรอบ", p.brand, p.brand_tint),
        ("84%", "ความแม่นยำ", p.amber_dark, p.amber_tint),
    ]):
        kx = x + 16 + idx * 124
        b.rect(kx, y + 104, 113, 68, bg, 22)
        b.text(kx + 56.5, y + 139, val, 23, col, 900, anchor="middle", latin_display=True)
        b.text(kx + 56.5, y + 160, lbl, 10.8, p.ink, 700, anchor="middle")

    p.card(x + 16, y + 184, 361, 174, 24, specular=True)
    b.text(x + 34, y + 210, "ระดับความจำคำศัพท์ทั้งหมด (48 คำ)", 12.4, p.ink, 800)
    bx = x + 36
    for l1, l2, cnt, bh, fill in [("ขั้น 1", "ใหม่", "10", 36, "#CBD5E1"), ("ขั้น 2", "เริ่ม", "6", 26, p.rose),
                                  ("ขั้น 3", "คุ้น", "10", 48, p.amber), ("ขั้น 4", "ดี", "12", 68, "url(#v5_indigo)"), ("ขั้น 5", "แม่น", "10", 56, "url(#v5_emerald)")]:
        b.text(bx + 24, y + 310 - bh - 5, cnt, 10.8, p.ink, 800, anchor="middle", latin_display=True)
        b.rect(bx, y + 310 - bh, 48, bh, fill, 12)
        b.text(bx + 24, y + 328, l1, 10.5, p.ink, 800, anchor="middle")
        b.text(bx + 24, y + 344, l2, 10.5, p.muted, 500, anchor="middle")
        bx += 66

    p.card(x + 16, y + 370, 361, 162, 24)
    b.text(x + 34, y + 396, "จำนวนคำที่ฝึกใน 7 วันล่าสุด", 12.4, p.ink, 800)
    b.rect(x + 286, y + 380, 74, 24, p.amber_tint, 12)
    b.text(x + 323, y + 396, "เป้า 10/วัน", 10.6, p.amber_dark, 800, anchor="middle")
    b.path(f"M{x+34} {y+468} L{x+358} {y+468}", stroke=p.amber, stroke_w=1.4, stroke_dash="4,4")
    dx = x + 42
    for dl, dh, met in [("จ", 34, True), ("อ", 52, True), ("พ", 22, False), ("พฤ", 62, True), ("ศ", 42, True), ("ส", 70, True), ("อา", 46, True)]:
        b.rect(dx, y + 502 - dh, 28, dh, "url(#v5_indigo)" if met else "#DCE1EE", 14)
        b.text(dx + 14, y + 520, dl, 10.8, p.ink if met else p.muted, 700, anchor="middle")
        dx += 46

    p.card(x + 16, y + 544, 361, 174, 24)
    b.text(x + 34, y + 570, "ปฏิทินความสม่ำเสมอ · 25 / 28 วัน", 12.4, p.ink, 800)
    heat = [[0, 1, 2, 3, 2, 1, 3], [2, 3, 3, 0, 2, 3, 4], [1, 2, 4, 3, 2, 1, 3], [3, 4, 2, 4, 4, 3, 2]]
    hcols = ["#EEF1F8", "#C7D2FE", "#818CF8", "#4F46E5", "#10B981"]
    for rr, row_vals in enumerate(heat):
        for cc, lv in enumerate(row_vals):
            b.circle(x + 54 + cc * 47.5, y + 600 + rr * 28, 10.5, hcols[lv])
    b.text(x + 34, y + 706, "น้อย ●  ปานกลาง ●  เข้มข้น ●  ครบเป้า ●", 10.5, p.muted, 600)

    # V5.5 NEW: Actionable Smart Coaching Tip Banner!
    p.card(x + 16, y + 730, 361, 66, 20, fill=p.brand_tint, stroke="#D4DAFC")
    draw_icon(b, "bulb", x + 42, y + 763, 18, p.brand, "#818CF8")
    b.text(x + 64, y + 757, "คำแนะนำวันนี้: ทวนหมวดการท่องเที่ยวอีก 3 คำ", 11.8, "#1E1B4B", 900)
    b.text(x + 64, y + 777, "จะดันอัตราคำที่จำแม่นของคุณทะลุ 75% ทันที!", 10.8, "#4338CA", 600)


# ==============================================================================
# ROW 5: QUESTS (17), WARDROBE + 4-TIER SHOP (18), 3-THEME LIVE SWITCHER (19) & PROFILE (20)
# ==============================================================================

def draw_17_quests_badges(p: PhoneV55) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("ภารกิจและเหรียญรางวัล", "Lv.4", p.brand_tint, p.brand)

    b.rect(x + 16, y + 106, 361, 108, "url(#v5_indigo_deep)", 26, filter_id="v55_hero_glow")
    draw_lexi_v5(b, x + 68, y + 160, scale=0.84, mood="proud", accessory="glasses")
    b.text(x + 114, y + 138, "Lv.4 · นักสำรวจคำศัพท์", 15.5, "#FFFFFF", 900)
    b.text(x + 114, y + 159, "420 / 500 XP  ·  อีก 80 XP ขึ้น Lv.5", 11.2, "#C7D2FE", 600)
    b.rect(x + 114, y + 170, 244, 10, "rgba(255,255,255,0.18)", 5)
    b.rect(x + 114, y + 170, 202, 10, "url(#v5_amber)", 5)
    b.text(x + 114, y + 199, "ปลดล็อกแล้ว 2/4 เหรียญ  ·  ภารกิจวันนี้ 2/3", 10.8, "#A7F3D0", 700)

    b.text(x + 20, y + 240, "ภารกิจประจำวัน (สะสมแต้มแลกรางวัล)", 13.2, p.ink, 900)
    qy = y + 254
    for ico, ttl, prg, pct, btn_l, btn_bg, btn_fg in [
        ("clock", "ทบทวนช่วงเวลาทอง 5 คำ", "5 / 5 สำเร็จแล้ว!", 1.0, "รับ +15", "url(#v5_amber)", "#FFFFFF"),
        ("swap", "เล่นโหมดจับคู่ 1 รอบ", "0 / 1 รอบ", 0.12, "ไปเล่น", p.brand_tint, p.brand),
        ("target", "ทำคะแนนความแม่นยำ ≥ 80%", "1 / 1 รับรางวัลแล้ว ✓", 1.0, "รับแล้ว", p.emerald_tint, p.emerald_dark),
    ]:
        p.card(x + 16, qy, 361, 78, 20, specular=True)
        b.circle(x + 48, qy + 39, 18, p.container)
        draw_icon(b, ico, x + 48, qy + 39, 17, p.brand, "#818CF8")
        b.text(x + 76, qy + 30, ttl, 12.6, p.ink, 800)
        b.text(x + 76, qy + 49, prg, 10.8, p.emerald_dark if pct == 1.0 else p.muted, 600)
        b.rect(x + 76, qy + 58, 166, 6, p.container, 3)
        b.rect(x + 76, qy + 58, 166 * pct, 6, p.emerald if pct == 1.0 else p.brand, 3)
        b.rect(x + 266, qy + 18, 96, 42, btn_bg, 21)
        b.text(x + 314, qy + 44, btn_l, 11.4, btn_fg, 800, anchor="middle")
        qy += 86

    b.text(x + 20, y + 536, "เหรียญเกียรติยศ (ปลดล็อกด้วยความแม่นยำ)", 13.2, p.ink, 900)
    badges = [
        ("แม่นยำ 10/10", "ปลดล็อกแล้ว ✓", "star", "url(#v5_amber)", "#FDE68A", False),
        ("นักทวนตรงเวลา", "ปลดล็อกแล้ว ✓", "clock", "url(#v5_emerald)", "#A7F3D0", False),
        ("ไฟแรง 7 วันติด", "5 / 7 วัน", "flame", "#E2E7F2", "#CBD5E1", True),
        ("จำแม่น 50 คำ", "22 / 50 คำ", "trophy", "#E2E7F2", "#CBD5E1", True),
    ]
    for idx, (bt, bs, ico, fill, ring, locked) in enumerate(badges):
        br, bc = divmod(idx, 2)
        bx_b = x + 16 + bc * 187
        by_b = y + 550 + br * 102
        p.card(bx_b, by_b, 174, 90, 22, fill=p.surface if not locked else p.container)
        draw_medal_badge(b, bx_b + 38, by_b + 45, 22, fill, ring, ico, locked=locked)
        b.text(bx_b + 70, by_b + 42, bt, 12.2, p.muted if locked else p.ink, 800)
        b.text(bx_b + 70, by_b + 62, bs, 10.6, p.emerald_dark if not locked else p.muted, 700)


def draw_18_reward_shop(p: PhoneV55) -> None:
    """V5.5 Upgrade: Dual Lexi Wardrobe Collection Cards (Equipped Glasses + Locked Scholar Cap) + 4 ARCS×SDT Tiers!"""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    b.text(x + 20, y + 74, "ร้านค้ารางวัลและแรงจูงใจ", 21, p.ink, 900)

    b.rect(x + 16, y + 96, 361, 78, "url(#v5_indigo_deep)", 24, filter_id="v55_hero_glow")
    b.text(x + 34, y + 123, "แต้มใช้แลก: 53 แต้ม", 15, "#FFFFFF", 900)
    b.text(x + 34, y + 145, "คะแนนสะสม 128 (ไม่ลดเมื่อแลกรางวัล)", 10.8, "#C7D2FE", 600)
    b.rect(x + 244, y + 112, 58, 44, "rgba(251,191,36,0.22)", 16)
    draw_icon(b, "star", x + 263, y + 134, 15, "#FDE68A", "#F59E0B")
    b.text(x + 284, y + 139, "3", 14, "#FDE68A", 900, anchor="middle", latin_display=True)
    b.rect(x + 308, y + 112, 54, 44, "rgba(52,211,153,0.22)", 16)
    draw_icon(b, "shield", x + 326, y + 134, 15, "#A7F3D0", "#10B981")
    b.text(x + 346, y + 139, "1", 14, "#A7F3D0", 900, anchor="middle", latin_display=True)

    cx = x + 16
    for lbl, sel in [("ทั้งหมด", True), ("ธีมทั้งแอป", False), ("ชุด Lexi", False), ("ตัวช่วย", False)]:
        cw = len(lbl) * 7.6 + 24
        b.rect(cx, y + 186, cw, 34, p.brand if sel else p.surface, 17, stroke="none" if sel else p.border)
        b.text(cx + cw / 2, y + 207.5, lbl, 11, "#FFFFFF" if sel else p.ink, 700, anchor="middle")
        cx += cw + 7

    # Tier 3: Functional Boosters
    b.text(x + 20, y + 245, "ตัวช่วยการฝึก (ใช้งานได้จริงทันที)", 12.6, p.ink, 900)
    p.card(x + 16, y + 255, 174, 86, 20)
    b.circle(x + 42, y + 283, 15, p.brand_tint)
    draw_icon(b, "shield", x + 42, y + 283, 15, p.brand, "#818CF8")
    b.text(x + 64, y + 281, "โล่รักษาสตรีค", 12, p.ink, 800)
    b.text(x + 64, y + 298, "กันสตรีคหลุด 1 วัน", 10.6, p.muted, 500)
    b.rect(x + 28, y + 309, 150, 26, p.brand_tint, 13)
    b.text(x + 103, y + 326.5, "แลก 25 แต้ม", 10.8, p.brand, 800, anchor="middle")

    p.card(x + 203, y + 255, 174, 86, 20)
    b.circle(x + 229, y + 283, 15, p.amber_tint)
    draw_icon(b, "sparkle", x + 229, y + 283, 15, p.amber_dark, "#FCD34D")
    b.text(x + 251, y + 281, "แต้มคูณ 2 (15 น.)", 12, p.ink, 800)
    b.text(x + 251, y + 298, "เร่งแต้มช่วงฝึกเข้ม", 10.6, p.muted, 500)
    b.rect(x + 215, y + 309, 150, 26, p.amber_tint, 13)
    b.text(x + 290, y + 326.5, "แลก 20 แต้ม", 10.8, p.amber_dark, 800, anchor="middle")

    # V5.5 NEW: Dual Lexi Wardrobe Cards (Equipped vs Mastery-Gated!)
    b.text(x + 20, y + 366, "ตู้เสื้อผ้าน้อง Lexi (ลองสวมใส่ได้ทันที)", 12.6, p.ink, 900)
    p.card(x + 16, y + 376, 174, 96, 20, fill=p.emerald_tint, stroke=p.emerald, stroke_w=1.4)
    draw_lexi_v5(b, x + 46, y + 420, scale=0.56, mood="happy", accessory="glasses")
    b.text(x + 78, y + 406, "แว่นอัจฉริยะ", 11.8, p.emerald_dark, 900)
    b.text(x + 78, y + 424, "สวมใส่หน้าหลัก", 10.4, "#065F46", 600)
    b.rect(x + 78, y + 436, 98, 26, p.emerald, 13)
    b.text(x + 127, y + 453.5, "ใส่อยู่ ✓", 10.6, "#FFFFFF", 800, anchor="middle")

    p.card(x + 203, y + 376, 174, 96, 20, fill=p.amber_tint, stroke="#FDE68A")
    draw_lexi_v5(b, x + 233, y + 420, scale=0.56, mood="proud", accessory="scholar_cap")
    b.text(x + 265, y + 406, "หมวกบัณฑิต", 11.8, "#78350F", 900)
    b.text(x + 265, y + 424, "เกียรติยศ 10/10", 10.4, "#92400E", 600)
    b.rect(x + 265, y + 436, 98, 26, "url(#v5_amber)", 13)
    draw_icon(b, "star", x + 285, y + 449, 12, "#FFFFFF", "#FEF3C7")
    b.text(x + 322, y + 453.5, "2 ดาว", 10.6, "#FFFFFF", 900, anchor="middle")

    # Tier 1: Full-System Theme Packs
    b.text(x + 20, y + 498, "ธีมทั้งแอป (เปลี่ยนสี + เอฟเฟกต์ + กรอบแชร์)", 12.6, p.ink, 900)
    for idx, (ttl, sub, grad, cta, cbg, cfg, sx) in enumerate([
        ("Midnight Aurora", "สีเข้ม + ดาวตก + กรอบแชร์", "url(#v5_theme_midnight)", "ทดลอง · 40 แต้ม", "url(#v55_indigo_bevel)", "#FFFFFF", x + 16),
        ("Sakura Study", "โทนอุ่น + กลีบดอก + เสียงนุ่ม", "url(#v5_theme_sakura)", "ทดลอง · 35 แต้ม", p.brand_tint, p.brand, x + 203),
    ]):
        p.card(sx, y + 510, 174, 240, 22, specular=True)
        b.rect(sx + 10, y + 520, 154, 112, grad, 16)
        b.rect(sx + 24, y + 544, 126, 62, "rgba(255,255,255,0.90)" if idx == 1 else "rgba(255,255,255,0.14)", 12)
        b.text(sx + 87, y + 572, "Aurora" if idx == 0 else "Sakura", 14, "#FFFFFF" if idx == 0 else p.ink, 900, anchor="middle", latin_display=True)
        b.text(sx + 87, y + 592, "เปลี่ยนทั้งแอป", 10.6, "#A7F3D0" if idx == 0 else p.brand, 700, anchor="middle")
        b.text(sx + 14, y + 654, ttl, 13.2, p.ink, 900, latin_display=True)
        b.text(sx + 14, y + 674, sub, 10.6, p.muted, 500)
        b.rect(sx + 12, y + 694, 150, 44, cbg, 18)
        b.text(sx + 87, y + 721, cta, 11.4, cfg, 800, anchor="middle")

    p.draw_bottom_nav(active_tab=2)


def draw_19_theme_preview(p: PhoneV55) -> None:
    """V5.5 Upgrade: Interactive 3-Theme Quick Swatch Switcher inside Explicit Live Theme Preview!"""
    b, x, y = p.b, p.x, p.y
    b.clip_open("v55_s19", x + 1, y + 1, p.w - 2, p.h - 2, 39)
    b.rect(x, y, p.w, p.h, "url(#v5_theme_midnight)")
    b.circle(x + 332, y + 168, 128, "#34D399", opacity=0.16)
    b.circle(x + 62, y + 610, 152, "#6366F1", opacity=0.20)
    for sx_p, sy_p, sr in [(x+54, y+138, 2.5), (x+340, y+126, 3), (x+92, y+286, 2), (x+322, y+310, 2.5), (x+62, y+490, 2.5)]:
        b.circle(sx_p, sy_p, sr, "#FDE68A", opacity=0.75)
    b.clip_close()
    p.draw_status_bar(dark_text=False)
    p.sub_header("ตัวอย่างธีมจากร้านค้า", "40 แต้ม", "rgba(255,255,255,0.16)", "#FFFFFF", dark=True)

    # V5.5 NEW: 3-Theme Quick Swatch Switcher Bar!
    b.rect(x + 20, y + 102, 353, 40, "rgba(15,23,42,0.52)", 20, stroke="rgba(255,255,255,0.16)")
    b.rect(x + 24, y + 106, 122, 32, "rgba(52,211,153,0.28)", 16, stroke="#34D399", stroke_w=1.2)
    b.circle(x + 38, y + 122, 5.5, "#34D399")
    b.text(x + 92, y + 126.5, "Aurora", 11, "#FFFFFF", 800, anchor="middle", latin_display=True)
    b.circle(x + 168, y + 122, 5.5, "#F9A8D4")
    b.text(x + 204, y + 126.5, "Sakura", 11, "#CBD5E1", 600, anchor="middle", latin_display=True)
    b.circle(x + 266, y + 122, 5.5, "#6EE7B7")
    b.text(x + 312, y + 126.5, "Matcha", 11, "#CBD5E1", 600, anchor="middle", latin_display=True)

    b.rect(x + 20, y + 154, 353, 148, "rgba(255,255,255,0.96)", 24, filter_id="v5_card")
    b.rect(x + 162, y + 170, 69, 24, p.brand_tint, 12)
    b.text(x + 196.5, y + 186, "คำนาม", 10.8, p.brand, 800, anchor="middle")
    b.text(x + 196.5, y + 234, "Aurora", 36, p.ink, 900, anchor="middle", latin_display=True)
    b.text(x + 196.5, y + 260, "/ɔːˈrɔː.rə/  ·  แสงเหนือ", 13, p.muted, 600, anchor="middle")
    b.rect(x + 126, y + 270, 141, 24, p.emerald_tint, 12)
    b.text(x + 196.5, y + 286, "✓ อ่านชัดสบายตา", 10.6, p.emerald_dark, 800, anchor="middle")

    b.rect(x + 20, y + 316, 353, 52, "#ECFDF5", 18, stroke="#10B981", stroke_w=2.0)
    b.text(x + 40, y + 347, "1.  แสงเหนือ", 13.6, p.emerald_dark, 800)
    b.rect(x + 286, y + 328, 74, 28, p.emerald, 14)
    b.text(x + 323, y + 346.5, "✓ ถูกต้อง", 10.8, "#FFFFFF", 800, anchor="middle")

    b.rect(x + 20, y + 380, 353, 48, "rgba(255,255,255,0.92)", 18)
    b.text(x + 40, y + 409, "2.  รุ้งกินน้ำ", 13.4, p.ink, 600)

    b.rect(x + 20, y + 446, 353, 184, "rgba(15,23,42,0.72)", 24, stroke="rgba(255,255,255,0.18)")
    draw_lexi_v5(b, x + 64, y + 498, scale=0.68, mood="proud", accessory="scholar_cap")
    b.text(x + 102, y + 486, "สิ่งที่ปลดล็อกเมื่อซื้อธีมนี้", 14, "#FFFFFF", 900)
    b.text(x + 102, y + 507, "ไม่ใช่แค่วอลเปเปอร์ แต่เปลี่ยนบรรยากาศทั้งแอป", 10.8, "#A7F3D0", 600)
    for idx, benefit in enumerate([
        "✓ เปลี่ยนโทนสีพื้นหลังและปุ่มทั่วทั้ง 20 หน้าจอ",
        "✓ ปลดล็อกเอฟเฟกต์ดาวตกตอนพลิกการ์ดและคอมโบ",
        "✓ รับกรอบการ์ดแชร์ผลสอบลาย Aurora พิเศษ",
    ]):
        b.text(x + 38, y + 544 + idx * 28, benefit, 11.4, "#E2E8F0", 600)

    p.tactile_cta(x + 20, y + 652, 353, 50, "แลกและใช้งานธีมทั้งแอป (40 แต้ม)", "url(#v55_emerald_bevel)", "#047857", r=22)
    b.rect(x + 20, y + 720, 353, 48, "rgba(255,255,255,0.14)", 22)
    b.text(x + 196.5, y + 749, "กลับไปใช้ธีมมาตรฐาน (Lumina Daylight)", 12.4, "#FFFFFF", 700, anchor="middle")


def draw_20_profile_settings(p: PhoneV55) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()

    p.card(x + 16, y + 48, 361, 174, 26, specular=True)
    b.circle(x + 196.5, y + 98, 36, p.brand_tint, stroke="#D4DAFC", stroke_w=1.2)
    draw_lexi_v5(b, x + 196.5, y + 98, scale=0.78, mood="happy", accessory="glasses")
    b.text(x + 196.5, y + 152, "ณฐพงษ์ มณีรัตน์  (อายุ 21 ปี)", 15.2, p.ink, 900, anchor="middle")
    b.text(x + 196.5, y + 174, "natapong@kmutnb.ac.th · ยืนยันแล้ว", 11.2, p.emerald_dark, 700, anchor="middle", latin_display=True)
    b.rect(x + 42, y + 188, 309, 24, p.container, 12)
    b.text(x + 196.5, y + 204, "Lv.4 นักสำรวจคำ · สตรีค 5 วัน · โล่ 1 ชิ้น", 10.8, p.ink, 700, anchor="middle")

    for val, lbl, col, bg, sx, sy in [
        ("53 แต้ม", "แต้มใช้แลกรางวัล", p.brand, p.brand_tint, x + 16, y + 236),
        ("3 ดาว", "ดาวความแม่นยำ 10/10", p.amber_dark, p.amber_tint, x + 203, y + 236),
        ("128", "คะแนนสะสมทั้งหมด", p.emerald_dark, p.emerald_tint, x + 16, y + 318),
        ("68%", "อัตราคำที่จำแม่น", p.rose_dark, p.rose_tint, x + 203, y + 318),
    ]:
        b.rect(sx, sy, 174, 70, bg, 22)
        b.text(sx + 16, sy + 32, val, 19, col, 900)
        b.text(sx + 16, sy + 54, lbl, 10.8, p.ink, 600)

    b.text(x + 20, y + 414, "การตั้งค่าและบรรยากาศการเรียน", 12.6, p.ink, 800)
    ry = y + 428
    for idx, (ico, ic, rt, rs, is_toggle) in enumerate([
        ("edit", p.brand, "แก้ไขข้อมูลส่วนตัว", "ปรับชื่อเล่น อายุ และเป้าหมายรายวัน", False),
        ("trophy", p.amber_dark, "ภารกิจและเหรียญเกียรติยศ", "ภารกิจวันนี้ 2/3 · เหรียญ 2/4", False),
        ("chart", p.emerald_dark, "สถิติการเรียนรู้และปฏิทิน", "ดูกราฟความจำและปฏิทิน 28 วัน", False),
        ("eye", "#57534E", "โหมดอ่านสบายตา & โหมดโฟกัส", "โทนกระดาษอุ่น · ซ่อนแถบคะแนนขณะฝึก", True),
    ]):
        p.card(x + 16, ry, 361, 56, 18, fill="#FAF6EE" if is_toggle else p.surface)
        b.rect(x + 28, ry + 11, 34, 34, "#EFE7D6" if is_toggle else p.container, 11)
        draw_icon(b, ico, x + 45, ry + 28, 16, ic, "#CBD5E1")
        b.text(x + 72, ry + 24, rt, 12.2, "#292524" if is_toggle else p.ink, 800)
        b.text(x + 72, ry + 43, rs, 10.6, "#78716C" if is_toggle else p.muted, 500)
        if is_toggle:
            b.rect(x + 318, ry + 16, 44, 24, p.emerald, 12)
            b.circle(x + 350, ry + 28, 9.5, "#FFFFFF")
        else:
            b.text(x + 354, ry + 34, "›", 19, p.muted, 700, anchor="middle")
        ry += 62

    b.rect(x + 16, y + 690, 361, 48, p.rose_tint, 22)
    b.text(x + 196.5, y + 719, "ออกจากระบบ", 13.2, p.rose_dark, 800, anchor="middle")

    p.draw_bottom_nav(active_tab=3)


def slice_frames_and_boards(master_png: Path, out_dir: Path, names: list[str]) -> None:
    frames_dir = out_dir / "frames_20_v5_5"
    if frames_dir.exists():
        shutil.rmtree(frames_dir)
    frames_dir.mkdir(parents=True)
    board_groups = [
        ("board20_v5_5_1_auth_otp_home.png", 0),
        ("board20_v5_5_2_vocab_rings_import.png", 1),
        ("board20_v5_5_3_exam_lexiquiz_keycaps.png", 2),
        ("board20_v5_5_4_matching_pb_coaching.png", 3),
        ("board20_v5_5_5_wardrobe_3theme_profile.png", 4),
    ]
    with Image.open(master_png) as board:
        for idx, name in enumerate(names):
            r, c = divmod(idx, 4)
            board.crop((XS[c], YS_V5[r], XS[c] + 393, YS_V5[r] + 852)).save(frames_dir / f"{name}.png", optimize=True)
        for bname, r in board_groups:
            board.crop((24, YS_V5[r] - 78, 1916, YS_V5[r] + 894)).save(out_dir / bname, optimize=True)


def build_interactive_html(out_dir: Path, screens_meta: list[tuple[str, str, str]]) -> Path:
    fw, fh = 393, 852
    nav_tabs = [
        ("หน้าหลัก", "04_unified_home", 20, 772, 88, 60),
        ("คลังคำ", "05_categories", 108, 772, 88, 60),
        ("ร้านค้า", "18_reward_shop", 196, 772, 88, 60),
        ("โปรไฟล์", "20_profile_settings", 284, 772, 89, 60),
    ]
    hotspots: dict[str, list[tuple[str, str, int, int, int, int]]] = {
        "01_login": [
            ("ลืมรหัสผ่าน?", "03_auth_recovery", 240, 522, 120, 28),
            ("เข้าสู่ระบบ", "04_unified_home", 38, 558, 317, 50),
            ("สร้างบัญชีใหม่", "02_register", 20, 680, 353, 50),
            ("ตรวจสอบยืนยันอีเมล", "03_auth_recovery", 50, 756, 293, 28),
        ],
        "02_register": [
            ("ย้อนกลับ", "@back", 16, 46, 48, 46),
            ("สมัครและรับรหัส", "03_auth_recovery", 20, 590, 353, 52),
            ("กลับเข้าสู่ระบบ", "01_login", 20, 662, 353, 48),
        ],
        "03_auth_recovery": [
            ("ย้อนกลับ", "@back", 16, 46, 48, 46),
            ("ยืนยันและเข้าหน้าหลัก", "04_unified_home", 20, 558, 353, 52),
            ("กลับเข้าสู่ระบบ", "01_login", 80, 688, 233, 30),
        ],
        "04_unified_home": [
            ("สถิติการเรียนรู้", "16_analytics", 16, 384, 174, 158),
            ("คลังแบบฝึกหัด", "09_exam_hub", 203, 384, 174, 158),
            ("ภารกิจ", "17_quests_badges", 16, 554, 174, 58),
            ("เพิ่มคำ 4 วิธี", "08_4way_import", 203, 554, 174, 58),
            ("เริ่มทบทวน 5 นาที", "10_flashcard", 16, 624, 361, 50),
            ("ช่วงเวลาทอง", "09_exam_hub", 16, 688, 361, 66),
            *nav_tabs,
        ],
        "05_categories": [
            ("ทวนด่วน Travel", "10_flashcard", 90, 215, 86, 28),
            ("ฟัง-สะกด Travel", "12_audio_dictation", 182, 215, 84, 28),
            ("เปิดหมวด Travel", "06_vocab_list", 272, 215, 92, 82),
            ("เปิดหมวด Food", "06_vocab_list", 274, 370, 90, 44),
            *nav_tabs,
        ],
        "06_vocab_list": [
            ("ย้อนกลับ", "05_categories", 16, 46, 48, 46),
            ("เพิ่มคำ 4 วิธี", "08_4way_import", 16, 104, 361, 44),
            ("รายละเอียด airport", "07_word_detail", 16, 202, 250, 102),
        ],
        "07_word_detail": [
            ("ย้อนกลับ", "06_vocab_list", 16, 46, 48, 46),
            ("ฝึกคำนี้ทันที", "09_exam_hub", 16, 730, 361, 52),
        ],
        "08_4way_import": [
            ("ย้อนกลับ", "06_vocab_list", 16, 46, 48, 46),
            ("บันทึก 3 คำ", "06_vocab_list", 16, 560, 361, 50),
        ],
        "09_exam_hub": [
            ("ย้อนกลับ", "04_unified_home", 16, 46, 48, 46),
            ("สอบจับเวลา", "15_celebration_score", 203, 108, 174, 138),
            ("แฟลชการ์ด", "10_flashcard", 16, 292, 174, 120),
            ("ควิซ 4 ตัวเลือก", "11_meaning_quiz", 203, 292, 174, 120),
            ("จับคู่ 3 หัวใจ", "13_matching_pairs", 16, 426, 174, 120),
            ("ฟังและสะกด", "12_audio_dictation", 203, 426, 174, 120),
            ("เรียงประโยค", "14_sentence_builder", 203, 560, 174, 120),
            ("สุ่มแบบฝึกผสม", "10_flashcard", 16, 714, 361, 52),
        ],
        "10_flashcard": [("ย้อนกลับ", "09_exam_hub", 16, 46, 48, 46), ("ไปควิซ", "11_meaning_quiz", 16, 714, 361, 52)],
        "11_meaning_quiz": [("ย้อนกลับ", "09_exam_hub", 16, 46, 48, 46), ("ไปฟัง-สะกด", "12_audio_dictation", 34, 720, 325, 50)],
        "12_audio_dictation": [("ย้อนกลับ", "09_exam_hub", 16, 46, 48, 46), ("ไปจับคู่", "13_matching_pairs", 16, 608, 361, 52)],
        "13_matching_pairs": [("ย้อนกลับ", "09_exam_hub", 16, 46, 48, 46), ("ไปเรียงประโยค", "14_sentence_builder", 16, 704, 361, 52)],
        "14_sentence_builder": [("ย้อนกลับ", "13_matching_pairs", 16, 46, 48, 46), ("ดูสรุปผล", "15_celebration_score", 16, 606, 361, 52)],
        "15_celebration_score": [("ย้อนกลับ", "04_unified_home", 16, 46, 48, 46), ("ดูสถิติ", "16_analytics", 20, 712, 353, 48)],
        "16_analytics": [("ย้อนกลับ", "04_unified_home", 16, 46, 48, 46)],
        "17_quests_badges": [("ย้อนกลับ", "04_unified_home", 16, 46, 48, 46), ("ไปจับคู่", "13_matching_pairs", 266, 358, 96, 42)],
        "18_reward_shop": [("ทดลองธีม Midnight Aurora", "19_theme_preview", 16, 510, 174, 240), *nav_tabs],
        "19_theme_preview": [
            ("ย้อนกลับ", "18_reward_shop", 16, 46, 48, 46),
            ("ใช้งานธีมนี้", "18_reward_shop", 20, 652, 353, 52),
            ("กลับธีมมาตรฐาน", "18_reward_shop", 20, 720, 353, 48),
        ],
        "20_profile_settings": [
            ("ภารกิจ", "17_quests_badges", 16, 490, 361, 56),
            ("สถิติ", "16_analytics", 16, 552, 361, 56),
            ("ออกจากระบบ", "01_login", 16, 690, 361, 48),
            *nav_tabs,
        ],
    }

    frames_dir = out_dir / "frames_20_v5_5"
    sections = []
    for key, label, motion_note in screens_meta:
        img_b64 = base64.b64encode((frames_dir / f"{key}.png").read_bytes()).decode("ascii")
        esc_title = html.escape(label, quote=True)
        esc_motion = html.escape(motion_note, quote=True)
        sections.append(f'<section id="{key}" data-title="{esc_title}" data-motion="{esc_motion}" hidden>')
        sections.append(f'<img alt="{esc_title}" src="data:image/png;base64,{img_b64}">')
        for h_label, target, hx, hy, hw, hh in hotspots.get(key, []):
            t_esc = html.escape(f"{h_label} → {target}", quote=True)
            sections.append(f'<a href="#{target}" title="{t_esc}" aria-label="{t_esc}" style="left:{hx/fw*100:.3f}%;top:{hy/fh*100:.3f}%;width:{hw/fw*100:.3f}%;height:{hh/fh*100:.3f}%"></a>')
        sections.append("</section>")

    pills = "".join(f'<button onclick="go(\'{k}\')">{html.escape(k[:2] + " " + lbl)}</button>' for k, lbl, _ in screens_meta)
    proto_html = out_dir / "LexiQuest-Thesis-20-v5-5-Prototype.html"
    proto_html.write_text(
        f"""<!doctype html>
<html lang="th"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>LexiQuest-Thesis V5.5 · Craft & Delight Prototype</title>
<style>
*{{box-sizing:border-box;font-family:'Noto Sans Thai',system-ui,sans-serif}}
body{{margin:0;background:linear-gradient(160deg,#ECEFFA 0%,#F6F7FB 55%,#EEF1F8 100%);color:#111827;min-height:100vh;display:flex;flex-direction:column;align-items:center;padding:18px;gap:14px}}
header{{max-width:1040px;width:100%;background:#fff;border-radius:22px;padding:12px 16px;display:flex;flex-wrap:wrap;gap:6px;align-items:center;box-shadow:0 8px 24px rgba(17,24,39,0.07);border:1px solid #E2E7F2}}
header strong{{margin-right:8px;color:#4F46E5}}
header button{{border:none;background:#EEF1F8;color:#111827;border-radius:12px;padding:5px 10px;font-size:11.5px;cursor:pointer;font-weight:700}}
header button:hover{{background:#4F46E5;color:#fff}}
#motion-bar{{max-width:720px;width:100%;background:#FFFFFF;border:1px solid #D4DAFC;border-radius:16px;padding:10px 16px;font-size:12.5px;color:#312E81;text-align:center;font-weight:700;box-shadow:0 4px 12px rgba(79,70,229,0.08)}}
main{{width:393px;max-width:100%;background:#F6F7FB;border-radius:40px;overflow:hidden;box-shadow:0 24px 60px rgba(17,24,39,0.18);border:6px solid #B8C1D6;position:relative}}
section{{position:relative;aspect-ratio:393/852;animation:v55fade .26s cubic-bezier(0.05,0.7,0.1,1)}}
@keyframes v55fade{{from{{opacity:.4;transform:translateY(8px)}}to{{opacity:1;transform:none}}}}
img{{width:100%;height:100%;display:block}}
a{{position:absolute;border-radius:14px;transition:background .15s}}
a:hover{{background:rgba(79,70,229,0.12);outline:1.5px dashed rgba(79,70,229,0.55)}}
</style></head>
<body>
<header><strong>LexiQuest V5.5 · Craft & Delight (20 Screens):</strong>{pills}</header>
<div id="motion-bar">✦ Motion Choreography</div>
<main>{''.join(sections)}</main>
<script>
const stack = ['01_login'];
function render(id) {{
  const el = document.getElementById(id) || document.getElementById('01_login');
  document.querySelectorAll('section').forEach(s => s.hidden = true);
  el.hidden = false;
  document.title = el.dataset.title + ' · LexiQuest V5.5';
  document.getElementById('motion-bar').textContent = '✦ ' + el.dataset.title + ' — ' + el.dataset.motion;
}}
function go(t) {{
  if (t === '@back') {{ if (stack.length > 1) stack.pop(); render(stack[stack.length - 1]); return; }}
  if (stack[stack.length - 1] !== t) stack.push(t);
  render(t);
}}
document.addEventListener('click', e => {{ const a = e.target.closest('a'); if (!a) return; e.preventDefault(); go(a.getAttribute('href').slice(1)); }});
const init = location.hash.slice(1) || '01_login';
stack[0] = init; render(init);
</script></body></html>""",
        encoding="utf-8",
    )
    return proto_html


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    board = EditorialBoard(width=BOARD_W, height=BOARD_H_V5)
    init_v5_5_defs(board)

    board.text(73, 56, "LEXIQUEST THESIS 2569 · VERSION 5.5 — LUMINA UNIFIED SIGNATURE (CRAFT & DELIGHT EDITION)", 22.5, "#111827", 900, latin_display=True)
    board.text(
        73, 84,
        "เวอร์ชัน 5.5 (ต่อยอดจาก V5 ไม่ทับ V1–V5): แถบสตรีค 5 วัน + กองการ์ด 3 มิติ · กล่อง OTP 6 หลัก · วงแหวนความจำ + ฟิลเตอร์คำ · ปุ่ม 3D Keycap + น้อง Lexi เชียร์ตอนเฉลย · โค้ชชิ่งสถิติ · ตู้ชุด Lexi + สวิตช์พรีวิว 3 ธีม",
        12.0, "#475569", 500,
    )

    for ry, rlabel in [
        (106, "ROW 1: STUDIO AUTH (01–02), 6-DIGIT OTP RECOVERY (03) & 5-DAY STREAK + 3D DECK DAILY HOME (04)"),
        (1066, "ROW 2: MASTERY-RING CATEGORIES (05), 1-TAP FILTER VOCAB LIST (06), PIN/0.8x DETAIL (07) & 4-WAY IMPORT (08)"),
        (2026, "ROW 3: TIME+REWARD EXAM HUB (09), 3-LAYER KINETIC FLASHCARD (10), LEXI-REACTION QUIZ (11) & KEYCAP DICTATION (12)"),
        (2986, "ROW 4: MATCHING PAIRS (13), TACTILE SENTENCE BUILDER (14), BEFORE→AFTER PB CELEBRATION (15) & COACHING ANALYTICS (16)"),
        (3946, "ROW 5: QUESTS & BADGES (17), DUAL LEXI WARDROBE SHOP (18), 3-THEME SWATCH PREVIEW (19) & COMFORT SETTINGS (20)"),
    ]:
        board.text(73, ry, rlabel, 12.2, "#3E36C9", 800)

    screens = [
        ("01_login", "เข้าสู่ระบบ", "SCREEN 01", "เข้าสู่ระบบ", "Lexi Float", "Entry: SlideUp 280ms · Idle: Studio Ring + Lexi Float · Tap: Tactile 3D Press", draw_01_login, False),
        ("02_register", "สร้างบัญชีใหม่", "SCREEN 02", "สมัครสมาชิก", "SharedAxis X", "Entry: SharedAxis(X) · Tap: Focus Ring Glow · Submit: Tactile Check Pop", draw_02_register, False),
        ("03_auth_recovery", "OTP & กู้รหัส", "SCREEN 03", "กู้รหัส OTP", "OTP Bounce", "Entry: ScaleIn · Type: 6-Digit Box Bounce + Cursor · Idle: 00:45 Pulse", draw_03_auth_recovery, False),
        ("04_unified_home", "หน้าหลักวันนี้", "SCREEN 04", "หน้าหลักวันนี้", "3D Deck+Streak", "Entry: Streak Pop + Ring Sweep · Tap: 3D Deck Flip · Swipe: Memory Stack", draw_04_unified_home, False),
        ("05_categories", "คลังหมวดหมู่", "SCREEN 05", "คลังหมวดหมู่", "Ring+Morph", "Entry: FadeThrough · Idle: Mini Ring Sweep · Tap: Direct Pill + OpenContainer", draw_05_categories, False),
        ("06_vocab_list", "รายการคำศัพท์", "SCREEN 06", "รายการคำศัพท์", "Filter+Ripple", "Entry: OpenContainer · Filter: Chip Morph · Tap: TTS Audio Ripple", draw_06_vocab_list, False),
        ("07_word_detail", "รายละเอียดคำ", "SCREEN 07", "รายละเอียดคำ", "Star+Speed", "Entry: Hero Expand · Tap: Pin Star Pop + 0.8x/1.0x Speed + 20-Bar Sweep", draw_07_word_detail, False),
        ("08_4way_import", "เพิ่มคำ 4 วิธี", "SCREEN 08", "นำเข้า 4 วิธี", "Tab Cascade", "Entry: SlideUp Spring · Tap: Tab Morph · Preview Rows Cascade In", draw_08_4way_import, False),
        ("09_exam_hub", "คลังแบบฝึก", "SCREEN 09", "คลังแบบฝึก", "Bento Tilt", "Entry: SharedAxis(Z) · Idle: Flame Flicker · Tap: Card Spring Tilt", draw_09_exam_hub, False),
        ("10_flashcard", "แฟลชการ์ด", "SCREEN 10", "แฟลชการ์ด", "Kinetic Swipe", "Entry: 3-Card Deal · Drag: Tilt + Sparkle Trail · Tap: 3D Flip + Tactile Pill", draw_10_flashcard, False),
        ("11_meaning_quiz", "แบบทดสอบ", "SCREEN 11", "ควิซ + Lexi", "Lexi Peek", "Entry: FadeScale · Tap: Choice Lock · Sheet: Spring Up + Lexi Cheer Peek", draw_11_meaning_quiz, False),
        ("12_audio_dictation", "ฟังและสะกดคำ", "SCREEN 12", "ฟัง-สะกดคำ", "Wave+Keycap", "Entry: FadeIn · Idle: Sine Wave · Tap: 3D Keycap Snap-In + 0.8x Toggle", draw_12_audio_dictation, False),
        ("13_matching_pairs", "จับคู่คำศัพท์", "SCREEN 13", "จับคู่ 3 หัวใจ", "Pair Lock", "Entry: L/R SlideIn · Idle: Heartbeat · Match: 3D Bounce / Miss: Shake", draw_13_matching_pairs, False),
        ("14_sentence_builder", "เรียงประโยค", "SCREEN 14", "เรียงประโยค", "Chip Arc", "Entry: SharedAxis(X) · Tap: Tactile Keycap Arcs Bank → Slot Spring", draw_14_sentence_builder, False),
        ("15_celebration_score", "สรุปผลสอบ", "SCREEN 15", "สถิติใหม่ PB", "PB Confetti", "Entry: Card Flip + Before→After Pill · Idle: Confetti + CountUp Odometer", draw_15_celebration_score, False),
        ("16_analytics", "สถิติการเรียน", "SCREEN 16", "สถิติ + โค้ช", "Matrix+Tip", "Entry: KPI CountUp + Bar Rise · Idle: 28-Day Ripple · Coaching Banner Pop", draw_16_analytics, False),
        ("17_quests_badges", "ภารกิจ/เหรียญ", "SCREEN 17", "ภารกิจ/เหรียญ", "Coin+Sheen", "Entry: XP Fill · Idle: Medal Sheen · Claim: Morph + Coin Float", draw_17_quests_badges, False),
        ("18_reward_shop", "ร้านค้ารางวัล", "SCREEN 18", "ร้านค้า + ชุด", "Wardrobe+Hero", "Entry: FadeThrough · Tap: Lexi Try-On Spin + Theme Hero Expand", draw_18_reward_shop, False),
        ("19_theme_preview", "พรีวิว 3 ธีม", "SCREEN 19", "ตัวอย่าง 3 ธีม", "Live Swatch", "Entry: Hero Expand · Swatch Tap: Crossfade Aurora/Sakura/Matcha Live", draw_19_theme_preview, True),
        ("20_profile_settings", "โปรไฟล์/ตั้งค่า", "SCREEN 20", "โปรไฟล์/ตั้งค่า", "Theme Shift", "Entry: FadeThrough · Idle: Lexi Breathe · Toggle: 350ms Warm/Focus", draw_20_profile_settings, False),
    ]

    for idx, (sid, _, code, ttag, mtag, mfoot, fn, is_prev) in enumerate(screens):
        r, c = divmod(idx, 4)
        phone = PhoneV55(board, XS[c], YS_V5[r], sid, code, ttag, mtag, mfoot, is_theme_preview=is_prev)
        fn(phone)

    svg_path = OUT / "definitive-thesis-20-v5-5.svg"
    png_path = OUT / "definitive-thesis-20-v5-5.png"
    fc_path = OUT / "LexiQuest-Thesis-20-v5-5.figcraft"

    svg_text = board.to_svg()
    svg_path.write_text(svg_text, encoding="utf-8")

    res = subprocess.run([CLI, "convert", str(svg_path), str(fc_path)], capture_output=True, encoding="utf-8")
    if res.returncode != 0:
        with tempfile.TemporaryDirectory(prefix="lqv55-svg-fc-") as td:
            clean_svg = Path(td) / "clean.svg"
            clean_svg.write_text(normalize_svg_for_figcraft(svg_text), encoding="utf-8")
            res2 = subprocess.run([CLI, "convert", str(clean_svg), str(fc_path)], capture_output=True, encoding="utf-8")
            if res2.returncode != 0:
                raise RuntimeError(f"figcraft-cli convert failed:\n1) {res.stderr}\n2) {res2.stderr}")
    info = subprocess.run([CLI, "info", str(fc_path)], capture_output=True, encoding="utf-8").stdout

    render_svg_to_png_playwright(svg_path, png_path, board.width, board.height)
    slice_frames_and_boards(png_path, OUT, [s[0] for s in screens])
    proto_html = build_interactive_html(OUT, [(s[0], s[1], s[5]) for s in screens])

    print("=== V5.5 LUMINA CRAFT & DELIGHT EDITION SUCCESS ===")
    print(info.strip()[:1200])
    print(f"Master PNG: {png_path} ({png_path.stat().st_size:,} bytes)")
    print(f"Native FigCraft: {fc_path} ({fc_path.stat().st_size:,} bytes)")
    print(f"Interactive Prototype: {proto_html} ({proto_html.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
