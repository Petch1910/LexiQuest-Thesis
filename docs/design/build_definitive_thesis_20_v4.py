#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LexiQuest-Thesis 2569 · VERSION 4 ("Flagship Android 2026 · M3E × One UI 8 × OriginOS 5 × Nothing OS 3")
Strictly non-destructive: outputs only *_v4 / *-v4 artifacts alongside V1, V2, and V3.

Natively crafted for the thesis Android target platform (docs/thesis_2567.md §1.3.1.3.1):
  - Android Center Punch-Hole Camera + Thin Gesture Pill (zero iPhone Dynamic Island clone)
  - Google Pixel Material 3 Expressive (Android 16): Tonal surface stepping (#F7F5F2 -> #FFFFFF -> #ECE9E4),
    Organic Scallop/Clover/Cookie shapes, Floating Pill Toolbar, Connected SplitButton & ButtonGroup, Wavy Progress
  - Samsung One UI 7/8: Viewing Top (35%) / Interaction Bottom (65%), Bottom Now Bar Live Capsule,
    Segmented Grouped Cards (24dp outer / 6dp inner seam, zero hairline dividers), Swipeable Widget Stack
  - Vivo OriginOS 5: Interactive "Atomic Vocabulary Card" directly on Home (inline Audio, Flip, Quick Grade)
  - Nothing OS 3.0: 24-Segment Radial Tick Ring, Tabular Geometric Numerals, Dot-Matrix 28-Day Heatmap
  - Integrates Main Repo Exam Suite (Matching Pairs 3♥, Audio Dictation, Weakness Clinic, Speed Exam)
    + 4-Way Word Import (Manual · CSV/JSON Paste · Datamuse API · A1 Pack)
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
    BOARD_H,
    BOARD_W,
    CLI,
    XS,
    YS,
    EditorialBoard,
    draw_icon,
    draw_lexi_mascot,
    normalize_svg_for_figcraft,
    render_svg_to_png_playwright,
)


def init_v4_defs(b: EditorialBoard) -> None:
    b.defs.append("""
    <linearGradient id="m3e_indigo" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#4B59E8"/>
        <stop offset="100%" stop-color="#2B35A8"/>
    </linearGradient>
    <linearGradient id="vermilion_pop" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#FF6B4A"/>
        <stop offset="100%" stop-color="#E6392E"/>
    </linearGradient>
    <linearGradient id="nothing_oled" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#14151A"/>
        <stop offset="60%" stop-color="#1C1E26"/>
        <stop offset="100%" stop-color="#101116"/>
    </linearGradient>
    <linearGradient id="warm_tonal_top" x1="0%" y1="0%" x2="0%" y2="100%">
        <stop offset="0%" stop-color="#EFECE6"/>
        <stop offset="55%" stop-color="#F4F2ED"/>
        <stop offset="100%" stop-color="#F7F5F2"/>
    </linearGradient>
    <linearGradient id="bar_vermilion" x1="0%" y1="0%" x2="0%" y2="100%">
        <stop offset="0%" stop-color="#FF785A"/>
        <stop offset="100%" stop-color="#E6392E"/>
    </linearGradient>
    <filter id="m3e_soft" x="-10%" y="-10%" width="120%" height="124%">
        <feDropShadow dx="0" dy="4" stdDeviation="8" flood-color="#181A20" flood-opacity="0.05"/>
    </filter>
    <filter id="nowbar_elev" x="-10%" y="-25%" width="120%" height="160%">
        <feDropShadow dx="0" dy="8" stdDeviation="14" flood-color="#181A20" flood-opacity="0.16"/>
    </filter>
    """)


# ==============================================================================
# FLAGSHIP ANDROID 2026 VECTOR PRIMITIVES (M3E Shapes, Nothing Ring, Wavy Bar)
# ==============================================================================

def draw_m3e_scallop(b: EditorialBoard, cx: float, cy: float, r: float, lobes: int,
                     fill: str, stroke: str = "none", stroke_w: float = 1.4) -> None:
    """Material 3 Expressive organic Cookie/Scallop polygon (8/9/12 lobes)."""
    pts: list[tuple[float, float]] = []
    steps = lobes * 8
    amp = r * 0.11
    for i in range(steps):
        ang = 2 * math.pi * i / steps - math.pi / 2
        rad = r - amp * 0.5 + amp * math.cos(lobes * ang)
        pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f} " + " ".join(f"L{px:.1f} {py:.1f}" for px, py in pts[1:]) + " Z"
    b.path(d, fill=fill, stroke=stroke, stroke_w=stroke_w)


def draw_m3e_clover(b: EditorialBoard, cx: float, cy: float, r: float, fill: str) -> None:
    """Material 3 Expressive 4-leaf Clover organic shape."""
    off = r * 0.42
    lr = r * 0.62
    for dx, dy in [(-off, -off), (off, -off), (-off, off), (off, off)]:
        b.circle(cx + dx, cy + dy, lr, fill)
    b.circle(cx, cy, r * 0.52, fill)


def draw_nothing_tick_ring(b: EditorialBoard, cx: float, cy: float, r: float,
                           total: int, active: int, active_col: str, bg_col: str = "#DDD9D2",
                           tick_len: float = 7.0, stroke_w: float = 3.0) -> None:
    """Nothing OS 3.0 crisp radial 24-segment tick telemetry ring."""
    for i in range(total):
        ang = 2 * math.pi * i / total - math.pi / 2
        r1 = r - tick_len / 2
        r2 = r + tick_len / 2
        x1, y1 = cx + r1 * math.cos(ang), cy + r1 * math.sin(ang)
        x2, y2 = cx + r2 * math.cos(ang), cy + r2 * math.sin(ang)
        b.path(f"M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f}",
               stroke=active_col if i < active else bg_col, stroke_w=stroke_w)


def draw_wavy_progress(b: EditorialBoard, x: float, y: float, total_w: float, active_w: float,
                       col: str = "#FF6B4A", track_col: str = "rgba(255,255,255,0.22)") -> None:
    """Material 3 Expressive sinusoidal Wavy Progress Indicator for Audio Drills."""
    b.path(f"M{x + active_w + 6:.1f} {y} L{x + total_w:.1f} {y}", stroke=track_col, stroke_w=4.0)
    pts = []
    steps = max(12, int(active_w / 4))
    for i in range(steps + 1):
        px = x + active_w * i / steps
        py = y + 3.8 * math.sin(i * 0.85)
        pts.append((px, py))
    d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f} " + " ".join(f"L{px:.1f} {py:.1f}" for px, py in pts[1:])
    b.path(d, stroke=col, stroke_w=4.2)


def draw_heart(b: EditorialBoard, cx: float, cy: float, size: float, fill: str) -> None:
    s = size / 24.0
    b.group_open(transform=f"translate({cx} {cy}) scale({s})")
    b.path("M0 8.5 C-10 1 -11 -6 -5.5 -8.5 C-2 -10 0 -6.5 0 -5 C0 -6.5 2 -10 5.5 -8.5 C11 -6 10 1 0 8.5 Z", fill=fill)
    b.group_close()


def draw_asym_rect(b: EditorialBoard, x: float, y: float, w: float, h: float,
                   rl: float, rr: float, fill: str) -> None:
    """Single-path rounded rect with distinct left (rl) and right (rr) corner radii (zero gradient seam)."""
    d = (
        f"M{x + rl:.1f} {y:.1f} "
        f"L{x + w - rr:.1f} {y:.1f} Q{x + w:.1f} {y:.1f} {x + w:.1f} {y + rr:.1f} "
        f"L{x + w:.1f} {y + h - rr:.1f} Q{x + w:.1f} {y + h:.1f} {x + w - rr:.1f} {y + h:.1f} "
        f"L{x + rl:.1f} {y + h:.1f} Q{x:.1f} {y + h:.1f} {x:.1f} {y + h - rl:.1f} "
        f"L{x:.1f} {y + rl:.1f} Q{x:.1f} {y:.1f} {x + rl:.1f} {y:.1f} Z"
    )
    b.path(d, fill=fill)


class PhoneAndroidV4:
    def __init__(self, board: EditorialBoard, x: float, y: float, sid: str, code: str, badge: str,
                 pillar: str, tonal_wash: bool = True) -> None:
        self.b = board
        self.x = x
        self.y = y
        self.w = 393
        self.h = 852
        self.sid = sid
        self.bg = "#F7F5F2"
        self.surface = "#FFFFFF"
        self.container = "#ECE9E4"
        self.container_low = "#F1EFEA"
        self.ink = "#181A20"
        self.muted = "#5E626E"
        self.indigo = "#3B49DF"
        self.vermilion = "#F04A32"
        self.teal = "#0D9488"
        self.amber = "#D97706"
        self.violet = "#6D28D9"
        self._draw_shell(code, badge, pillar, tonal_wash)

    def _draw_shell(self, code: str, badge: str, pillar: str, tonal_wash: bool) -> None:
        self.b.rect(self.x, self.y - 34, 96, 22, "#181A20", 11)
        self.b.text(self.x + 48, self.y - 19, code, 9.8, "#FFFFFF", 800, anchor="middle", latin_display=True)
        self.b.rect(self.x + 102, self.y - 34, 140, 22, "#FFE8E3", 11)
        self.b.text(self.x + 172, self.y - 19, badge, 9.6, "#C7321D", 800, anchor="middle")
        self.b.rect(self.x + 248, self.y - 34, 145, 22, "#E4E6FB", 11)
        self.b.text(self.x + 320.5, self.y - 19, pillar, 9.4, "#2B35A8", 700, anchor="middle")

        # Sleek Android Titanium Bezel (Radius 40px)
        self.b.rect(self.x - 4, self.y - 4, self.w + 8, self.h + 8, "#C9C6C0", 44, filter_id="phone_elev")
        self.b.rect(self.x, self.y, self.w, self.h, self.bg, 40, stroke="#BDB9B2", stroke_w=1.8)
        if tonal_wash:
            self.b.clip_open(f"v4w_{self.sid}", self.x + 1, self.y + 1, self.w - 2, self.h - 2, 39)
            self.b.rect(self.x, self.y, self.w, 220, "url(#warm_tonal_top)")
            self.b.clip_close()

    def draw_android_status(self, dark_text: bool = True) -> None:
        """Authentic Flagship Android 16 Status Bar (Center Punch-Hole Camera + 5G + Gesture Pill)."""
        fg = self.ink if dark_text else "#FFFFFF"
        self.b.text(self.x + 36, self.y + 24, "10:08", 12.6, fg, 700, anchor="middle", latin_display=True)
        # Center Punch-Hole Camera (Android Flagship)
        self.b.circle(self.x + 196.5, self.y + 21, 7.2, "#0B0C10")
        self.b.circle(self.x + 198.2, self.y + 19.6, 2.0, "#1E293B")
        # 5G + Signal + Battery
        self.b.text(self.x + 306, self.y + 24, "5G", 9.6, fg, 800, anchor="middle", latin_display=True)
        for i in range(4):
            bh = 4 + i * 2.4
            self.b.rect(self.x + 322 + i * 3.8, self.y + 25 - bh, 2.4, bh, fg, 1)
        self.b.rect(self.x + 344, self.y + 15, 22, 11, "none", 3, stroke=fg, stroke_w=1.4)
        self.b.rect(self.x + 346, self.y + 17, 16, 7, fg, 1.4)
        self.b.rect(self.x + 366, self.y + 18.5, 2, 4, fg, 1)
        # Thin Android gesture pill
        self.b.rect(self.x + 148, self.y + 840, 97, 3.8, "#9498A3" if dark_text else "rgba(255,255,255,0.5)", 2)

    def draw_m3e_floating_toolbar(self, active_tab: int = 1) -> None:
        """Material 3 Expressive Floating Pill Navigation Toolbar (Tonal Surface, 4 Tabs)."""
        ny = self.y + self.h - 76
        self.b.rect(self.x + 20, ny, self.w - 40, 58, "#181A20", 29, filter_id="nowbar_elev")
        tabs = ["หมวดหมู่", "เรียนรู้", "ร้านค้า", "ตั้งค่า"]
        dw = self.w - 40
        tw = dw / len(tabs)
        for idx, lbl in enumerate(tabs):
            tx = self.x + 20 + idx * tw + tw / 2
            is_act = idx == active_tab
            col = "#FFFFFF" if is_act else "#9CA3AF"
            if is_act:
                self.b.rect(tx - 34, ny + 6, 68, 46, self.vermilion, 23)
            if idx == 0:
                self.b.rect(tx - 8, ny + 14, 7, 11.5, "none", 2, stroke=col, stroke_w=1.8)
                self.b.rect(tx + 1, ny + 14, 7, 11.5, "none", 2, stroke=col, stroke_w=1.8)
            elif idx == 1:
                self.b.path(f"M{tx-9} {ny+20} L{tx} {ny+14} L{tx+9} {ny+20} L{tx} {ny+26} Z",
                            fill=col if is_act else "none", stroke=col, stroke_w=1.8)
            elif idx == 2:
                self.b.rect(tx - 7.5, ny + 17, 15, 10, "none", 3, stroke=col, stroke_w=1.8)
                self.b.path(f"M{tx-3.8} {ny+17} A3.8 3.8 0 0 1 {tx+3.8} {ny+17}", stroke=col, stroke_w=1.8)
            else:
                self.b.circle(tx, ny + 17, 3.6, "none", stroke=col, stroke_w=1.8)
                self.b.path(f"M{tx-7} {ny+27} A7 6 0 0 1 {tx+7} {ny+27}", stroke=col, stroke_w=1.8)
            self.b.text(tx, ny + 44, lbl, 9.6, col, 800 if is_act else 500, anchor="middle")

    def sub_header(self, title: str, right_pill: str | None = None,
                   right_bg: str = "#ECE9E4", right_fg: str = "#181A20", dark: bool = False) -> None:
        bg = "rgba(255,255,255,0.10)" if dark else "#FFFFFF"
        fg = "#FFFFFF" if dark else self.ink
        self.b.rect(self.x + 16, self.y + 46, 361, 46, bg, 23, filter_id="none" if dark else "m3e_soft")
        self.b.circle(self.x + 39, self.y + 69, 14, "rgba(255,255,255,0.14)" if dark else self.container)
        self.b.path(f"M{self.x+42} {self.y+64} L{self.x+36} {self.y+69} L{self.x+42} {self.y+74}", stroke=fg, stroke_w=2)
        self.b.text(self.x + 196.5, self.y + 74, title, 13.6, fg, 800, anchor="middle")
        if right_pill:
            pw = max(66, len(right_pill) * 6.8 + 20)
            self.b.rect(self.x + 367 - pw, self.y + 56, pw, 26, right_bg, 13)
            self.b.text(self.x + 367 - pw / 2, self.y + 73, right_pill, 9.6, right_fg, 800, anchor="middle")

    def pill_btn(self, bx: float, by: float, bw: float, bh: float, label: str,
                 fill: str, fg: str = "#FFFFFF", size: float = 13.5) -> None:
        self.b.rect(bx, by, bw, bh, fill, bh / 2)
        self.b.text(bx + bw / 2, by + bh / 2 + 4.6, label, size, fg, 800, anchor="middle")


# ==============================================================================
# ROW 1: AUTH & FLAGSHIP ANDROID ATOMIC HOME (One UI + OriginOS + Nothing + Now Bar)
# ==============================================================================

def draw_01_login(p: PhoneAndroidV4) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_android_status()
    b.rect(x + 58, y + 48, 277, 26, "#ECE9E4", 13)
    b.text(x + 196.5, y + 65, "Android 16 M3E · FSRS 5-Level", 9.8, p.ink, 800, anchor="middle", latin_display=True)

    draw_m3e_clover(b, x + 196.5, y + 144, 42, "#E4E6FB")
    draw_lexi_mascot(b, x + 196.5, y + 144, scale=1.08, mood="happy")
    b.text(x + 196.5, y + 216, "LexiQuest", 32, p.ink, 900, anchor="middle", letter_spacing=-0.7, latin_display=True)
    b.text(x + 196.5, y + 239, "แอปฝึกศัพท์สไตล์ Android เรือธง 2026", 11.6, p.muted, 500, anchor="middle")

    # One UI Grouped Form Container
    b.rect(x + 20, y + 266, 353, 286, p.surface, 28, filter_id="m3e_soft")
    b.text(x + 196.5, y + 300, "เข้าสู่ระบบบัญชีผู้เรียน", 15.8, p.ink, 900, anchor="middle")
    b.text(x + 196.5, y + 320, "ซิงค์คลังคำศัพท์ 6 โหมดฝึก และสตรีคอัตโนมัติ", 10.6, p.muted, 500, anchor="middle")

    b.text(x + 38, y + 350, "อีเมลผู้ใช้งาน", 10.8, p.muted, 700)
    b.rect(x + 36, y + 358, 321, 44, p.container_low, 16)
    b.text(x + 50, y + 385, "natapong@kmutnb.ac.th", 12.6, p.ink, 600, latin_display=True)

    b.text(x + 38, y + 422, "รหัสผ่าน", 10.8, p.muted, 700)
    b.rect(x + 36, y + 430, 321, 44, p.container_low, 16)
    b.text(x + 50, y + 457, "••••••••••••", 12.6, p.ink, 600)

    p.pill_btn(x + 36, y + 492, 321, 46, "เข้าสู่ระบบ  →", "#181A20", size=14)

    b.rect(x + 24, y + 572, 345, 48, "#ECE9E4", 24)
    b.text(x + 196.5, y + 601, "สมัครสมาชิกใหม่ (2 ขั้นตอน)", 12.8, p.ink, 800, anchor="middle")
    b.text(x + 196.5, y + 648, "ยังไม่ได้ยืนยันอีเมล? ตรวจสอบสถานะที่นี่", 11, p.muted, 600, anchor="middle")

    b.rect(x + 24, y + 678, 345, 118, "url(#nothing_oled)", 26)
    b.rect(x + 40, y + 696, 134, 22, "rgba(255,255,255,0.12)", 11)
    b.text(x + 107, y + 711, "NATIVE ANDROID 2026", 8.8, "#FF785A", 800, anchor="middle", latin_display=True)
    b.text(x + 40, y + 742, "One-Handed Ergonomics + Offline 100%", 11.8, "#FFFFFF", 800, latin_display=True)
    b.text(x + 40, y + 764, "• OriginOS Atomic Card · Samsung Now Bar", 10, "#CBD5E1", 500)
    b.text(x + 40, y + 782, "• 6 โหมดฝึก + นำเข้า CSV/JSON + Nothing Telemetry", 10, "#99F6E4", 600)


def draw_02_register(p: PhoneAndroidV4) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_android_status()
    p.sub_header("สมัครสมาชิกใหม่", "ขั้น 1/2", "#FFE8E3", "#C7321D")
    b.rect(x + 24, y + 106, 168, 6, p.vermilion, 3)
    b.rect(x + 201, y + 106, 168, 6, p.container, 3)

    b.text(x + 24, y + 148, "สร้างบัญชีผู้เรียน", 23, p.ink, 900)
    b.text(x + 24, y + 170, "เริ่มต้นคลังคำศัพท์ A1 และแบบฝึกหัด 6 รูปแบบ", 11.4, p.muted, 500)

    b.rect(x + 20, y + 194, 353, 304, p.surface, 28, filter_id="m3e_soft")
    fy = y + 224
    for lbl, val, is_lat in [("อีเมลผู้ใช้งาน", "natapong@kmutnb.ac.th", True),
                             ("รหัสผ่าน (อย่างน้อย 6 ตัวอักษร)", "••••••••••••", False),
                             ("ยืนยันรหัสผ่านอีกครั้ง", "••••••••••••", False)]:
        b.text(x + 38, fy, lbl, 10.8, p.muted, 700)
        b.rect(x + 36, fy + 8, 321, 44, p.container_low, 15)
        b.text(x + 50, fy + 35, val, 12.6, p.ink, 600, latin_display=True)
        fy += 74
    b.rect(x + 36, y + 440, 321, 42, "#E4F5F2", 14)
    b.text(x + 196.5, y + 465, "ส่งลิงก์ยืนยันอัตโนมัติ ป้องกันบัญชีซ้ำซ้อน", 10.6, "#065F46", 700, anchor="middle")

    p.pill_btn(x + 24, y + 524, 345, 52, "ส่งลิงก์ยืนยันทางอีเมล  →", "url(#vermilion_pop)")
    b.rect(x + 24, y + 592, 345, 46, p.surface, 23, filter_id="m3e_soft")
    b.text(x + 196.5, y + 620, "มีบัญชีอยู่แล้ว? กลับเข้าสู่ระบบ", 12.4, p.muted, 700, anchor="middle")

    b.rect(x + 24, y + 664, 345, 114, "#ECE9E4", 26)
    draw_m3e_scallop(b, x + 78, y + 721, 34, 8, "#FFFFFF")
    draw_lexi_mascot(b, x + 78, y + 721, scale=0.76, mood="happy")
    b.text(x + 126, y + 708, "สวัสดี เราชื่อ Lexi", 13.5, p.ink, 900)
    b.text(x + 126, y + 730, "พร้อมช่วยฝึก Atomic Card", 10.8, p.ink, 600)
    b.text(x + 126, y + 748, "และแจ้งเตือน Golden Time ผ่าน Now Bar!", 10.4, p.muted, 500)


def draw_03_verify_email(p: PhoneAndroidV4) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_android_status()
    p.sub_header("ยืนยันอีเมล", "ขั้น 2/2", "#E4F5F2", p.teal)
    b.rect(x + 24, y + 106, 168, 6, p.teal, 3)
    b.rect(x + 201, y + 106, 168, 6, p.teal, 3)

    b.rect(x + 20, y + 144, 353, 360, p.surface, 28, filter_id="m3e_soft")
    draw_m3e_scallop(b, x + 196.5, y + 224, 46, 9, "#E4F5F2")
    draw_lexi_mascot(b, x + 196.5, y + 224, scale=1.12, mood="cheering")
    b.rect(x + 122, y + 282, 149, 24, "#E4F5F2", 12)
    b.text(x + 196.5, y + 298, "ส่งลิงก์ยืนยันแล้ว ✓", 10.4, "#065F46", 800, anchor="middle")
    b.text(x + 196.5, y + 338, "เช็กกล่องจดหมายของคุณ", 19, p.ink, 900, anchor="middle")
    b.text(x + 196.5, y + 364, "natapong@kmutnb.ac.th", 13.2, p.indigo, 800, anchor="middle", latin_display=True)
    b.text(x + 196.5, y + 390, "กดลิงก์เพื่อเปิดใช้งาน Atomic Widget & Exam Hub", 11, p.muted, 500, anchor="middle")
    b.rect(x + 42, y + 420, 309, 54, "#FEF3C7", 18)
    b.text(x + 196.5, y + 443, "สถานะ: รอการกดลิงก์ยืนยัน", 11.2, "#B45309", 800, anchor="middle")
    b.text(x + 196.5, y + 462, "ส่งลิงก์ใหม่ได้อีกใน 00:45 วินาที", 10, "#92400E", 600, anchor="middle")

    p.pill_btn(x + 24, y + 530, 345, 52, "ฉันยืนยันอีเมลแล้ว — ไปต่อ  →", "url(#teal_accent)")
    b.rect(x + 24, y + 600, 345, 46, p.surface, 23, filter_id="m3e_soft")
    b.text(x + 196.5, y + 628, "ส่งอีเมลยืนยันใหม่อีกครั้ง", 12.4, p.ink, 700, anchor="middle")
    b.text(x + 196.5, y + 678, "กลับสู่หน้าเข้าสู่ระบบ", 11.4, p.muted, 600, anchor="middle")


def draw_04_android_atomic_home(p: PhoneAndroidV4) -> None:
    """SHOWSTOPPER V4: One UI 8 Reachability + Nothing OS 24-Tick Ring + OriginOS Atomic Word Card + Samsung Now Bar."""
    b, x, y = p.b, p.x, p.y
    p.draw_android_status()

    # ONE UI 8 TOP VIEWING ZONE (Expressive Hero Headline + Nothing Telemetry Ring)
    b.text(x + 24, y + 72, "TODAY'S LEXICON", 9.6, p.vermilion, 800, letter_spacing=1.2, latin_display=True)
    b.text(x + 24, y + 104, "สวัสดี, ณฐพงษ์", 25, p.ink, 900)
    b.text(x + 24, y + 126, "Lv.4 Word Explorer  ·  🔥 5 วัน  ·  ⭐ 53", 10.6, p.muted, 600)

    # Nothing OS 3.0 24-Segment Radial Tick Ring (Top-Right Glanceable Goal)
    draw_nothing_tick_ring(b, x + 332, y + 92, 34, 24, 17, p.vermilion, "#DDD9D2", tick_len=7.5, stroke_w=2.8)
    b.text(x + 332, y + 95, "14/20", 12.5, p.ink, 900, anchor="middle", latin_display=True)
    b.text(x + 332, y + 109, "คำวันนี้", 8.2, p.muted, 700, anchor="middle")

    # ORIGINOS 5 "ATOMIC VOCABULARY CARD" (4×2 Interactive Zero-Navigation Widget!)
    b.rect(x + 16, y + 148, 361, 206, p.surface, 28, filter_id="m3e_soft")
    b.rect(x + 30, y + 162, 126, 22, "#FFE8E3", 11)
    b.text(x + 93, y + 176.5, "ATOMIC CARD · 1/7", 8.8, "#C7321D", 800, anchor="middle", latin_display=True)
    b.rect(x + 302, y + 162, 60, 22, "#E4E6FB", 11)
    b.text(x + 332, y + 176.5, "noun", 9.4, "#2B35A8", 800, anchor="middle", latin_display=True)

    b.text(x + 32, y + 226, "airport", 32, p.ink, 900, letter_spacing=-0.6, latin_display=True)
    b.text(x + 32, y + 248, "/ˈeə.pɔːt/  ·  สนามบิน", 12.6, p.muted, 600)

    # Inline Audio Pill inside Atomic Card (no route jump!)
    b.rect(x + 250, y + 198, 112, 42, p.container_low, 21)
    draw_icon(b, "speaker", x + 272, y + 219, 15, p.ink, p.vermilion)
    for bi, bh in enumerate([6, 14, 10, 18, 12, 8]):
        b.rect(x + 292 + bi * 9, y + 219 - bh / 2, 4, bh, p.vermilion if bi < 4 else "#CBD5E1", 2)

    b.text(x + 32, y + 278, "“ We arrive at the airport at 8 AM. ”", 11.4, p.ink, 600, latin_display=True)

    # Inline Zero-Nav Quick Action Pills (concentric radius: 28 - 14 = 14)
    b.rect(x + 30, y + 296, 108, 42, "#FFF1F2", 15)
    b.text(x + 84, y + 321, "↺ ทวนใหม่", 11.4, p.vermilion, 800, anchor="middle")
    b.rect(x + 146, y + 296, 94, 42, p.container_low, 15)
    b.text(x + 193, y + 321, "พลิกคำ", 11.4, p.ink, 800, anchor="middle")
    b.rect(x + 248, y + 296, 114, 42, "#181A20", 15)
    b.text(x + 305, y + 321, "✓ จำได้แล้ว", 11.4, "#FFFFFF", 800, anchor="middle")

    # ONE UI 7 INTERACTION ZONE: 2×2 BENTO (HarmonyOS Volumetric Stacked Widget + Exam Hub Trigger)
    # Left 2×2: Volumetric Stacked Card Edge (HarmonyOS NEXT + One UI Stack)
    b.rect(x + 26, y + 362, 154, 18, "#E4E0D8", 14)
    b.rect(x + 16, y + 368, 174, 178, p.surface, 26, filter_id="m3e_soft")
    b.text(x + 30, y + 394, "ความจำ FSRS", 12, p.ink, 900)
    b.text(x + 30, y + 410, "WMR 68% · ปัดสลับ", 9.2, p.muted, 500)
    bx = x + 31
    for lbl, bh, col in [("L1", 20, "#D6D3CD"), ("L2", 30, "#FF6B4A"), ("L3", 46, "#F59E0B"),
                         ("L4", 66, "url(#m3e_indigo)"), ("L5", 54, "url(#bar_teal)")]:
        b.rect(bx, y + 498 - bh, 22, bh, col, 7)
        b.text(bx + 11, y + 514, lbl, 8.8, p.muted, 700, anchor="middle", latin_display=True)
        bx += 30
    # One UI Stacked Widget Dot Indicator
    b.rect(x + 83, y + 530, 14, 5, p.ink, 2.5)
    b.circle(x + 104, y + 532.5, 2.5, "#CBD5E1")
    b.circle(x + 114, y + 532.5, 2.5, "#CBD5E1")

    # Right 2×2: Exam Arcade & Weakness Clinic Trigger (Organic M3E Card)
    b.rect(x + 203, y + 368, 174, 178, "#E4E6FB", 26)
    draw_m3e_clover(b, x + 239, y + 404, 20, "#3B49DF")
    draw_icon(b, "target", x + 239, y + 404, 17, "#FFFFFF", "#C7D2FE")
    b.text(x + 219, y + 452, "Exam & Arcade", 14, "#1E256E", 900, latin_display=True)
    b.text(x + 219, y + 471, "6 โหมด · จับคู่ · สะกด", 10, "#434DA8", 600)
    b.text(x + 219, y + 488, "คลินิกซ่อม 5 คำผิด", 9.8, p.vermilion, 800)
    b.rect(x + 219, y + 502, 142, 32, "#2B35A8", 16)
    b.text(x + 290, y + 522, "เลือกแบบฝึก →", 10.6, "#FFFFFF", 800, anchor="middle")

    # Quick One UI Action Strip (Quests + 4-Way Import)
    b.rect(x + 16, y + 560, 174, 62, p.container, 20)
    draw_icon(b, "trophy", x + 42, y + 591, 18, "#D97706", "#FDE68A")
    b.text(x + 62, y + 587, "ภารกิจ 2/3", 11.8, p.ink, 800)
    b.text(x + 62, y + 604, "รับอีก +25 ⭐", 9.4, p.muted, 600)

    b.rect(x + 203, y + 560, 174, 62, p.container, 20)
    draw_icon(b, "book", x + 229, y + 591, 17, p.teal, "#99F6E4")
    b.text(x + 249, y + 587, "นำเข้าคำ 4 วิธี", 11.4, p.ink, 800)
    b.text(x + 249, y + 604, "CSV · API · A1", 9.4, p.muted, 600)

    # M3E CONNECTED SPLIT BUTTON (Start 5-Min SRS | ▾ Mode) — seamless single-path asymmetric corners
    draw_asym_rect(b, x + 16, y + 636, 294, 52, 26, 8, "url(#vermilion_pop)")
    b.text(x + 163, y + 667, "เริ่มรอบทวนด่วน 5 นาที (FSRS)", 12.8, "#FFFFFF", 800, anchor="middle")
    draw_asym_rect(b, x + 314, y + 636, 63, 52, 8, 26, "#181A20")
    b.text(x + 345, y + 667, "▾", 16, "#FFFFFF", 900, anchor="middle")

    # SAMSUNG NOW BAR × HONOR MAGIC CAPSULE × COLOROS FLUID CLOUD (Bottom Thumb Capsule!)
    b.rect(x + 30, y + 706, 333, 52, "#FFFFFF", 26, stroke="#E5E2DC", stroke_w=1.2, filter_id="m3e_soft")
    b.circle(x + 56, y + 732, 16, "#FFE8E3")
    draw_icon(b, "clock", x + 56, y + 732, 15, p.vermilion, "#FDBA74")
    b.text(x + 82, y + 728, "LIVE CAPSULE · Golden Time 7 คำ", 11.1, p.ink, 900)
    b.text(x + 82, y + 744, "Now Bar / Magic Capsule · แตะขยาย ~2 น.", 9.1, p.muted, 500)
    b.rect(x + 294, y + 718, 56, 28, p.vermilion, 14)
    b.text(x + 322, y + 736, "ทวน", 10.4, "#FFFFFF", 800, anchor="middle")

    # MATERIAL 3 EXPRESSIVE FLOATING PILL TOOLBAR
    p.draw_m3e_floating_toolbar(active_tab=1)


# ==============================================================================
# ROW 2: ONE UI 7 GROUPED VOCAB CRUD & 4-WAY WORD IMPORT (MAIN REPO!)
# ==============================================================================

def draw_05_categories(p: PhoneAndroidV4) -> None:
    """One UI 7 Segmented Grouped Cards (24dp outer / 6dp inner seam, zero hairline dividers)."""
    b, x, y = p.b, p.x, p.y
    p.draw_android_status()
    b.text(x + 24, y + 74, "คลังหมวดหมู่คำศัพท์", 22, p.ink, 900)
    b.rect(x + 286, y + 52, 91, 36, "#181A20", 18)
    b.text(x + 331.5, y + 74, "+ เพิ่มหมวด", 10.6, "#FFFFFF", 800, anchor="middle")

    cx = x + 16
    for lbl, sel in [("ทั้งหมด (6)", True), ("เรียนแล้ว (3)", False), ("สร้างเอง (1)", False)]:
        cw = len(lbl) * 7.2 + 24
        b.rect(cx, y + 98, cw, 30, p.vermilion if sel else p.container, 15)
        b.text(cx + cw / 2, y + 117, lbl, 10.4, "#FFFFFF" if sel else p.ink, 700, anchor="middle")
        cx += cw + 8

    # One UI 7 Segmented Grouped Stack (3px gap between items, tight 8px inner seam!)
    items = [
        ("การท่องเที่ยว (Travel)", "สนามบิน โรงแรม · A1", "plane", "#E4E6FB", p.indigo, "#818CF8", 9, 12, "clover"),
        ("อาหาร (Food)", "เมนูอาหาร เครื่องดื่ม", "food", "#FEF3C7", "#D97706", "#FBBF24", 6, 10, "scallop"),
        ("สัตว์ (Animals)", "สัตว์เลี้ยงและสัตว์ป่า", "paw", "#E4F5F2", p.teal, "#5EEAD4", 4, 10, "clover"),
        ("ศัพท์ไอทีของฉัน", "หมวดสร้างเอง · CRUD", "code", "#F3E8FF", p.violet, "#C4B5FD", 2, 6, "scallop"),
    ]
    dy = y + 144
    for idx, (title, desc, ico, ibg, ifg, isec, done, total, shp) in enumerate(items):
        rad = 26 if idx in (0, 3) else 10
        b.rect(x + 16, dy, 361, 134, p.surface, rad, filter_id="m3e_soft")
        if shp == "clover":
            draw_m3e_clover(b, x + 54, dy + 44, 22, ibg)
        else:
            draw_m3e_scallop(b, x + 54, dy + 44, 26, 8, ibg)
        draw_icon(b, ico, x + 54, dy + 44, 20, ifg, isec)

        b.text(x + 92, dy + 35, title, 13.8, p.ink, 900)
        b.text(x + 92, dy + 53, desc, 10.1, p.muted, 500)
        # HONOR MagicOS Large Folder Direct-Launch Sub-Pills (1-tap launch without opening deck!)
        if idx == 0:
            b.rect(x + 92, dy + 61, 74, 21, "#FFE8E3", 10.5)
            b.text(x + 129, dy + 74.5, "ทวนด่วน 4", 9.0, "#C7321D", 800, anchor="middle")
            b.rect(x + 172, dy + 61, 68, 21, "#E4E6FB", 10.5)
            b.text(x + 206, dy + 74.5, "ฟัง-สะกด", 9.0, p.indigo, 800, anchor="middle")
            b.rect(x + 246, dy + 61, 72, 21, "#E4F5F2", 10.5)
            b.text(x + 282, dy + 74.5, "↑ ปัดดูคำ", 9.0, p.teal, 800, anchor="middle")

        # Nothing OS 5-tick mastery bar
        tx = x + 32
        for ti in range(5):
            b.rect(tx, dy + 94, 28, 7, ifg if ti < 3 else p.container, 3.5)
            tx += 32
        b.text(x + 32, dy + 118, f"จำแม่น {done}/{total} คำ", 9.8, p.muted, 700)

        b.rect(x + 236, dy + 90, 54, 30, p.container_low, 15)
        b.text(x + 263, dy + 109, "แก้ไข", 10.2, p.muted, 700, anchor="middle")
        b.rect(x + 296, dy + 90, 68, 30, "#181A20", 15)
        b.text(x + 330, dy + 109, "เปิด →", 10.2, "#FFFFFF", 800, anchor="middle")
        dy += 139

    # Bottom-Ergonomic Search Bar (One UI Reachability!)
    b.rect(x + 16, y + 712, 361, 46, p.container, 23)
    draw_icon(b, "search", x + 40, y + 735, 15, p.muted, "#94A3B8")
    b.text(x + 58, y + 740, "ค้นหาหมวดหมู่ (วางด้านล่างกดมือเดียวง่าย)", 11, p.muted, 500)

    p.draw_m3e_floating_toolbar(active_tab=0)


def draw_06_vocab_list(p: PhoneAndroidV4) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_android_status()
    p.sub_header("การท่องเที่ยว (12 คำ)", "เริ่มฝึก →", "#FFE8E3", "#C7321D")

    b.rect(x + 16, y + 106, 174, 40, "#181A20", 20)
    b.text(x + 103, y + 131, "+ เพิ่ม / นำเข้า 4 วิธี", 11.4, "#FFFFFF", 800, anchor="middle")
    b.rect(x + 203, y + 106, 174, 40, "#E4E6FB", 20)
    b.text(x + 290, y + 131, "ชุดคำ A1 สำเร็จรูป", 11.4, p.indigo, 800, anchor="middle")

    # One UI Grouped Word List
    wy = y + 160
    for idx, (en, ipa, th, pos, lv, due) in enumerate([
        ("airport", "/ˈeə.pɔːt/", "สนามบิน", "noun", 4, "อีก 6 วัน"),
        ("platform", "/ˈplæt.fɔːm/", "ชานชาลา", "noun", 3, "อีก 2 วัน"),
        ("ticket", "/ˈtɪk.ɪt/", "ตั๋วโดยสาร", "noun", 5, "จำแม่นถาวร"),
        ("travel", "/ˈtræv.əl/", "เดินทาง", "verb", 2, "Golden Time"),
        ("luggage", "/ˈlʌɡ.ɪdʒ/", "กระเป๋าเดินทาง", "noun", 1, "คำใหม่"),
    ]):
        pfg = p.teal if pos == "verb" else p.indigo
        pbg = "#E4F5F2" if pos == "verb" else "#E4E6FB"
        rad = 24 if idx in (0, 4) else 10
        b.rect(x + 16, wy, 361, 110, p.surface, rad, filter_id="m3e_soft")
        b.text(x + 32, wy + 30, en, 17, p.ink, 900, latin_display=True)
        b.rect(x + 118, wy + 14, 46, 20, pbg, 8)
        b.text(x + 141, wy + 27.5, pos, 9.6, pfg, 800, anchor="middle", latin_display=True)
        # Nothing OS 5-tick FSRS bar
        for di in range(5):
            b.rect(x + 174 + di * 11, wy + 20, 7, 9, pfg if di < lv else p.container, 2)
        b.text(x + 234, wy + 28, f"L{lv}", 9.5, pfg, 800, latin_display=True)

        b.text(x + 32, wy + 55, f"{th}  ·  {ipa}", 11.8, p.ink, 600)
        b.text(x + 32, wy + 80, f"● {due}", 10, p.vermilion if due == "Golden Time" else p.muted, 700)

        b.circle(x + 276, wy + 32, 15, "#E4F5F2")
        draw_icon(b, "speaker", x + 276, wy + 32, 14, p.teal, "#5EEAD4")
        b.rect(x + 298, wy + 19, 64, 26, p.container_low, 13)
        b.text(x + 330, wy + 36, "แก้ไข", 9.8, p.ink, 700, anchor="middle")
        b.rect(x + 298, wy + 57, 64, 26, "#FFE8E3", 13)
        b.text(x + 330, wy + 74, "ลบ", 9.8, p.vermilion, 700, anchor="middle")
        wy += 115

    # Bottom Thumb-Zone Search Bar
    b.rect(x + 16, y + 756, 361, 48, p.container, 24)
    draw_icon(b, "search", x + 40, y + 780, 15, p.muted, "#94A3B8")
    b.text(x + 58, y + 785, "ค้นหาคำศัพท์ EN / TH ในหมวดนี้...", 11.2, p.muted, 500)


def draw_07_word_detail(p: PhoneAndroidV4) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_android_status()
    p.sub_header("รายละเอียดคำศัพท์", "Lv.4 ดี", "#E4E6FB", p.indigo)

    b.rect(x + 16, y + 108, 361, 186, "url(#nothing_oled)", 28)
    b.rect(x + 34, y + 124, 54, 22, "rgba(255,255,255,0.14)", 11)
    b.text(x + 61, y + 139, "noun", 10, "#FFFFFF", 800, anchor="middle", latin_display=True)
    b.rect(x + 286, y + 124, 74, 22, "rgba(255,107,74,0.25)", 11)
    b.text(x + 323, y + 139, "A1 Travel", 9.8, "#FF785A", 800, anchor="middle", latin_display=True)
    b.text(x + 196.5, y + 192, "air · port", 38, "#FFFFFF", 900, anchor="middle", latin_display=True)
    b.text(x + 196.5, y + 218, "/ˈeə.pɔːt/  ·  สนามบิน", 13.6, "#CBD5E1", 700, anchor="middle")
    for bx_s, lbl in [(x + 86, "เสียง US"), (x + 202, "เสียง UK")]:
        b.rect(bx_s, y + 240, 102, 34, "rgba(255,255,255,0.14)", 17)
        draw_icon(b, "speaker", bx_s + 24, y + 257, 13.5, "#FFFFFF", "#FF785A")
        b.text(bx_s + 60, y + 261, lbl, 11, "#FFFFFF", 800, anchor="middle")

    # Nothing OS Segmented Stability Gauge
    b.rect(x + 16, y + 308, 361, 114, p.surface, 26, filter_id="m3e_soft")
    b.text(x + 34, y + 334, "FSRS STABILITY (LV.4 / 5)", 10.6, p.muted, 800, latin_display=True)
    b.rect(x + 266, y + 318, 94, 24, "#E4F5F2", 12)
    b.text(x + 313, y + 334, "อีก 6 วันทวน", 10, p.teal, 800, anchor="middle")
    for i in range(20):
        col = p.teal if i < 16 else p.container
        b.rect(x + 34 + i * 16.4, y + 354, 11, 22, col, 3)
    b.text(x + 34, y + 402, "6.4 วัน  ·  ถูกต่อเนื่อง 4 ครั้ง  ·  Recall 94%", 10.2, p.ink, 700)

    # Lemma Chips
    b.rect(x + 16, y + 436, 361, 90, p.surface, 24, filter_id="m3e_soft")
    b.text(x + 34, y + 462, "ตระกูลคำศัพท์ & รูปผัน (Lemma)", 11.8, p.ink, 800)
    lx = x + 34
    for wlbl, wbg, wfg in [("airport (n)", "#E4E6FB", p.indigo), ("airports (pl)", "#F3E8FF", p.violet), ("airline (n)", "#E4F5F2", p.teal)]:
        b.rect(lx, y + 476, 102, 34, wbg, 14)
        b.text(lx + 51, y + 497, wlbl, 10.6, wfg, 800, anchor="middle", latin_display=True)
        lx += 111

    b.rect(x + 16, y + 540, 361, 106, "#FEF3C7", 24)
    draw_icon(b, "bulb", x + 42, y + 564, 15, "#B45309", "#FDE68A")
    b.text(x + 58, y + 568, "ประโยคตัวอย่างระดับ A1 (Context)", 11.6, "#B45309", 800)
    b.text(x + 34, y + 599, "We arrive at the airport at 8 AM.", 14.2, p.ink, 800, latin_display=True)
    b.text(x + 34, y + 623, "พวกเราถึงสนามบินเวลา 8 โมงเช้า", 11.6, p.muted, 500)

    b.rect(x + 16, y + 660, 361, 52, p.container, 20)
    draw_icon(b, "book", x + 42, y + 686, 16, p.indigo, "#818CF8")
    b.text(x + 60, y + 690, "เปิดดูคำแปลเพิ่มเติมใน Longdo Dict", 11.8, p.ink, 800)
    b.text(x + 354, y + 691, "↗", 16, p.indigo, 800, anchor="middle")

    p.pill_btn(x + 16, y + 732, 361, 52, "ฝึกคำนี้ทันที (Atomic / Exam)  →", "url(#vermilion_pop)")


def draw_08_4way_word_import(p: PhoneAndroidV4) -> None:
    """MAIN REPO EXTRACTION: 4-Way Word Import (Manual · CSV/JSON Paste · Datamuse API · A1 Pack)."""
    b, x, y = p.b, p.x, p.y
    p.draw_android_status()
    p.sub_header("เพิ่มคำเข้าหมวด (4 วิธี)", "Travel", "#E4E6FB", p.indigo)

    # M3E Connected 4-Way Import Mode Group
    tabs = [("พิมพ์เอง", False, 82), ("CSV/JSON", True, 96), ("API 1-50", False, 86), ("ชุด A1", False, 82)]
    tx = x + 16
    for idx, (lbl, act, tw) in enumerate(tabs):
        rad = 18 if act else 9
        b.rect(tx, y + 106, tw, 38, "#181A20" if act else p.container, rad)
        b.text(tx + tw / 2, y + 129, lbl, 10.6, "#FFFFFF" if act else p.ink, 800, anchor="middle")
        tx += tw + 5

    # CSV/JSON Bulk Paste Editor (CustomWordbookImporter from Main Repo!)
    b.rect(x + 16, y + 158, 361, 166, p.surface, 26, filter_id="m3e_soft")
    b.text(x + 32, y + 184, "วางลิสต์คำศัพท์ (CSV หรือ JSON จากชีทเรียน)", 12, p.ink, 900)
    b.rect(x + 30, y + 196, 333, 84, "#181A20", 16)
    b.text(x + 44, y + 219, "airport, สนามบิน, We arrive at the airport.", 10.2, "#99F6E4", 600, latin_display=True)
    b.text(x + 44, y + 240, "passport, หนังสือเดินทาง, Show your passport.", 10.2, "#99F6E4", 600, latin_display=True)
    b.text(x + 44, y + 261, "luggage, กระเป๋าเดินทาง, Heavy luggage.", 10.2, "#99F6E4", 600, latin_display=True)
    b.text(x + 32, y + 306, "ตรวจพบ 3 คำที่ถูกต้อง · 0 คำซ้ำ · รองรับไฟล์ .csv / .json", 10, p.teal, 800)

    # Live Parsed Preview Checklist
    b.text(x + 20, y + 350, "ตัวอย่างผล Parse (แตะเลือกก่อนบันทึกลงหมวด)", 11.8, p.ink, 800)
    b.rect(x + 16, y + 362, 361, 182, p.surface, 24, filter_id="m3e_soft")
    for idx, (en, th, ex) in enumerate([
        ("airport", "สนามบิน", "We arrive at the airport."),
        ("passport", "หนังสือเดินทาง", "Show your passport."),
        ("luggage", "กระเป๋าเดินทาง", "Heavy luggage."),
    ]):
        iy = y + 374 + idx * 54
        b.rect(x + 28, iy, 337, 46, p.container_low, 14)
        b.rect(x + 40, iy + 13, 20, 20, p.teal, 6)
        draw_icon(b, "check", x + 50, iy + 23, 12, "#FFFFFF", "#FFFFFF")
        b.text(x + 72, iy + 22, f"{en}  —  {th}", 12, p.ink, 800)
        b.text(x + 72, iy + 38, ex, 9.6, p.muted, 500, latin_display=True)

    p.pill_btn(x + 16, y + 558, 361, 50, "บันทึก 3 คำลงหมวด Travel  ✓", "url(#vermilion_pop)")

    # 1-Tap A1 Preset Pack Banner (LearningPackCatalog from Main Repo!)
    b.rect(x + 16, y + 628, 361, 142, "#E4E6FB", 26)
    draw_m3e_clover(b, x + 54, y + 670, 20, p.indigo)
    draw_icon(b, "book", x + 54, y + 670, 16, "#FFFFFF", "#C7D2FE")
    b.text(x + 88, y + 662, "หรือโหลดชุดคำ A1 สำเร็จรูปใน 1 แตะ", 12.6, "#1E256E", 900)
    b.text(x + 88, y + 681, "มีคำอ่าน /IPA/ และประโยคตัวอย่างครบทุกคำ", 10, "#434DA8", 600)
    px = x + 30
    for plbl in ["+ Travel (30)", "+ Food (25)", "+ Daily (40)"]:
        b.rect(px, y + 706, 104, 38, "#FFFFFF", 19)
        b.text(px + 52, y + 729, plbl, 10.6, p.indigo, 800, anchor="middle", latin_display=True)
        px += 114


# ==============================================================================
# ROW 3: MAIN REPO EXAM ARCADE HUB, M3E BUTTON GROUP & AUDIO DICTATION
# ==============================================================================

def draw_09_exam_arcade_hub(p: PhoneAndroidV4) -> None:
    """MAIN REPO EXTRACTION: Complete 6-Mode Practice + Weakness Clinic + Speed Exam Hub."""
    b, x, y = p.b, p.x, p.y
    p.draw_android_status()
    p.sub_header("Exam & Practice Arcade", "6 โหมด", "#FFE8E3", "#C7321D")

    # Top Featured 2 Cards: Weakness Clinic + Speed Exam (Pre/Post!)
    b.rect(x + 16, y + 108, 174, 134, "#FFE8E3", 26)
    draw_m3e_scallop(b, x + 50, y + 142, 20, 8, p.vermilion)
    draw_icon(b, "flame", x + 50, y + 142, 16, "#FFFFFF", "#FEF08A")
    b.text(x + 30, y + 186, "Weakness Clinic", 13.4, "#991B1B", 900, latin_display=True)
    b.text(x + 30, y + 205, "ซ่อม 5 คำที่ผิดซ้ำ", 10.4, "#B91C1C", 700)
    b.text(x + 30, y + 225, "เปิดคลินิก →", 10, p.vermilion, 800)

    b.rect(x + 203, y + 108, 174, 134, "url(#nothing_oled)", 26)
    draw_m3e_clover(b, x + 237, y + 142, 18, "#3B49DF")
    draw_icon(b, "clock", x + 237, y + 142, 15, "#FFFFFF", "#93C5FD")
    b.text(x + 217, y + 186, "Speed Exam", 13.4, "#FFFFFF", 900, latin_display=True)
    b.text(x + 217, y + 205, "จับเวลาแข่งสถิติเดิม", 10.2, "#CBD5E1", 600)
    b.text(x + 217, y + 225, "Pre/Post Test →", 10, "#99F6E4", 800, latin_display=True)

    b.text(x + 20, y + 270, "เลือกโหมดแบบฝึกหัดทั้งหมด (สลับเล่นไม่จำเจ)", 12.2, p.ink, 900)

    # 2×3 Mode Bento Grid (6 Core Practice Modes!)
    modes = [
        ("Flashcard ปัด", "Quizlet · ~1 นาที", "cards", "#E4E6FB", p.indigo, "#818CF8"),
        ("Meaning Quiz", "4 ตัวเลือก + ธีม", "target", "#E4F5F2", p.teal, "#5EEAD4"),
        ("Matching Pairs", "จับคู่ 3 หัวใจ ♥♥♥", "swap", "#FFE8E3", p.vermilion, "#FDBA74"),
        ("Audio Dictation", "ฟังเสียงแล้วสะกด", "speaker", "#F3E8FF", p.violet, "#C4B5FD"),
        ("Speak STT", "ฝึกออกเสียง ELSA", "mic", "#FEF3C7", "#D97706", "#FDE68A"),
        ("Sentence & Diff", "เรียงคำ + ประโยค A1", "book", "#ECE9E4", p.ink, "#94A3B8"),
    ]
    for idx, (ttl, sub, ico, ibg, ifg, isec) in enumerate(modes):
        mr, mc = divmod(idx, 2)
        mx = x + 16 + mc * 187
        my = y + 284 + mr * 134
        b.rect(mx, my, 174, 120, p.surface, 24, filter_id="m3e_soft")
        b.rect(mx + 14, my + 14, 42, 42, ibg, 14)
        draw_icon(b, ico, mx + 35, my + 35, 19, ifg, isec)
        b.text(mx + 14, my + 82, ttl, 12.8, p.ink, 900)
        b.text(mx + 14, my + 101, sub, 9.8, p.muted, 600)

    # M3E SplitButton at Bottom Thumb Zone — seamless single-path asymmetric corners
    draw_asym_rect(b, x + 16, y + 710, 294, 52, 26, 8, "url(#vermilion_pop)")
    b.text(x + 163, y + 741, "สุ่มแบบฝึกผสม (Smart Mix · ~3 น.)", 12.4, "#FFFFFF", 800, anchor="middle")
    draw_asym_rect(b, x + 314, y + 710, 63, 52, 8, 26, "#181A20")
    b.text(x + 345, y + 741, "▾", 16, "#FFFFFF", 900, anchor="middle")


def draw_10_flashcard_swipe(p: PhoneAndroidV4) -> None:
    """M3E Expressive Flashcard + Connected Morphing ButtonGroup (Active pill expands!)."""
    b, x, y = p.b, p.x, p.y
    p.draw_android_status()
    p.sub_header("Flashcard ปัดการ์ด", "x1.5 COMBO", "#FFE8E3", "#C7321D")

    b.rect(x + 24, y + 106, 345, 6, p.container, 3)
    b.rect(x + 24, y + 106, 145, 6, p.vermilion, 3)

    b.rect(x + 20, y + 128, 128, 28, "#FFE8E3", 14)
    b.text(x + 84, y + 146, "← ปัดซ้าย: ทวนใหม่", 10, p.vermilion, 800, anchor="middle")
    b.rect(x + 245, y + 128, 128, 28, "#E4F5F2", 14)
    b.text(x + 309, y + 146, "ปัดขวา: จำได้แล้ว →", 10, p.teal, 800, anchor="middle")

    b.rect(x + 48, y + 190, 297, 360, "#ECE9E4", 30, transform=f"rotate(-3.5 {x+196.5} {y+370})")
    b.group_open(transform=f"rotate(2 {x+196.5} {y+370})")
    b.rect(x + 30, y + 184, 333, 382, p.surface, 30, stroke=p.teal, stroke_w=2.4, filter_id="m3e_soft")
    b.rect(x + 48, y + 208, 56, 26, "#E4E6FB", 13)
    b.text(x + 76, y + 225, "noun", 10.2, p.indigo, 800, anchor="middle", latin_display=True)
    b.rect(x + 202, y + 208, 140, 26, "#E4F5F2", 13)
    b.text(x + 272, y + 225, "✓ จำได้แล้ว +15 XP", 10, p.teal, 900, anchor="middle")
    b.text(x + 196.5, y + 314, "Map", 50, p.ink, 900, anchor="middle", latin_display=True)
    b.text(x + 196.5, y + 344, "/mæp/", 14, p.muted, 600, anchor="middle", latin_display=True)
    b.path(f"M{x+74} {y+372} L{x+319} {y+372}", stroke="#ECE9E4", stroke_w=1.5)
    b.text(x + 196.5, y + 412, "แผนที่", 25, p.teal, 900, anchor="middle")
    b.text(x + 196.5, y + 444, "“ I use a map to travel. ”", 13, p.ink, 700, anchor="middle", latin_display=True)
    b.rect(x + 122, y + 486, 149, 38, p.container_low, 19)
    draw_icon(b, "speaker", x + 148, y + 505, 14, p.ink, p.vermilion)
    b.text(x + 206, y + 509, "ฟังเสียงออกเสียง", 11, p.ink, 800, anchor="middle")
    b.group_close()

    # M3E CONNECTED BUTTON GROUP (Pressed "พอได้" expands to full stadium pill!)
    b.text(x + 196.5, y + 616, "M3E Connected ButtonGroup (FSRS Rating)", 10.2, p.muted, 700, anchor="middle", latin_display=True)
    # 4 connected buttons with asymmetric inner seams (6dp) & expanded active pill!
    b.rect(x + 18, y + 634, 72, 58, "#FFE8E3", 10)
    b.text(x + 54, y + 660, "ลืม", 12, p.vermilion, 900, anchor="middle")
    b.text(x + 54, y + 678, "10 น.", 9, p.muted, 600, anchor="middle")

    b.rect(x + 94, y + 634, 72, 58, "#FEF3C7", 10)
    b.text(x + 130, y + 660, "ยาก", 12, "#B45309", 900, anchor="middle")
    b.text(x + 130, y + 678, "1 วัน", 9, p.muted, 600, anchor="middle")

    # ACTIVE EXPANDED PILL (29px full stadium radius!)
    b.rect(x + 170, y + 630, 128, 66, p.teal, 33)
    b.text(x + 234, y + 661, "พอได้ ✓", 14, "#FFFFFF", 900, anchor="middle")
    b.text(x + 234, y + 680, "ทวนอีก 4 วัน", 9.6, "#CCFBF1", 700, anchor="middle")

    b.rect(x + 302, y + 634, 73, 58, "#E4E6FB", 10)
    b.text(x + 338.5, y + 660, "ง่าย", 12, p.indigo, 900, anchor="middle")
    b.text(x + 338.5, y + 678, "10 วัน", 9, p.muted, 600, anchor="middle")

    p.pill_btn(x + 20, y + 720, 353, 50, "ไปต่อโหมด Exam ถัดไป  →", "#181A20")


def draw_11_quiz_wallpaper(p: PhoneAndroidV4) -> None:
    b, x, y = p.b, p.x, p.y
    b.clip_open("v4_s11", x + 1, y + 1, p.w - 2, p.h - 2, 39)
    b.rect(x, y, p.w, p.h, "url(#wp_sunset)")
    b.circle(x + 320, y + 128, 72, "#FFF7ED", opacity=0.72)
    b.circle(x + 42, y + 648, 220, "#F472B6", opacity=0.22)
    b.clip_close()
    p.draw_android_status()
    b.rect(x + 16, y + 46, 361, 44, "rgba(255,255,255,0.92)", 22)
    b.text(x + 34, y + 73, "‹ ออก", 12, p.ink, 700)
    b.text(x + 196.5, y + 73, "Meaning Quiz · 1 / 10", 12.4, "#C2410C", 800, anchor="middle", latin_display=True)
    b.rect(x + 292, y + 56, 72, 24, "#FFE8E3", 12)
    b.text(x + 328, y + 72, "x1.5 🔥", 9.8, p.vermilion, 800, anchor="middle")

    b.rect(x + 24, y + 100, 345, 6, "rgba(255,255,255,0.65)", 3)
    b.rect(x + 24, y + 100, 96, 6, p.vermilion, 3)

    b.rect(x + 16, y + 118, 361, 146, "rgba(255,255,255,0.94)", 26, filter_id="m3e_soft")
    b.rect(x + 164, y + 134, 65, 22, "#FFE8E3", 11)
    b.text(x + 196.5, y + 149, "noun", 10.2, p.vermilion, 800, anchor="middle", latin_display=True)
    b.text(x + 196.5, y + 200, "Map", 40, p.ink, 900, anchor="middle", latin_display=True)
    b.rect(x + 122, y + 218, 149, 28, "#FFF7ED", 14)
    draw_icon(b, "speaker", x + 146, y + 232, 12.5, "#C2410C", "#FDBA74")
    b.text(x + 206, y + 236, "ฟังเสียงออกเสียง", 10.6, "#C2410C", 800, anchor="middle")

    oy = y + 280
    for lbl, right in [("01  หนังสือเดินทาง", False), ("02  แผนที่", True), ("03  จุดหมายปลายทาง", False), ("04  กระเป๋าเดินทาง", False)]:
        b.rect(x + 16, oy, 361, 50, "#E4F5F2" if right else "rgba(255,255,255,0.92)", 18,
               stroke=p.teal if right else "none", stroke_w=2)
        b.text(x + 34, oy + 30, lbl, 13, p.teal if right else p.ink, 800 if right else 600)
        if right:
            b.rect(x + 286, oy + 13, 76, 24, p.teal, 12)
            b.text(x + 324, oy + 29, "✓ ถูกต้อง", 10, "#FFFFFF", 800, anchor="middle")
        oy += 60

    b.rect(x + 16, y + 538, 361, 250, "rgba(255,255,255,0.97)", 28, filter_id="m3e_soft")
    b.rect(x + 34, y + 554, 122, 24, "#E4F5F2", 12)
    b.text(x + 95, y + 570, "✓ ตอบถูกต้องแล้ว", 10.2, p.teal, 800, anchor="middle")
    b.text(x + 34, y + 600, "Map = แผนที่ (noun)", 14.5, p.ink, 900)
    b.rect(x + 34, y + 612, 156, 48, "#E4F5F2", 14)
    b.text(x + 46, y + 630, "คำตอบที่คุณเลือก", 9.4, p.muted, 600)
    b.text(x + 46, y + 649, "แผนที่ ✓", 12.2, p.teal, 800)
    b.rect(x + 202, y + 612, 156, 48, "#FFE8E3", 14)
    b.text(x + 214, y + 630, "รางวัล (Combo x1.5)", 9.4, p.muted, 600)
    b.text(x + 214, y + 649, "+1 แต้ม · +15 XP", 11.8, p.vermilion, 800, latin_display=True)
    b.rect(x + 34, y + 668, 324, 34, "#FEF3C7", 12)
    b.text(x + 48, y + 689, "Ex: I use a map to travel. (ใช้คู่กับคำว่า a)", 10.6, "#92400E", 700)
    p.pill_btn(x + 34, y + 714, 325, 48, "ไปต่อโหมดฟัง-สะกดคำ  →", "url(#teal_accent)")


def draw_12_audio_dictation(p: PhoneAndroidV4) -> None:
    """MAIN REPO EXTRACTION (dictation_quiz_screen): OLED Dark + M3E Wavy Progress + Spelling Tiles."""
    b, x, y = p.b, p.x, p.y
    b.clip_open("v4_s12", x + 1, y + 1, p.w - 2, p.h - 2, 39)
    b.rect(x, y, p.w, p.h, "url(#nothing_oled)")
    b.clip_close()
    p.draw_android_status(dark_text=False)
    p.sub_header("Audio Dictation · สะกดคำ", "3 / 10", "rgba(255,107,74,0.22)", "#FF785A", dark=True)

    # M3E WAVY PROGRESS INDICATOR (Android 16 Signature!)
    draw_wavy_progress(b, x + 28, y + 114, 337, 210, col="#FF6B4A")
    b.text(x + 196.5, y + 144, "ฟังเสียงแล้วสะกดคำศัพท์ลงช่อง (Listen → Write)", 11, "#9CA3AF", 600, anchor="middle")

    # Giant Organic Audio Play Button (Scallop!)
    draw_m3e_scallop(b, x + 196.5, y + 216, 48, 8, "url(#vermilion_pop)")
    draw_icon(b, "speaker", x + 196.5, y + 216, 30, "#FFFFFF", "#FEF08A")
    b.text(x + 196.5, y + 286, "แตะเพื่อฟังซ้ำ (0.8x ช้า / 1.0x ปกติ)", 10.6, "#CBD5E1", 600, anchor="middle")

    # Spelling Tile Field (spelling_tile_field.dart from Main Repo!)
    b.rect(x + 20, y + 314, 353, 198, "rgba(255,255,255,0.06)", 26, stroke="rgba(255,255,255,0.14)")
    b.text(x + 196.5, y + 344, "คำใบ้: “ แผนที่ ”  (noun · 3 ตัวอักษร)", 12, "#E5E7EB", 700, anchor="middle")
    for idx, (ch, st) in enumerate([("M", "ok"), ("a", "ok"), ("p", "cur")]):
        sx = x + 76 + idx * 84
        b.rect(sx, y + 366, 72, 74, "rgba(13,148,136,0.22)" if st == "ok" else "rgba(255,107,74,0.22)", 20,
               stroke="#2DD4BF" if st == "ok" else "#FF6B4A", stroke_w=2)
        b.text(sx + 36, y + 415, ch, 32, "#FFFFFF", 900, anchor="middle", latin_display=True)

    # ELSA Phoneme Verification Strip
    px = x + 66.5
    for lbl, cw, bg, fg in [("M ✓", 46, "rgba(45,212,191,0.18)", "#99F6E4"), ("a ✓", 46, "rgba(45,212,191,0.18)", "#99F6E4"),
                            ("p ✓", 46, "rgba(45,212,191,0.18)", "#99F6E4"), ("96% ชัดเจน", 96, "rgba(99,102,241,0.24)", "#C7D2FE")]:
        b.rect(px, y + 464, cw, 28, bg, 14)
        b.text(px + cw / 2, y + 482, lbl, 10, fg, 800, anchor="middle", latin_display=True)
        px += cw + 8

    # Speak STT / Hint Buttons
    b.rect(x + 20, y + 536, 170, 50, "rgba(255,255,255,0.10)", 25)
    draw_icon(b, "mic", x + 52, y + 561, 16, "#99F6E4", "#FFFFFF")
    b.text(x + 116, y + 566, "ฝึกพูดออกเสียง", 11.4, "#FFFFFF", 800, anchor="middle")

    b.rect(x + 203, y + 536, 170, 50, "rgba(255,255,255,0.10)", 25)
    draw_icon(b, "bulb", x + 235, y + 561, 16, "#FBBF24", "#FEF08A")
    b.text(x + 300, y + 566, "ขอคำใบ้ 1 ตัว", 11.4, "#FDE68A", 800, anchor="middle")

    p.pill_btn(x + 20, y + 610, 353, 54, "ตรวจการสะกดคำและไปต่อ  →", "url(#vermilion_pop)")
    b.rect(x + 20, y + 680, 353, 44, "none", 22, stroke="rgba(255,255,255,0.18)")
    b.text(x + 196.5, y + 707, "สลับเป็นโหมดพิมพ์ / ข้ามเสียงชั่วคราว", 11.2, "#9CA3AF", 600, anchor="middle")


# ==============================================================================
# ROW 4: MAIN REPO MATCHING PAIRS (3 HEARTS), SENTENCE, SPEED EXAM & NOTHING ANALYTICS
# ==============================================================================

def draw_13_matching_pairs(p: PhoneAndroidV4) -> None:
    """MAIN REPO EXTRACTION (due_matching_screen): 2-Column EN↔TH Matching Pairs + 3 Hearts + Timer."""
    b, x, y = p.b, p.x, p.y
    p.draw_android_status()
    p.sub_header("Matching Pairs · จับคู่", "00:24", "#ECE9E4", p.ink)

    # Top Hearts + Combo Telemetry Bar
    b.rect(x + 16, y + 106, 361, 44, p.surface, 22, filter_id="m3e_soft")
    for hi in range(3):
        draw_heart(b, x + 42 + hi * 24, y + 128, 17, p.vermilion if hi < 2 else "#DDD9D2")
    b.text(x + 126, y + 132, "เหลือ 2 / 3 หัวใจ", 10.6, p.muted, 700)
    b.rect(x + 286, y + 115, 78, 26, "#FFE8E3", 13)
    b.text(x + 325, y + 132, "x1.5 🔥", 10.2, p.vermilion, 800, anchor="middle")

    b.text(x + 196.5, y + 178, "แตะจับคู่คำภาษาอังกฤษ (ซ้าย) กับความหมายไทย (ขวา)", 10.8, p.muted, 600, anchor="middle")

    # Left Column (EN) & Right Column (TH) Matching Tiles
    left_words = [
        ("airport", "matched"),
        ("ticket", "selected"),
        ("luggage", "idle"),
        ("platform", "idle"),
        ("travel", "idle"),
    ]
    right_meanings = [
        ("กระเป๋าเดินทาง", "idle"),
        ("สนามบิน", "matched"),
        ("เดินทาง", "idle"),
        ("ตั๋วโดยสาร", "selected"),
        ("ชานชาลา", "idle"),
    ]
    ty = y + 196
    for idx in range(5):
        en, lst = left_words[idx]
        th, rst = right_meanings[idx]
        for col_x, txt, st, is_lat in [(x + 16, en, lst, True), (x + 203, th, rst, False)]:
            if st == "matched":
                bg, fg, bd = "#E4F5F2", p.teal, p.teal
            elif st == "selected":
                bg, fg, bd = "#E4E6FB", p.indigo, p.indigo
            else:
                bg, fg, bd = p.surface, p.ink, "none"
            b.rect(col_x, ty, 174, 72, bg, 20, stroke=bd, stroke_w=2 if bd != "none" else 0, filter_id="m3e_soft")
            b.text(col_x + 87, ty + 42, txt, 14.5 if is_lat else 13.5, fg, 800 if st != "idle" else 700,
                   anchor="middle", latin_display=is_lat)
            if st == "matched":
                b.text(col_x + 156, ty + 24, "✓", 11, p.teal, 900, anchor="middle")
        ty += 84

    # Live Pair Match Feedback Banner
    b.rect(x + 16, y + 630, 361, 56, "#E4E6FB", 20)
    b.text(x + 196.5, y + 654, "กำลังจับคู่: “ ticket ”  ↔  “ ตั๋วโดยสาร ”", 12, p.indigo, 900, anchor="middle")
    b.text(x + 196.5, y + 673, "จับคู่ถูกแล้ว 2 / 5 คู่ · ตอบไวได้รับโบนัส XP", 9.8, p.muted, 600, anchor="middle")

    p.pill_btn(x + 16, y + 704, 361, 52, "ยืนยันคู่ที่เลือก  →", "url(#m3e_indigo)")


def draw_14_sentence_builder(p: PhoneAndroidV4) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_android_status()
    p.sub_header("เรียงประโยคบริบท A1", "Offline", "#E4F5F2", p.teal)
    b.rect(x + 24, y + 106, 345, 6, p.container, 3)
    b.rect(x + 24, y + 106, 345, 6, p.teal, 3)

    b.rect(x + 16, y + 128, 361, 102, p.surface, 26, filter_id="m3e_soft")
    b.text(x + 34, y + 156, "ความหมายประโยคเป้าหมาย:", 10.6, p.muted, 700)
    b.text(x + 34, y + 185, "“ ฉันใช้แผนที่สำหรับการเดินทาง ”", 16.5, p.ink, 900)
    b.text(x + 34, y + 211, "Offline A1 Sentence Engine · ทำงานได้ 100%", 10.2, p.teal, 700)

    b.rect(x + 16, y + 244, 361, 148, p.surface, 26, filter_id="m3e_soft")
    b.text(x + 34, y + 272, "ประโยคที่เรียง (สีแยกตามชนิดคำ POS):", 11, p.muted, 700)
    pos_chip = {"noun": ("#E4E6FB", p.indigo), "verb": ("#E4F5F2", p.teal), "fn": (p.container_low, p.ink)}
    px, py = x + 34, y + 292
    for w_txt, ww, kind in [("I", 44, "fn"), ("use", 58, "verb"), ("a", 40, "fn"), ("map", 62, "noun"), ("to", 44, "fn"), ("travel", 72, "verb")]:
        if px + ww > x + 356:
            px, py = x + 34, py + 46
        cbg, cfg = pos_chip[kind]
        b.rect(px, py, ww, 38, cbg, 14)
        b.text(px + ww / 2, py + 24, w_txt, 13.2, cfg, 800, anchor="middle", latin_display=True)
        px += ww + 8

    b.text(x + 20, y + 426, "คลังคำศัพท์ที่เหลือ (แตะเพื่อเพิ่มลงประโยค):", 11.2, p.ink, 700)
    bx = x + 20
    for w_txt, ww in [("map", 62), ("travel", 72), ("use", 58), ("I", 44), ("to", 44)]:
        b.rect(bx, y + 444, ww, 38, p.surface, 14, filter_id="m3e_soft")
        b.text(bx + ww / 2, y + 468, w_txt, 13, p.muted, 700, anchor="middle", latin_display=True)
        bx += ww + 8

    b.rect(x + 16, y + 512, 361, 68, "#FEF3C7", 20)
    b.text(x + 34, y + 538, "โครงสร้าง A1: Subject + Verb + Object", 11.6, "#92400E", 800)
    b.text(x + 34, y + 560, "● น้ำเงิน = คำนาม (noun)  ·  ● เขียว = คำกริยา (verb)", 10.2, "#78350F", 700)

    p.pill_btn(x + 20, y + 608, 353, 52, "ตรวจสอบความถูกต้องของประโยค  →", "url(#teal_accent)")
    b.rect(x + 20, y + 676, 353, 46, p.container, 23)
    b.text(x + 196.5, y + 704, "ล้างประโยคเพื่อเรียงใหม่", 12.6, p.muted, 700, anchor="middle")


def draw_15_score_speed_exam(p: PhoneAndroidV4) -> None:
    """MAIN REPO EXTRACTION (Speed Exam / Ghost Personal Best) + Nothing 24-Tick Accuracy Ring."""
    b, x, y = p.b, p.x, p.y
    p.draw_android_status()
    p.sub_header("ผลสอบ & สถิติส่วนตัว", "Speed Exam", "#FFE8E3", "#C7321D")

    # Nothing OLED Shareable Result Card
    b.rect(x + 28, y + 108, 337, 520, "url(#nothing_oled)", 32)
    b.rect(x + 114, y + 130, 165, 22, "rgba(255,107,74,0.20)", 11)
    b.text(x + 196.5, y + 145, "PERSONAL BEST BEAT!", 9, "#FF785A", 800, anchor="middle", latin_display=True)

    draw_m3e_scallop(b, x + 196.5, y + 214, 42, 8, "rgba(255,255,255,0.10)")
    draw_lexi_mascot(b, x + 196.5, y + 214, scale=1.02, mood="proud")
    b.text(x + 196.5, y + 278, "เร็วกว่าสถิติเดิม -4.2 วินาที!", 17.5, "#FFFFFF", 900, anchor="middle")
    b.text(x + 196.5, y + 298, "Speed Exam · หมวดการท่องเที่ยว (Travel)", 10.6, "#9CA3AF", 500, anchor="middle")

    # Nothing OS 24-Segment Accuracy Ring
    draw_nothing_tick_ring(b, x + 196.5, y + 378, 54, 24, 19, "#2DD4BF", "rgba(255,255,255,0.14)", tick_len=11, stroke_w=3.8)
    b.text(x + 196.5, y + 384, "8/10", 28, "#FFFFFF", 900, anchor="middle", latin_display=True)
    b.text(x + 196.5, y + 404, "80% · 00:41", 10, "#99F6E4", 700, anchor="middle", latin_display=True)

    for bx_p, val, sub, vc in [(x + 48, "+120 XP", "Combo x1.5", "#FBBF24"),
                               (x + 148, "5 วัน", "สตรีคต่อเนื่อง", "#FF785A"),
                               (x + 248, "+3 คำ", "จำแม่นขึ้น", "#2DD4BF")]:
        b.rect(bx_p, y + 462, 94, 54, "rgba(255,255,255,0.08)", 16)
        b.text(bx_p + 47, y + 486, val, 14, vc, 900, anchor="middle", latin_display=True)
        b.text(bx_p + 47, y + 504, sub, 8.8, "#9CA3AF", 600, anchor="middle")

    b.rect(x + 48, y + 534, 296, 40, "rgba(45,212,191,0.16)", 16)
    b.text(x + 196, y + 558, "บันทึกผลลง Pre/Post Telemetry เรียบร้อย ✓", 10.8, "#99F6E4", 800, anchor="middle")
    b.text(x + 196.5, y + 604, "@natapong  ·  LexiQuest Android 2026", 9.2, "#6B7280", 600, anchor="middle", latin_display=True)

    p.pill_btn(x + 20, y + 648, 353, 52, "แชร์การ์ดสถิติ (9:16)  ↗", "url(#vermilion_pop)")
    b.rect(x + 20, y + 716, 353, 46, p.surface, 23, filter_id="m3e_soft")
    b.text(x + 196.5, y + 744, "เปิด Nothing Analytics Dashboard  →", 12, p.ink, 800, anchor="middle")


def draw_16_nothing_analytics(p: PhoneAndroidV4) -> None:
    """Nothing OS 3.0 × M3E Telemetry Dashboard (Tabular Numerals + Dot-Matrix 28-Day Heatmap)."""
    b, x, y = p.b, p.x, p.y
    p.draw_android_status()
    p.sub_header("Nothing Analytics", "28 วัน", "#181A20", "#FFFFFF")

    for idx, (val, lbl, col, bg) in enumerate([
        ("68%", "WMR จำแม่น", p.teal, "#E4F5F2"),
        ("92%", "SCR จบรอบ", p.indigo, "#E4E6FB"),
        ("84%", "ความแม่นยำ", p.vermilion, "#FFE8E3"),
    ]):
        kx = x + 16 + idx * 124
        b.rect(kx, y + 106, 113, 70, bg, 22)
        b.text(kx + 56.5, y + 142, val, 24, col, 900, anchor="middle", latin_display=True)
        b.text(kx + 56.5, y + 162, lbl, 9.4, p.muted, 700, anchor="middle")

    # 5-Level FSRS Columns
    b.rect(x + 16, y + 190, 361, 186, p.surface, 26, filter_id="m3e_soft")
    b.text(x + 34, y + 218, "FSRS MEMORY TIERS (48 WORDS)", 10.6, p.muted, 800, latin_display=True)
    bx = x + 38
    for l1, l2, cnt, bh, fill in [("L1", "ใหม่", "10", 42, "#D6D3CD"), ("L2", "เริ่ม", "6", 30, "url(#bar_vermilion)"),
                                  ("L3", "คุ้น", "10", 54, "#F59E0B"), ("L4", "ดี", "12", 76, "url(#m3e_indigo)"), ("L5", "แม่น", "10", 64, "url(#bar_teal)")]:
        b.text(bx + 23, y + 330 - bh - 6, cnt, 10, p.ink, 800, anchor="middle", latin_display=True)
        b.rect(bx, y + 330 - bh, 46, bh, fill, 12)
        b.text(bx + 23, y + 347, l1, 9.6, p.ink, 800, anchor="middle", latin_display=True)
        b.text(bx + 23, y + 360, l2, 8.6, p.muted, 500, anchor="middle")
        bx += 66

    # 7-Day Bars
    b.rect(x + 16, y + 390, 361, 178, p.surface, 26, filter_id="m3e_soft")
    b.text(x + 34, y + 418, "7-DAY STUDY ACTIVITY", 10.6, p.muted, 800, latin_display=True)
    b.rect(x + 298, y + 404, 62, 20, "#FFE8E3", 10)
    b.text(x + 329, y + 417.5, "เป้า 10/วัน", 8.6, "#C7321D", 800, anchor="middle")
    b.path(f"M{x+34} {y+496} L{x+358} {y+496}", stroke=p.vermilion, stroke_w=1.4, stroke_dash="4,4")
    dx = x + 42
    for dl, dh, met in [("จ", 36, True), ("อ", 58, True), ("พ", 24, False), ("พฤ", 70, True), ("ศ", 48, True), ("ส", 78, True), ("อา", 52, True)]:
        b.rect(dx, y + 534 - dh, 28, dh, "#181A20" if met else "#DDD9D2", 14)
        b.text(dx + 14, y + 552, dl, 10, p.ink if met else p.muted, 700, anchor="middle")
        dx += 46

    # Nothing OS 3.0 DOT-MATRIX 28-DAY HEATMAP!
    b.rect(x + 16, y + 582, 361, 202, "url(#nothing_oled)", 26)
    b.text(x + 34, y + 610, "STREAK MATRIX · 25 / 28 DAYS", 10.4, "#FFFFFF", 800, letter_spacing=0.6, latin_display=True)
    heat = [[0, 1, 2, 3, 2, 1, 3], [2, 3, 3, 0, 2, 3, 4], [1, 2, 4, 3, 2, 1, 3], [3, 4, 2, 4, 4, 3, 2]]
    hcols = ["#2A2D38", "#5E3A35", "#B34636", "#FF6B4A", "#2DD4BF"]
    for rr, row_vals in enumerate(heat):
        for cc, lv in enumerate(row_vals):
            b.circle(x + 56 + cc * 46, y + 642 + rr * 31, 11, hcols[lv])
    b.text(x + 34, y + 768, "● พัก  ·  ● ฝึกปกติ  ·  ● เป้าหมายครบ (Golden Time)", 9.2, "#9CA3AF", 600)


# ==============================================================================
# ROW 5: M3E ORGANIC BADGES, NOW BAR SHOP, MONET PREVIEW & ONE UI SETTINGS
# ==============================================================================

def draw_17_quests_m3e_badges(p: PhoneAndroidV4) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_android_status()
    p.sub_header("ภารกิจ & เหรียญ M3E", "Lv.4", "#181A20", "#FFFFFF")

    b.rect(x + 16, y + 106, 361, 124, "url(#nothing_oled)", 26)
    draw_m3e_scallop(b, x + 70, y + 168, 34, 8, "rgba(255,255,255,0.12)")
    draw_lexi_mascot(b, x + 70, y + 168, scale=0.82, mood="cheering")
    b.text(x + 122, y + 144, "Lv.4 · Word Explorer", 17.5, "#FFFFFF", 900, latin_display=True)
    b.text(x + 122, y + 166, "420 / 500 XP  ·  อีก 80 XP ขึ้น Lv.5", 10.4, "#9CA3AF", 600)
    b.rect(x + 122, y + 182, 234, 10, "rgba(255,255,255,0.16)", 5)
    b.rect(x + 122, y + 182, 196, 10, "url(#vermilion_pop)", 5)
    b.text(x + 122, y + 212, "ปลดล็อกแล้ว 2/4 รูปทรง M3E · ภารกิจ 2/3", 9.6, "#99F6E4", 700)

    # One UI Grouped Daily Quests
    b.text(x + 20, y + 256, "ภารกิจรายวัน (One UI Grouped)", 12.6, p.ink, 900)
    qy = y + 270
    for idx, (ico, ic, qt, qs, prog, bl, bbg, bfg) in enumerate([
        ("clock", p.vermilion, "ทบทวน Golden Time 5 คำ", "5 / 5 สำเร็จแล้ว!", 1.0, "รับ +15", p.vermilion, "#FFFFFF"),
        ("swap", p.indigo, "เล่น Matching Pairs 1 รอบ", "กำลังดำเนินการ 0 / 1", 0.35, "ไปเล่น", "#E4E6FB", p.indigo),
        ("flame", p.teal, "รักษาความแม่นยำ ≥ 80%", "1 / 1 รับรางวัลแล้ว ✓", 1.0, "รับแล้ว", "#E4F5F2", p.teal),
    ]):
        rad = 24 if idx in (0, 2) else 10
        b.rect(x + 16, qy, 361, 82, p.surface, rad, filter_id="m3e_soft")
        b.rect(x + 28, qy + 20, 36, 36, p.container_low, 12)
        draw_icon(b, ico, x + 46, qy + 38, 17, ic, "#CBD5E1")
        b.text(x + 76, qy + 29, qt, 12, p.ink, 800)
        b.text(x + 76, qy + 47, qs, 9.8, p.muted, 500)
        b.rect(x + 76, qy + 58, 174, 6, p.container, 3)
        b.rect(x + 76, qy + 58, round(174 * prog), 6, ic, 3)
        b.rect(x + 266, qy + 25, 96, 32, bbg, 16)
        b.text(x + 314, qy + 45, bl, 10, bfg, 800, anchor="middle")
        qy += 86

    # M3E EXPRESSIVE ORGANIC SHAPE BADGES (Scallop, Clover, Cookie!)
    b.text(x + 20, y + 558, "เหรียญรางวัลรูปทรง M3E (Android 16)", 12.6, p.ink, 900)
    for idx, (shp, fill, ico, nm, st, earned) in enumerate([
        ("scallop", "url(#med_gold)", "star", "Perfect 10", "ปลดล็อก ✓", True),
        ("clover", "url(#med_emerald)", "clock", "Golden Timer", "ปลดล็อก ✓", True),
        ("cookie", "#DDD9D2", "flame", "7-Day Fire", "5 / 7 วัน", False),
        ("scallop", "#DDD9D2", "brain", "50 Mastered", "22 / 50 คำ", False),
    ]):
        br, bc = divmod(idx, 2)
        bx, by = x + 16 + bc * 187, y + 572 + br * 102
        b.rect(bx, by, 174, 90, p.surface if earned else p.container_low, 24, filter_id="m3e_soft")
        if shp == "scallop":
            draw_m3e_scallop(b, bx + 40, by + 45, 25, 8, fill)
        elif shp == "clover":
            draw_m3e_clover(b, bx + 40, by + 45, 21, fill)
        else:
            draw_m3e_scallop(b, bx + 40, by + 45, 25, 12, fill)
        draw_icon(b, ico, bx + 40, by + 45, 18, "#FFFFFF" if earned else "#6B7280", "#FFFFFF")
        b.text(bx + 76, by + 40, nm, 12, p.ink if earned else p.muted, 900, latin_display=True)
        b.text(bx + 76, by + 59, st, 9.6, p.teal if earned else p.muted, 700)


def draw_18_motivational_shop(p: PhoneAndroidV4) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_android_status()
    b.text(x + 20, y + 70, "ร้านค้ารางวัล & ไอเทม", 21, p.ink, 900)

    b.rect(x + 16, y + 86, 361, 64, "url(#nothing_oled)", 24)
    draw_icon(b, "star", x + 40, y + 111, 15, "#FBBF24", "#FEF08A")
    b.text(x + 56, y + 115, "แต้มใช้แลก: 53", 13.5, "#FFFFFF", 900)
    b.text(x + 34, y + 134, "ไม่หักจากคะแนนสะสมวิจัย (128)", 9.4, "#9CA3AF", 500)
    b.rect(x + 218, y + 102, 68, 32, "rgba(255,255,255,0.12)", 16)
    draw_icon(b, "sparkle", x + 239, y + 118, 13, "#FDE68A", "#FFFFFF")
    b.text(x + 260, y + 122, "3", 11.5, "#FDE68A", 800, anchor="middle", latin_display=True)
    b.rect(x + 294, y + 102, 68, 32, "rgba(255,255,255,0.12)", 16)
    draw_icon(b, "shield", x + 315, y + 118, 13, "#60A5FA", "#FFFFFF")
    b.text(x + 336, y + 122, "1", 11.5, "#93C5FD", 800, anchor="middle", latin_display=True)

    b.rect(x + 16, y + 164, 361, 74, "#E4E6FB", 24)
    draw_m3e_clover(b, x + 52, y + 201, 20, p.indigo)
    draw_icon(b, "shield", x + 52, y + 201, 18, "#FFFFFF", "#C7D2FE")
    b.text(x + 86, y + 193, "Streak Freeze Shield", 12.8, "#1E256E", 900, latin_display=True)
    b.text(x + 86, y + 212, "กันสตรีคหลุดอัตโนมัติ 1 วัน · มี 1 ชิ้น", 9.8, "#434DA8", 600)
    b.rect(x + 286, y + 185, 76, 32, "#181A20", 16)
    b.text(x + 324, y + 205, "25 แต้ม", 10.2, "#FFFFFF", 800, anchor="middle")

    b.text(x + 20, y + 262, "ธีมวอลเปเปอร์ (ดูดสี Monet Dynamic อัตโนมัติ)", 11.4, p.ink, 800)
    for name, status, grad, fg, bgp, eq, wx, wy in [
        ("Sunset Aurora", "ใช้งานอยู่ ✓", "url(#wp_sunset)", p.teal, "#E4F5F2", True, x + 16, y + 276),
        ("Cyber Midnight", "พรีวิว · 40 แต้ม", "url(#wp_cyber)", p.indigo, "#E4E6FB", False, x + 203, y + 276),
        ("Sakura Breeze", "แลกแล้ว · กดใช้", "url(#wp_sakura)", p.violet, "#F3E8FF", False, x + 16, y + 492),
        ("Starlight Gold", "แลกด้วย 3 ดาว", "url(#wp_starlight)", "#B45309", "#FEF3C7", False, x + 203, y + 492),
    ]:
        b.rect(wx, wy, 174, 202, p.surface, 24, stroke=p.teal if eq else "none", stroke_w=2, filter_id="m3e_soft")
        b.rect(wx + 10, wy + 10, 154, 112, grad, 18)
        b.text(wx + 14, wy + 144, name, 12.8, p.ink, 900, latin_display=True)
        b.rect(wx + 12, wy + 158, 150, 32, p.teal if eq else bgp, 16)
        b.text(wx + 87, wy + 178, status, 10, "#FFFFFF" if eq else fg, 800, anchor="middle")

    # Samsung Now Bar Status Capsule above Floating Toolbar
    b.rect(x + 28, y + 710, 337, 46, p.container, 23)
    b.text(x + 196.5, y + 737, "NOW BAR · แต้มคงเหลือ 53 · แลกได้ 2 ธีมใหม่", 10.4, p.ink, 800, anchor="middle")

    p.draw_m3e_floating_toolbar(active_tab=2)


def draw_19_wallpaper_preview(p: PhoneAndroidV4) -> None:
    b, x, y = p.b, p.x, p.y
    b.clip_open("v4_s19", x + 1, y + 1, p.w - 2, p.h - 2, 39)
    b.rect(x, y, p.w, p.h, "url(#wp_cyber)")
    b.circle(x + 332, y + 168, 155, "#3B49DF", opacity=0.34)
    b.circle(x + 48, y + 622, 195, "#2DD4BF", opacity=0.28)
    b.clip_close()
    p.draw_android_status(dark_text=False)
    p.sub_header("พรีวิว: Cyber Midnight", "40 แต้ม", "rgba(45,212,191,0.22)", "#99F6E4", dark=True)
    b.rect(x + 70, y + 108, 253, 26, "rgba(255,255,255,0.14)", 13)
    b.text(x + 196.5, y + 125, "Android Monet Dynamic Seed · WCAG AA", 9.6, "#E0F2FE", 700, anchor="middle", latin_display=True)

    b.rect(x + 20, y + 158, 353, 190, "rgba(255,255,255,0.95)", 28, filter_id="m3e_soft")
    b.rect(x + 162, y + 178, 69, 22, "#E0F2FE", 11)
    b.text(x + 196.5, y + 193, "noun", 10.5, "#0369A1", 800, anchor="middle", latin_display=True)
    b.text(x + 196.5, y + 254, "Aurora", 40, p.ink, 900, anchor="middle", latin_display=True)
    b.text(x + 196.5, y + 280, "/ɔːˈrɔː.rə/", 13, p.muted, 600, anchor="middle", latin_display=True)
    b.rect(x + 122, y + 300, 149, 32, "#E0F2FE", 16)
    draw_icon(b, "speaker", x + 148, y + 316, 13, "#0369A1", "#38BDF8")
    b.text(x + 206, y + 320, "ฟังเสียงออกเสียง", 10.8, "#0369A1", 800, anchor="middle")

    for idx, (lbl, right) in enumerate([("01  แสงเหนือ", True), ("02  รุ้งกินน้ำ", False), ("03  พายุหิมะ", False)]):
        cy = y + 372 + idx * 58
        b.rect(x + 20, cy, 353, 48, "#CCFBF1" if right else "rgba(255,255,255,0.90)", 18,
               stroke="#14B8A6" if right else "none", stroke_w=2)
        b.text(x + 38, cy + 29, lbl, 13, "#0F766E" if right else p.ink, 800 if right else 600)
        if right:
            b.rect(x + 282, cy + 12, 74, 24, "#0D9488", 12)
            b.text(x + 319, cy + 28, "✓ ผ่าน AA", 9.6, "#FFFFFF", 800, anchor="middle")

    b.rect(x + 16, y + 634, 361, 168, "rgba(20,21,26,0.82)", 28, stroke="rgba(255,255,255,0.18)")
    b.text(x + 36, y + 666, "Cyber Midnight Aurora", 15, "#FFFFFF", 900, latin_display=True)
    b.text(x + 36, y + 686, "Monet Cyan-Teal Seed · คงเหลือ 13 แต้มหลังแลก", 9.8, "#99F6E4", 600)
    p.pill_btn(x + 32, y + 706, 329, 46, "✓  แลกและติดตั้งวอลเปเปอร์นี้ (40 แต้ม)", "url(#teal_accent)", size=12.4)
    b.text(x + 196.5, y + 782, "กลับไปยังร้านค้ารางวัล", 11.8, "#CBD5E1", 600, anchor="middle")


def draw_20_oneui_comfort_settings(p: PhoneAndroidV4) -> None:
    """One UI 7/8 Grouped Settings (24dp outer / 6dp inner seam, zero hairline dividers)."""
    b, x, y = p.b, p.x, p.y
    p.draw_android_status()

    b.rect(x + 16, y + 48, 361, 174, p.surface, 28, filter_id="m3e_soft")
    draw_m3e_clover(b, x + 196.5, y + 98, 28, "#E4E6FB")
    draw_lexi_mascot(b, x + 196.5, y + 98, scale=0.76, mood="happy")
    b.text(x + 196.5, y + 152, "ณฐพงษ์ มณีรัตน์  (อายุ 21 ปี)", 15, p.ink, 900, anchor="middle")
    b.text(x + 196.5, y + 172, "natapong@kmutnb.ac.th · ยืนยันแล้ว", 10.6, p.teal, 700, anchor="middle", latin_display=True)
    b.rect(x + 42, y + 186, 309, 24, p.container_low, 12)
    b.text(x + 196.5, y + 202, "Lv.4 Word Explorer  ·  สตรีค 5 วัน  ·  โล่ 1 ชิ้น", 10, p.ink, 700, anchor="middle")

    # 2×2 Stats
    for val, lbl, col, bg, sx, sy in [
        ("53 แต้ม", "แต้มใช้แลกรางวัล", p.indigo, "#E4E6FB", x + 16, y + 236),
        ("3 ดาว", "ดาวพิเศษ (10/10)", "#B45309", "#FEF3C7", x + 203, y + 236),
        ("128", "คะแนนสะสมวิจัย", p.teal, "#E4F5F2", x + 16, y + 318),
        ("68%", "WMR คำจำแม่น", p.vermilion, "#FFE8E3", x + 203, y + 318),
    ]:
        b.rect(sx, sy, 174, 70, bg, 22)
        b.text(sx + 16, sy + 32, val, 19, col, 900, latin_display=True)
        b.text(sx + 16, sy + 53, lbl, 9.8, p.muted, 600)

    b.text(x + 22, y + 414, "การตั้งค่า (One UI 7 Segmented Group)", 11.8, p.ink, 800)
    # 4 Segmented Grouped Rows (3px gap, 22px top/bottom outer, 8px inner!)
    ry = y + 426
    for idx, (ico, ic, rt, rs, is_toggle) in enumerate([
        ("edit", p.indigo, "แก้ไขชื่อ-นามสกุล และอายุ", "อัปเดตข้อมูลโปรไฟล์ส่วนตัว (UC-04)", False),
        ("trophy", "#D97706", "ภารกิจ & เหรียญรูปทรง M3E", "2/3 ภารกิจ · 2/4 เหรียญตรา", False),
        ("chart", p.teal, "Nothing Analytics Dashboard", "5-Level FSRS & 28-Day Dot Matrix", False),
        ("eye", "#57534E", "โหมดอ่านสบายตา + Deep Focus", "HONOR Warm Paper · ซ่อน XP ลดสิ่งรบกวน", True),
    ]):
        rad = 22 if idx in (0, 3) else 8
        b.rect(x + 16, ry, 361, 56, "#FAF6EE" if is_toggle else p.surface, rad, filter_id="m3e_soft")
        b.rect(x + 28, ry + 12, 32, 32, "#F0E9DA" if is_toggle else p.container_low, 11)
        draw_icon(b, ico, x + 44, ry + 28, 15.5, ic, "#CBD5E1")
        b.text(x + 70, ry + 25, rt, 11.6, "#2B2620" if is_toggle else p.ink, 800)
        b.text(x + 70, ry + 43, rs, 9.4, "#665E53" if is_toggle else p.muted, 500)
        if is_toggle:
            b.rect(x + 318, ry + 16, 42, 24, p.teal, 12)
            b.circle(x + 348, ry + 28, 9.5, "#FFFFFF")
        else:
            b.text(x + 354, ry + 34, "›", 18, p.muted, 700, anchor="middle")
        ry += 60

    b.rect(x + 16, y + 682, 361, 46, "#FFE8E3", 23)
    b.text(x + 196.5, y + 710, "ออกจากระบบ", 12.8, p.vermilion, 800, anchor="middle")

    p.draw_m3e_floating_toolbar(active_tab=3)


def slice_frames_and_boards(master_png: Path, out_dir: Path, names: list[str]) -> None:
    frames_dir = out_dir / "frames_20_v4"
    if frames_dir.exists():
        shutil.rmtree(frames_dir)
    frames_dir.mkdir(parents=True)
    board_groups = [
        ("board20_v4_1_android_atomic_home.png", 0),
        ("board20_v4_2_oneui_vocab_4way_import.png", 1),
        ("board20_v4_3_exam_arcade_dictation.png", 2),
        ("board20_v4_4_matching_speed_nothing.png", 3),
        ("board20_v4_5_m3e_badges_oneui_settings.png", 4),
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
        ("หมวดหมู่", "05_categories", 20, 776, 88, 58),
        ("เรียนรู้", "04_android_atomic_home", 108, 776, 88, 58),
        ("ร้านค้า", "18_motivational_shop", 196, 776, 88, 58),
        ("ตั้งค่า", "20_oneui_comfort_settings", 284, 776, 89, 58),
    ]
    hotspots: dict[str, list[tuple[str, str, int, int, int, int]]] = {
        "01_login": [("เข้าสู่ระบบ", "04_android_atomic_home", 36, 492, 321, 48), ("สมัครสมาชิก", "02_register", 24, 572, 345, 48), ("ยืนยันอีเมล", "03_verify_email", 60, 636, 273, 24)],
        "02_register": [("ย้อนกลับ", "@back", 16, 46, 48, 46), ("ส่งลิงก์", "03_verify_email", 24, 524, 345, 52)],
        "03_verify_email": [("ย้อนกลับ", "@back", 16, 46, 48, 46), ("ไปต่อ", "04_android_atomic_home", 24, 530, 345, 52)],
        "04_android_atomic_home": [
            ("Nothing Analytics", "16_nothing_analytics", 16, 368, 174, 178),
            ("Exam & Arcade Hub", "09_exam_arcade_hub", 203, 368, 174, 178),
            ("ภารกิจ", "17_quests_m3e_badges", 16, 560, 174, 62),
            ("นำเข้า 4 วิธี", "08_4way_word_import", 203, 560, 174, 62),
            ("SplitButton 5 นาที", "10_flashcard_swipe", 16, 636, 361, 52),
            ("Now Bar Golden Time", "09_exam_arcade_hub", 30, 706, 333, 52),
            *nav_tabs,
        ],
        "05_categories": [("เปิด Travel", "06_vocab_list", 296, 234, 68, 30), ("เปิด Food", "06_vocab_list", 296, 373, 68, 30), *nav_tabs],
        "06_vocab_list": [("ย้อนกลับ", "05_categories", 16, 46, 48, 46), ("เพิ่ม 4 วิธี", "08_4way_word_import", 16, 106, 361, 40), ("รายละเอียด airport", "07_word_detail", 16, 160, 240, 110)],
        "07_word_detail": [("ย้อนกลับ", "06_vocab_list", 16, 46, 48, 46), ("ฝึกคำนี้", "09_exam_arcade_hub", 16, 732, 361, 52)],
        "08_4way_word_import": [("ย้อนกลับ", "06_vocab_list", 16, 46, 48, 46), ("บันทึก 3 คำ", "06_vocab_list", 16, 558, 361, 50)],
        "09_exam_arcade_hub": [
            ("ย้อนกลับ", "04_android_atomic_home", 16, 46, 48, 46),
            ("Speed Exam", "15_score_speed_exam", 203, 108, 174, 134),
            ("Flashcard", "10_flashcard_swipe", 16, 284, 174, 120),
            ("Meaning Quiz", "11_quiz_wallpaper", 203, 284, 174, 120),
            ("Matching Pairs", "13_matching_pairs", 16, 418, 174, 120),
            ("Audio Dictation", "12_audio_dictation", 203, 418, 174, 120),
            ("Sentence Builder", "14_sentence_builder", 203, 552, 174, 120),
            ("Smart Mix", "10_flashcard_swipe", 16, 710, 361, 52),
        ],
        "10_flashcard_swipe": [("ย้อนกลับ", "09_exam_arcade_hub", 16, 46, 48, 46), ("ไปโหมดถัดไป", "11_quiz_wallpaper", 20, 720, 353, 50)],
        "11_quiz_wallpaper": [("ออก", "09_exam_arcade_hub", 16, 46, 70, 44), ("ไปฟัง-สะกด", "12_audio_dictation", 34, 714, 325, 48)],
        "12_audio_dictation": [("ย้อนกลับ", "09_exam_arcade_hub", 16, 46, 48, 46), ("ไปจับคู่", "13_matching_pairs", 20, 610, 353, 54)],
        "13_matching_pairs": [("ย้อนกลับ", "09_exam_arcade_hub", 16, 46, 48, 46), ("ไปเรียงประโยค", "14_sentence_builder", 16, 704, 361, 52)],
        "14_sentence_builder": [("ย้อนกลับ", "13_matching_pairs", 16, 46, 48, 46), ("ดูผลสอบ", "15_score_speed_exam", 20, 608, 353, 52)],
        "15_score_speed_exam": [("ย้อนกลับ", "04_android_atomic_home", 16, 46, 48, 46), ("Nothing Analytics", "16_nothing_analytics", 20, 716, 353, 46)],
        "16_nothing_analytics": [("ย้อนกลับ", "04_android_atomic_home", 16, 46, 48, 46)],
        "17_quests_m3e_badges": [("ย้อนกลับ", "04_android_atomic_home", 16, 46, 48, 46), ("ไป Matching", "13_matching_pairs", 266, 381, 96, 32)],
        "18_motivational_shop": [("พรีวิว Cyber Midnight", "19_wallpaper_preview", 203, 276, 174, 202), *nav_tabs],
        "19_wallpaper_preview": [("ย้อนกลับ", "18_motivational_shop", 16, 46, 48, 46), ("ติดตั้ง", "11_quiz_wallpaper", 32, 706, 329, 46)],
        "20_oneui_comfort_settings": [("ภารกิจ/M3E", "17_quests_m3e_badges", 16, 486, 361, 56), ("Analytics", "16_nothing_analytics", 16, 546, 361, 56), ("ออกจากระบบ", "01_login", 16, 682, 361, 46), *nav_tabs],
    }

    frames_dir = out_dir / "frames_20_v4"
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
    proto_html = out_dir / "LexiQuest-Thesis-20-v4-Prototype.html"
    proto_html.write_text(
        f"""<!doctype html>
<html lang="th"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>LexiQuest-Thesis V4 · Flagship Android 2026 Prototype</title>
<style>
*{{box-sizing:border-box;font-family:'Noto Sans Thai',system-ui,sans-serif}}
body{{margin:0;background:linear-gradient(160deg,#EFECE6 0%,#F7F5F2 60%,#E7E4DE 100%);color:#181A20;min-height:100vh;display:flex;flex-direction:column;align-items:center;padding:18px;gap:14px}}
header{{max-width:1040px;width:100%;background:#fff;border-radius:22px;padding:12px 16px;display:flex;flex-wrap:wrap;gap:6px;align-items:center;box-shadow:0 8px 24px rgba(24,26,32,0.08)}}
header strong{{margin-right:8px;color:#F04A32}}
header button{{border:none;background:#ECE9E4;color:#181A20;border-radius:12px;padding:5px 10px;font-size:11.5px;cursor:pointer;font-weight:700}}
header button:hover{{background:#181A20;color:#fff}}
main{{width:393px;max-width:100%;background:#F7F5F2;border-radius:40px;overflow:hidden;box-shadow:0 24px 60px rgba(24,26,32,0.22);border:6px solid #BDB9B2;position:relative}}
section{{position:relative;aspect-ratio:393/852}}
img{{width:100%;height:100%;display:block}}
a{{position:absolute;border-radius:14px;transition:background .15s}}
a:hover{{background:rgba(240,74,50,0.12);outline:1.5px dashed rgba(240,74,50,0.55)}}
</style></head>
<body>
<header><strong>LexiQuest V4 · Flagship Android 2026 (20 Screens):</strong>{pills}</header>
<main>{''.join(sections)}</main>
<script>
const stack = ['04_android_atomic_home'];
function render(id) {{
  const el = document.getElementById(id) || document.getElementById('04_android_atomic_home');
  document.querySelectorAll('section').forEach(s => s.hidden = true);
  el.hidden = false;
  document.title = el.dataset.title + ' · LexiQuest V4 Android';
}}
function go(t) {{
  if (t === '@back') {{ if (stack.length > 1) stack.pop(); render(stack[stack.length - 1]); return; }}
  if (stack[stack.length - 1] !== t) stack.push(t);
  render(t);
}}
document.addEventListener('click', e => {{ const a = e.target.closest('a'); if (!a) return; e.preventDefault(); go(a.getAttribute('href').slice(1)); }});
const init = location.hash.slice(1) || '04_android_atomic_home';
stack[0] = init; render(init);
</script></body></html>""",
        encoding="utf-8",
    )
    return proto_html


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    board = EditorialBoard(width=BOARD_W, height=BOARD_H)
    init_v4_defs(board)

    board.text(73, 56, "LEXIQUEST THESIS 2569 · V4 FLAGSHIP ANDROID 2026 (9-OEM SYNTHESIS: M3E · ONE UI · HONOR · COLOROS · NOTHING)", 21.5, "#181A20", 900, latin_display=True)
    board.text(
        73, 84,
        "เวอร์ชัน 4 (Android-Native ไม่ทับ V1/V2/V3): OriginOS Atomic Card · Now Bar / HONOR Magic Capsule / Fluid Cloud · HONOR Large Folder · HarmonyOS Stack · Nothing Tick & Dots · Exam 6 โหมด · 4-Way Import",
        12.4, "#5E626E", 500,
    )

    for ry, rlabel in [
        (106, "ROW 1: ANDROID AUTH & ATOMIC HOME (One UI Reachability · Nothing 24-Tick · OriginOS Atomic Card · HarmonyOS Stack · Magic Capsule / Now Bar)"),
        (1026, "ROW 2: ONE UI GROUPED VOCAB, HONOR LARGE FOLDER DIRECT-LAUNCH & 4-WAY IMPORT (CSV/JSON Paste · Datamuse API · 1-Tap A1 Pack)"),
        (1946, "ROW 3: EXAM ARCADE HUB & DICTATION (Weakness Clinic · Speed Exam · 6 Modes · M3E Connected ButtonGroup · Wavy Audio Dictation)"),
        (2866, "ROW 4: MATCHING PAIRS (3 HEARTS), POS SENTENCE, SPEED EXAM RESULT & NOTHING DOT-MATRIX ANALYTICS"),
        (3786, "ROW 5: M3E ORGANIC BADGES (SCALLOP/CLOVER/COOKIE), NOW BAR SHOP, MONET CYBER PREVIEW & HONOR WARM PAPER / FAIRPHONE FOCUS SETTINGS"),
    ]:
        board.text(73, ry, rlabel, 12.6, "#C7321D", 800)

    screens = [
        ("01_login", "เข้าสู่ระบบ", "SCREEN 01", "V4 · Android", "M3E Clover", draw_01_login, True),
        ("02_register", "สมัครสมาชิก", "SCREEN 02", "V4 · UC-02", "2-Step Tonal", draw_02_register, True),
        ("03_verify_email", "ยืนยันอีเมล", "SCREEN 03", "V4 · UC-03", "Scallop Lexi", draw_03_verify_email, True),
        ("04_android_atomic_home", "Atomic Home", "SCREEN 04", "V4 · Android", "OriginOS+NowBar", draw_04_android_atomic_home, True),
        ("05_categories", "คลังหมวดหมู่", "SCREEN 05", "V4 · OneUI", "Segmented Stack", draw_05_categories, True),
        ("06_vocab_list", "รายการคำศัพท์", "SCREEN 06", "V4 · OneUI", "Bottom Search", draw_06_vocab_list, True),
        ("07_word_detail", "รายละเอียดคำ", "SCREEN 07", "V4 · Nothing", "20-Tick Gauge", draw_07_word_detail, True),
        ("08_4way_word_import", "นำเข้า 4 วิธี", "SCREEN 08", "V4 · CRUD", "CSV/JSON+A1", draw_08_4way_word_import, True),
        ("09_exam_arcade_hub", "Exam Arcade", "SCREEN 09", "V4 · 6 Modes", "Clinic + Speed", draw_09_exam_arcade_hub, True),
        ("10_flashcard_swipe", "Flashcard M3E", "SCREEN 10", "V4 · M3E", "ButtonGroup", draw_10_flashcard_swipe, True),
        ("11_quiz_wallpaper", "Meaning Quiz", "SCREEN 11", "V4 · Monet", "Sunset Tonal", draw_11_quiz_wallpaper, False),
        ("12_audio_dictation", "Audio Dictation", "SCREEN 12", "V4 · Wavy", "Dictation+ELSA", draw_12_audio_dictation, False),
        ("13_matching_pairs", "Matching Pairs", "SCREEN 13", "V4 · 3 Hearts", "EN↔TH Tiles", draw_13_matching_pairs, True),
        ("14_sentence_builder", "เรียงประโยค", "SCREEN 14", "V4 · POS", "Offline A1", draw_14_sentence_builder, True),
        ("15_score_speed_exam", "ผล Speed Exam", "SCREEN 15", "V4 · Ghost", "24-Tick Ring", draw_15_score_speed_exam, True),
        ("16_nothing_analytics", "Nothing Stats", "SCREEN 16", "V4 · Matrix", "28-Day Dots", draw_16_nothing_analytics, True),
        ("17_quests_m3e_badges", "ภารกิจ M3E", "SCREEN 17", "V4 · Shapes", "Scallop/Clover", draw_17_quests_m3e_badges, True),
        ("18_motivational_shop", "ร้านค้า NowBar", "SCREEN 18", "V4 · Shop", "Shield+Monet", draw_18_motivational_shop, True),
        ("19_wallpaper_preview", "พรีวิว Monet", "SCREEN 19", "V4 · Cyber", "Monet Seed", draw_19_wallpaper_preview, False),
        ("20_oneui_comfort_settings", "ตั้งค่า OneUI", "SCREEN 20", "V4 · OneUI", "Grouped Comfort", draw_20_oneui_comfort_settings, True),
    ]

    for idx, (sid, _, code, badge, pillar, fn, wash) in enumerate(screens):
        r, c = divmod(idx, 4)
        phone = PhoneAndroidV4(board, XS[c], YS[r], sid, code, badge, pillar, tonal_wash=wash)
        fn(phone)

    svg_path = OUT / "definitive-thesis-20-v4.svg"
    png_path = OUT / "definitive-thesis-20-v4.png"
    fc_path = OUT / "LexiQuest-Thesis-20-v4.figcraft"

    svg_text = board.to_svg()
    svg_path.write_text(svg_text, encoding="utf-8")

    res = subprocess.run([CLI, "convert", str(svg_path), str(fc_path)], capture_output=True, encoding="utf-8")
    if res.returncode != 0:
        with tempfile.TemporaryDirectory(prefix="lqv4-svg-fc-") as td:
            clean_svg = Path(td) / "clean.svg"
            clean_svg.write_text(normalize_svg_for_figcraft(svg_text), encoding="utf-8")
            res2 = subprocess.run([CLI, "convert", str(clean_svg), str(fc_path)], capture_output=True, encoding="utf-8")
            if res2.returncode != 0:
                raise RuntimeError(f"figcraft-cli convert failed:\n1) {res.stderr}\n2) {res2.stderr}")
    info = subprocess.run([CLI, "info", str(fc_path)], capture_output=True, encoding="utf-8").stdout

    render_svg_to_png_playwright(svg_path, png_path, board.width, board.height)
    slice_frames_and_boards(png_path, OUT, [s[0] for s in screens])
    proto_html = build_interactive_html(OUT, [(s[0], s[1]) for s in screens])

    print("=== V4 FLAGSHIP ANDROID 2026 BLUEPRINT SUCCESS ===")
    print(info.strip()[:1200])
    print(f"Master PNG: {png_path} ({png_path.stat().st_size:,} bytes)")
    print(f"Native FigCraft: {fc_path} ({fc_path.stat().st_size:,} bytes)")
    print(f"Interactive Prototype: {proto_html} ({proto_html.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
