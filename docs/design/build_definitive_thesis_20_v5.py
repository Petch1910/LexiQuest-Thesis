#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LexiQuest-Thesis 2569 · VERSION 5 ("Lumina Unified Signature · 6-Agent SE Edition")
Strictly non-destructive: outputs only *_v5 / *-v5 artifacts alongside V1, V2, V3, and V4.

Synthesized by 6 SE Specialist Sub-Agents (BA · PM · SA · Lead UX/UI Designer · Lead Flutter Motion Dev · QA):
  1) ONE Unified Flagship Template ("Lumina Daylight": #F6F7FB canvas, #FFFFFF crisp cards,
     #4F46E5 Lumina Indigo brand, #F59E0B Solar Amber streak/reward, #10B981 Emerald mastery,
     #F43F5E Coral Rose alert) across ALL base screens 01–18 and 20 — ZERO template mashups!
  2) Clean, Natural Auth Flow:
     - Screen 01 Login: Centered Lexi mascot + Email/Password + inline "ลืมรหัสผ่าน?" + clean "สร้างบัญชีใหม่"
       (NO "(2 ขั้นตอน)", NO black developer spec footer box!)
     - Screen 02 Register: Clean single-page registration
     - Screen 03 Auth & Password Recovery: Unified email verification & password reset flow (60s cooldown)
  3) High-Motivation Shop Economy (ARCS × SDT):
     - Full-System Theme Packs (palette + card-flip particles + soundscape + share frame),
     - Lexi Mascot Accessories (Scholar Glasses, Headphones, Graduation Cap),
     - Functional Boosters (Streak Freeze Shield, 2x Points Elixir 15 min, Hint/Heart Refill),
     - Mastery-Gated Prestige (requires Perfect-10 Stars ⭐) + immutable research score separation.
     - Screen 19 explicitly framed as "ตัวอย่างธีมจากร้านค้า" (Live Full-App Theme Preview).
  4) Strict Zero-Jargon QA Gate: 100% authentic Thai student copy inside all 20 phone screens
     (zero OS/engineering/research-spec leaks), >=10.5px font floor, >=44px key touch targets,
     identical floating capsule bottom navigation bar across 04, 05, 18, 20.
  5) Explicit Per-Screen Movement & Animation Choreography Strip below every screen (01–20)
     for Flutter Impeller 60/120fps implementation.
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

BOARD_H_V5 = 4940
YS_V5 = [150, 1110, 2070, 3030, 3990]


def init_v5_defs(b: EditorialBoard) -> None:
    b.defs.append("""
    <linearGradient id="v5_indigo" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#5B52F0"/>
        <stop offset="100%" stop-color="#3E36C9"/>
    </linearGradient>
    <linearGradient id="v5_indigo_deep" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#312E81"/>
        <stop offset="100%" stop-color="#1E1B4B"/>
    </linearGradient>
    <linearGradient id="v5_amber" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#FB923C"/>
        <stop offset="100%" stop-color="#F59E0B"/>
    </linearGradient>
    <linearGradient id="v5_emerald" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#14B8A6"/>
        <stop offset="100%" stop-color="#059669"/>
    </linearGradient>
    <linearGradient id="v5_daylight_top" x1="0%" y1="0%" x2="0%" y2="100%">
        <stop offset="0%" stop-color="#ECEFFA"/>
        <stop offset="60%" stop-color="#F3F5FB"/>
        <stop offset="100%" stop-color="#F6F7FB"/>
    </linearGradient>
    <linearGradient id="v5_acoustic" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#171E36"/>
        <stop offset="100%" stop-color="#0F1528"/>
    </linearGradient>
    <linearGradient id="v5_theme_midnight" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#111834"/>
        <stop offset="55%" stop-color="#272972"/>
        <stop offset="100%" stop-color="#0F766E"/>
    </linearGradient>
    <linearGradient id="v5_theme_sakura" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#FCE7F3"/>
        <stop offset="55%" stop-color="#F3E8FF"/>
        <stop offset="100%" stop-color="#E0E7FF"/>
    </linearGradient>
    <linearGradient id="v5_theme_matcha" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#ECFDF5"/>
        <stop offset="55%" stop-color="#D1FAE5"/>
        <stop offset="100%" stop-color="#FEF3C7"/>
    </linearGradient>
    <filter id="v5_card" x="-8%" y="-8%" width="116%" height="122%">
        <feDropShadow dx="0" dy="4" stdDeviation="8" flood-color="#111827" flood-opacity="0.05"/>
    </filter>
    <filter id="v5_cta" x="-10%" y="-15%" width="120%" height="145%">
        <feDropShadow dx="0" dy="6" stdDeviation="10" flood-color="#4F46E5" flood-opacity="0.22"/>
    </filter>
    <filter id="v5_nav" x="-8%" y="-22%" width="116%" height="156%">
        <feDropShadow dx="0" dy="8" stdDeviation="14" flood-color="#111827" flood-opacity="0.10"/>
    </filter>
    """)


def draw_lexi_v5(b: EditorialBoard, cx: float, cy: float, scale: float = 1.0,
                 mood: str = "happy", accessory: str = "none") -> None:
    """Lexi Spirit Owl with optional Shop Accessories (glasses, scholar_cap, headphones) & gentle motion aura."""
    b.group_open(transform=f"translate({cx} {cy}) scale({scale})")
    aura = {"happy": "#C7D2FE", "cheering": "#FDE68A", "encouraging": "#FBCFE8", "proud": "#A7F3D0"}.get(mood, "#C7D2FE")
    b.circle(0, 2, 32, aura, opacity=0.22)
    b.circle(0, 2, 26, aura, opacity=0.35)
    # Ears
    b.path("M-19 -12 L-15 -26 L-5 -18 Z", fill="#3730A3")
    b.path("M19 -12 L15 -26 L5 -18 Z", fill="#3730A3")
    # Body
    b.ellipse(0, 2, 22, 21, "url(#v5_indigo)")
    b.ellipse(-6, -8, 9, 5, "#FFFFFF", opacity=0.18, transform="rotate(-20 -6 -8)")
    b.ellipse(0, 11.5, 12.5, 9.2, "#EEF2FF", opacity=0.94)
    # Face mask
    b.ellipse(0, -2, 15.5, 9.8, "#FFFFFF", opacity=0.98)
    if mood == "cheering":
        b.path("M-9.5 -2 Q-5.5 -6.5 -1.8 -2", stroke="#111827", stroke_w=2.3)
        b.path("M1.8 -2 Q5.5 -6.5 9.5 -2", stroke="#111827", stroke_w=2.3)
    else:
        b.circle(-5.8, -2, 3.0, "#111827")
        b.circle(5.8, -2, 3.0, "#111827")
        b.circle(-4.7, -3.1, 1.1, "#FFFFFF")
        b.circle(6.9, -3.1, 1.1, "#FFFFFF")
    b.path("M-3.2 2.8 L0 7.2 L3.2 2.8 Z", fill="#F59E0B")
    b.ellipse(-11.5, 2, 3, 1.6, "#FB7185", opacity=0.52)
    b.ellipse(11.5, 2, 3, 1.6, "#FB7185", opacity=0.52)

    # Optional Shop Accessories (Real Motivation Reward!)
    if accessory == "glasses":
        b.circle(-5.8, -2, 5.2, "none", stroke="#F59E0B", stroke_w=1.8)
        b.circle(5.8, -2, 5.2, "none", stroke="#F59E0B", stroke_w=1.8)
        b.path("M-0.6 -2 L0.6 -2", stroke="#F59E0B", stroke_w=1.8)
    elif accessory == "scholar_cap":
        b.path("M0 -30 L17 -23 L0 -16 L-17 -23 Z", fill="#1E1B4B", stroke="#FBBF24", stroke_w=1.1)
        b.rect(-9, -20, 18, 5, "#312E81", 2)
        b.path("M14 -22 L17 -13", stroke="#FBBF24", stroke_w=1.6)
        b.circle(17, -12, 2.2, "#FBBF24")
    elif accessory == "headphones":
        b.path("M-21 -2 A21 21 0 0 1 21 -2", stroke="#10B981", stroke_w=3.2)
        b.rect(-25, -5, 6, 12, "#059669", 3)
        b.rect(19, -5, 6, 12, "#059669", 3)

    if mood in ("happy", "cheering", "proud"):
        b.path("M22 -20 L23.3 -15.5 L28 -14.2 L23.3 -12.9 L22 -8.4 L20.7 -12.9 L16 -14.2 L20.7 -15.5 Z", fill="#FBBF24")
    b.group_close()


def draw_tick_ring(b: EditorialBoard, cx: float, cy: float, r: float,
                   total: int, active: int, active_col: str, bg_col: str = "#DCE1EE",
                   tick_len: float = 7.0, stroke_w: float = 2.8) -> None:
    for i in range(total):
        ang = 2 * math.pi * i / total - math.pi / 2
        r1 = r - tick_len / 2
        r2 = r + tick_len / 2
        b.path(f"M{cx + r1*math.cos(ang):.1f} {cy + r1*math.sin(ang):.1f} L{cx + r2*math.cos(ang):.1f} {cy + r2*math.sin(ang):.1f}",
               stroke=active_col if i < active else bg_col, stroke_w=stroke_w)


def draw_wave_line(b: EditorialBoard, x: float, y: float, total_w: float, active_w: float,
                   col: str = "#4F46E5", track_col: str = "#DCE1EE") -> None:
    b.path(f"M{x + active_w + 5:.1f} {y} L{x + total_w:.1f} {y}", stroke=track_col, stroke_w=3.6)
    pts = []
    steps = max(14, int(active_w / 4))
    for i in range(steps + 1):
        px = x + active_w * i / steps
        py = y + 3.4 * math.sin(i * 0.85)
        pts.append((px, py))
    d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f} " + " ".join(f"L{px:.1f} {py:.1f}" for px, py in pts[1:])
    b.path(d, stroke=col, stroke_w=3.8)


def draw_heart(b: EditorialBoard, cx: float, cy: float, size: float, fill: str) -> None:
    s = size / 24.0
    b.group_open(transform=f"translate({cx} {cy}) scale({s})")
    b.path("M0 8.5 C-10 1 -11 -6 -5.5 -8.5 C-2 -10 0 -6.5 0 -5 C0 -6.5 2 -10 5.5 -8.5 C11 -6 10 1 0 8.5 Z", fill=fill)
    b.group_close()


def draw_medal_badge(b: EditorialBoard, cx: float, cy: float, r: float, fill: str,
                     ring_col: str, icon_kind: str, locked: bool = False) -> None:
    b.circle(cx, cy + 2, r, "#111827", opacity=0.10)
    b.circle(cx, cy, r, "#E2E7F2" if locked else fill, stroke=ring_col, stroke_w=2.0)
    b.circle(cx, cy, r * 0.78, "rgba(255,255,255,0.22)")
    draw_icon(b, icon_kind, cx, cy, r * 0.92, "#94A3B8" if locked else "#FFFFFF",
              "#CBD5E1" if locked else "rgba(255,255,255,0.85)")


class PhoneV5:
    """Unified LexiQuest Daylight Shell (Screens 01–18, 20) + Motion Spec Footer Outside Bezel."""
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
        # Unified Lumina Daylight Tokens
        self.canvas = "#F6F7FB"
        self.surface = "#FFFFFF"
        self.container = "#EEF1F8"
        self.border = "#E2E7F2"
        self.ink = "#111827"
        self.muted = "#64748B"
        self.brand = "#4F46E5"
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
        # Outside-Bezel Board Metadata Pills (NEVER inside the phone screen!)
        self.b.rect(self.x, self.y - 34, 86, 22, "#1E1B4B", 11)
        self.b.text(self.x + 43, self.y - 19, code, 9.8, "#FFFFFF", 800, anchor="middle", latin_display=True)
        self.b.rect(self.x + 92, self.y - 34, 142, 22, "#EEF2FF", 11)
        self.b.text(self.x + 163, self.y - 19, title_tag, 9.8, "#3E36C9", 800, anchor="middle")
        self.b.rect(self.x + 240, self.y - 34, 153, 22, "#FEF3C7", 11)
        self.b.text(self.x + 316.5, self.y - 19, f"✦ {motion_tag}", 9.2, "#B45309", 800, anchor="middle")

        # Sleek Phone Frame
        self.b.rect(self.x - 4, self.y - 4, self.w + 8, self.h + 8, "#CBD2E1", 44, filter_id="phone_elev")
        self.b.rect(self.x, self.y, self.w, self.h, self.canvas, 40, stroke="#B8C1D6", stroke_w=1.8)

        # Unified Soft Top Halo on ALL Daylight Screens (01–18, 20)
        if not is_theme_preview:
            self.b.clip_open(f"v5w_{self.sid}", self.x + 1, self.y + 1, self.w - 2, self.h - 2, 39)
            self.b.rect(self.x, self.y, self.w, 210, "url(#v5_daylight_top)")
            self.b.circle(self.x + 345, self.y + 52, 110, "#4F46E5", opacity=0.05)
            self.b.clip_close()

        # Outside-Bezel Per-Screen Movement & Animation Choreography Spec Strip
        self.b.rect(self.x, self.y + self.h + 10, self.w, 26, "#FFFFFF", 13, stroke="#E2E7F2", stroke_w=1.0)
        self.b.text(self.x + 12, self.y + self.h + 27, f"Motion: {motion_footer}", 9.2, "#475569", 700, latin_display=True)

    def card(self, x: float, y: float, w: float, h: float, r: float = 24,
             fill: str | None = None, stroke: str | None = None, stroke_w: float = 1.0,
             shadow: bool = True) -> None:
        self.b.rect(
            x, y, w, h,
            fill or self.surface,
            r,
            stroke=stroke if stroke is not None else self.border,
            stroke_w=stroke_w,
            filter_id="v5_card" if shadow else None,
        )

    def draw_status_bar(self, dark_text: bool = True) -> None:
        fg = self.ink if dark_text else "#FFFFFF"
        self.b.text(self.x + 36, self.y + 24, "09:41", 12.6, fg, 700, anchor="middle", latin_display=True)
        # Clean punch-hole camera
        self.b.circle(self.x + 196.5, self.y + 21, 6.8, "#0F172A")
        self.b.circle(self.x + 198.2, self.y + 19.6, 1.8, "#334155")
        self.b.text(self.x + 306, self.y + 24, "5G", 10.2, fg, 800, anchor="middle", latin_display=True)
        for i in range(4):
            bh = 4 + i * 2.4
            self.b.rect(self.x + 322 + i * 3.8, self.y + 25 - bh, 2.4, bh, fg, 1)
        self.b.rect(self.x + 344, self.y + 15, 22, 11, "none", 3, stroke=fg, stroke_w=1.4)
        self.b.rect(self.x + 346, self.y + 17, 16, 7, fg, 1.4)
        self.b.rect(self.x + 366, self.y + 18.5, 2, 4, fg, 1)
        # Bottom gesture indicator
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

    def primary_btn(self, x: float, y: float, w: float, h: float, label: str,
                    fill: str = "url(#v5_indigo)", fg: str = "#FFFFFF", r: float = 20) -> None:
        self.b.rect(x, y, w, h, fill, r, filter_id="v5_cta" if "indigo" in fill else "v5_card")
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
            # Crisp Custom Duotone Vector Nav Icons (Zero External Font Dependency!)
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
# ROW 1: NATURAL AUTH & RECOVERY (01–03) + UNIFIED DAILY HOME (04)
# ==============================================================================

def draw_01_login(p: PhoneV5) -> None:
    """Clean, natural flagship Login: Centered Lexi + Email/Password + Forgot Password + Create Account (zero dev footer!)."""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()

    # Centered Brand Lockup + Living Lexi Mascot
    b.circle(x + 196.5, y + 148, 52, p.brand_tint)
    draw_lexi_v5(b, x + 196.5, y + 148, scale=1.22, mood="happy")
    b.text(x + 196.5, y + 232, "LexiQuest", 30, p.ink, 900, anchor="middle", letter_spacing=-0.5, latin_display=True)
    b.text(x + 196.5, y + 258, "ฝึกและจดจำคำศัพท์ภาษาอังกฤษอย่างมีแรงจูงใจ", 12.2, p.muted, 500, anchor="middle")

    # Clean Daylight Form Card
    p.card(x + 20, y + 286, 353, 336, 26)
    b.text(x + 40, y + 322, "เข้าสู่ระบบ", 18, p.ink, 900)
    b.text(x + 40, y + 344, "ยินดีต้อนรับกลับมา! พร้อมเก็บสตรีควันนี้หรือยัง", 11.8, p.muted, 500)

    b.text(x + 40, y + 378, "อีเมลผู้ใช้งาน", 12, p.ink, 700)
    b.rect(x + 38, y + 388, 317, 48, p.container, 16, stroke=p.brand, stroke_w=1.4)
    b.text(x + 54, y + 417, "natapong@kmutnb.ac.th", 13.2, p.ink, 600, latin_display=True)

    b.text(x + 40, y + 460, "รหัสผ่าน", 12, p.ink, 700)
    b.rect(x + 38, y + 470, 317, 48, p.container, 16)
    b.text(x + 54, y + 500, "••••••••••••", 14.5, p.ink, 700)
    draw_icon(b, "eye", x + 332, y + 494, 16, p.muted, "#CBD5E1")

    # Forgot Password — Right-Aligned Directly Under Password!
    b.text(x + 353, y + 540, "ลืมรหัสผ่าน?", 12.4, p.brand, 800, anchor="end")

    # Primary CTA
    p.primary_btn(x + 38, y + 558, 317, 50, "เข้าสู่ระบบ", r=18)

    # Subtle Divider + Clean Secondary Create Account Path (NO "(2 ขั้นตอน)", NO Dev Spec Box!)
    b.path(f"M{x+36} {y+656} L{x+164} {y+656}", stroke=p.border, stroke_w=1.2)
    b.text(x + 196.5, y + 660, "หรือ", 11.6, p.muted, 600, anchor="middle")
    b.path(f"M{x+229} {y+656} L{x+357} {y+656}", stroke=p.border, stroke_w=1.2)

    p.card(x + 20, y + 680, 353, 50, 18, fill=p.surface, stroke=p.brand, stroke_w=1.3, shadow=False)
    b.text(x + 196.5, y + 710, "สร้างบัญชีใหม่", 13.8, p.brand, 800, anchor="middle")

    # Quiet, natural consumer footer note
    b.text(x + 196.5, y + 772, "ยังไม่ได้รับอีเมลยืนยัน? ตรวจสอบสถานะบัญชี", 11.6, p.muted, 600, anchor="middle")
    b.text(x + 196.5, y + 802, "ข้อมูลความก้าวหน้าและคลังคำศัพท์ซิงก์อัตโนมัติ", 10.8, "#94A3B8", 500, anchor="middle")


def draw_02_register(p: PhoneV5) -> None:
    """Natural 1-Page Sign Up in Unified Daylight Template."""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("สร้างบัญชีใหม่")

    b.text(x + 24, y + 132, "เริ่มต้นเส้นทางคำศัพท์ของคุณ", 21, p.ink, 900)
    b.text(x + 24, y + 156, "สมัครง่ายในหน้าเดียว พร้อมชุดคำพื้นฐานเริ่มเรียนทันที", 12, p.muted, 500)

    p.card(x + 20, y + 178, 353, 392, 26)
    fields = [
        ("ชื่อเล่นที่แสดงในแอป", "ณฐพงษ์", False),
        ("อีเมลผู้ใช้งาน", "natapong@kmutnb.ac.th", True),
        ("รหัสผ่าน (อย่างน้อย 6 ตัวอักษร)", "••••••••••••", False),
        ("ยืนยันรหัสผ่านอีกครั้ง", "••••••••••••", False),
    ]
    fy = y + 200
    for idx, (lbl, val, is_lat) in enumerate(fields):
        b.text(x + 40, fy + 10, lbl, 12, p.ink, 700)
        b.rect(x + 38, fy + 20, 317, 46, p.container, 15, stroke=p.brand if idx == 1 else "none", stroke_w=1.3)
        b.text(x + 54, fy + 48, val, 13, p.ink, 600, latin_display=is_lat)
        fy += 82

    b.rect(x + 38, y + 528, 317, 28, p.emerald_tint, 12)
    b.text(x + 196.5, y + 546, "✓ ส่งลิงก์ยืนยันอีเมลอัตโนมัติเพื่อความปลอดภัย", 11, p.emerald_dark, 700, anchor="middle")

    p.primary_btn(x + 20, y + 592, 353, 52, "สมัครสมาชิกและรับลิงก์ยืนยัน", r=18)

    p.card(x + 20, y + 662, 353, 48, 18, fill=p.surface, shadow=False)
    b.text(x + 196.5, y + 691, "มีบัญชีอยู่แล้ว? กลับเข้าสู่ระบบ", 13, p.ink, 700, anchor="middle")

    # Friendly Lexi Welcome Strip
    p.card(x + 20, y + 730, 353, 74, 22, fill=p.brand_tint, stroke="none", shadow=False)
    draw_lexi_v5(b, x + 64, y + 767, scale=0.72, mood="happy")
    b.text(x + 104, y + 762, "สวัสดี! เราชื่อ Lexi", 13.4, p.ink, 900)
    b.text(x + 104, y + 782, "พร้อมช่วยจำศัพท์และรักษาสตรีคไปด้วยกันทุกวัน", 11.2, p.muted, 500)


def draw_03_auth_recovery(p: PhoneV5) -> None:
    """Unified Email Verification & Password Recovery (Handles both Register Verify & Forgot Password!)."""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("ยืนยันตัวตนและกู้รหัสผ่าน")

    # Mode Switch Pill (Verify Email / Forgot Password)
    b.rect(x + 20, y + 106, 353, 44, p.container, 22)
    b.rect(x + 24, y + 110, 172, 36, p.surface, 18, filter_id="v5_card")
    b.text(x + 110, y + 133, "กู้รหัสผ่าน", 12.2, p.brand, 800, anchor="middle")
    b.text(x + 284, y + 133, "ยืนยันอีเมลใหม่", 12.2, p.muted, 700, anchor="middle")

    # Main Status Card
    p.card(x + 20, y + 168, 353, 344, 28)
    b.circle(x + 196.5, y + 236, 44, p.brand_tint)
    draw_lexi_v5(b, x + 196.5, y + 236, scale=1.02, mood="cheering")

    b.rect(x + 124, y + 292, 145, 28, p.emerald_tint, 14)
    b.text(x + 196.5, y + 310, "✓ ส่งลิงก์เรียบร้อยแล้ว", 11.2, p.emerald_dark, 800, anchor="middle")

    b.text(x + 196.5, y + 350, "ตรวจสอบกล่องจดหมายของคุณ", 18.5, p.ink, 900, anchor="middle")
    b.text(x + 196.5, y + 375, "natapong@kmutnb.ac.th", 13.4, p.brand, 800, anchor="middle", latin_display=True)
    b.text(x + 196.5, y + 402, "แตะลิงก์ในอีเมลเพื่อตั้งรหัสผ่านใหม่หรือยืนยันบัญชี", 11.6, p.muted, 500, anchor="middle")
    b.text(x + 196.5, y + 422, "(หากไม่พบ กรุณาตรวจสอบในโฟลเดอร์อีเมลขยะ)", 11, "#94A3B8", 500, anchor="middle")

    # Live Cooldown Pill
    b.rect(x + 42, y + 444, 309, 48, p.amber_tint, 16)
    b.text(x + 196.5, y + 466, "สถานะ: รอกดลิงก์จากอีเมล", 12, p.amber_dark, 800, anchor="middle")
    b.text(x + 196.5, y + 483, "ส่งลิงก์ซ้ำอีกครั้งได้ใน 00:45 วินาที", 10.8, p.amber_dark, 600, anchor="middle")

    p.primary_btn(x + 20, y + 536, 353, 52, "ยืนยันเรียบร้อยแล้ว — เข้าสู่หน้าหลัก", "url(#v5_emerald)", r=18)

    p.card(x + 20, y + 604, 353, 48, 18, fill=p.surface, shadow=False)
    b.text(x + 196.5, y + 633, "แก้ไขอีเมลที่กรอก", 13, p.ink, 700, anchor="middle")

    b.text(x + 196.5, y + 684, "กลับสู่หน้าเข้าสู่ระบบ", 12.6, p.brand, 800, anchor="middle")


def draw_04_unified_home(p: PhoneV5) -> None:
    """Unified Daily Home: Living Lexi + 24-Tick Goal Ring + Interactive Daily Word Card + Swipeable Memory Stack + Exam Hub + Golden Time Capsule."""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()

    # Hero Greeting + Equipped Lexi (wearing unlocked Scholar Glasses!) + 24-Tick Goal Ring
    draw_lexi_v5(b, x + 46, y + 84, scale=0.66, mood="happy", accessory="glasses")
    b.text(x + 84, y + 76, "สวัสดี, ณฐพงษ์", 21, p.ink, 900)
    b.text(x + 84, y + 99, "Lv.4 นักสำรวจคำ  ·  สตรีค 5 วัน  ·  53 แต้ม", 11.4, p.muted, 600)

    draw_tick_ring(b, x + 336, y + 84, 32, 24, 17, p.brand, "#DCE1EE", tick_len=7, stroke_w=2.8)
    b.text(x + 336, y + 86, "14/20", 12.2, p.ink, 900, anchor="middle", latin_display=True)
    b.text(x + 336, y + 100, "วันนี้", 10.5, p.muted, 700, anchor="middle")

    # INTERACTIVE DAILY WORD CARD (Play audio, flip, grade right from Home!)
    p.card(x + 16, y + 132, 361, 198, 24)
    b.rect(x + 32, y + 148, 122, 24, p.brand_tint, 12)
    b.text(x + 93, y + 164, "คำศัพท์วันนี้ · 1/7", 10.8, p.brand, 800, anchor="middle")
    b.rect(x + 298, y + 148, 62, 24, p.container, 12)
    b.text(x + 329, y + 164, "คำนาม", 10.8, p.ink, 700, anchor="middle")

    b.text(x + 32, y + 210, "airport", 31, p.ink, 900, letter_spacing=-0.5, latin_display=True)
    b.text(x + 32, y + 233, "/ˈeə.pɔːt/  ·  สนามบิน", 12.6, p.muted, 600)

    # Inline Audio Pill inside card
    b.rect(x + 248, y + 184, 112, 44, p.brand_tint, 22)
    draw_icon(b, "speaker", x + 272, y + 206, 16, p.brand, "#818CF8")
    for bi, bh in enumerate([6, 15, 10, 18, 12, 8]):
        b.rect(x + 292 + bi * 9, y + 206 - bh / 2, 4, bh, p.brand if bi < 4 else "#C7D2FE", 2)

    b.text(x + 32, y + 260, "“ We arrive at the airport at 8 AM. ”", 11.8, p.ink, 600, latin_display=True)

    # 3 Clean Touch-Safe Quick Actions (>=44px!)
    b.rect(x + 30, y + 274, 108, 44, p.rose_tint, 15)
    b.text(x + 84, y + 301, "↺ ทวนใหม่", 12, p.rose_dark, 800, anchor="middle")
    b.rect(x + 146, y + 274, 94, 44, p.container, 15)
    b.text(x + 193, y + 301, "พลิกคำ", 12, p.ink, 800, anchor="middle")
    b.rect(x + 248, y + 274, 114, 44, "url(#v5_emerald)", 15)
    b.text(x + 305, y + 301, "✓ จำได้แล้ว", 12, "#FFFFFF", 800, anchor="middle")

    # 2×2 BENTO ROW: Swipeable Memory Stack (Left) + Exam Arcade Trigger (Right)
    b.rect(x + 28, y + 340, 150, 14, "#E2E7F2", 10)  # Subtle stacked rear card cue
    p.card(x + 16, y + 346, 174, 176, 24)
    b.text(x + 30, y + 372, "ระดับความจำ", 13.2, p.ink, 900)
    b.text(x + 30, y + 390, "จำแม่น 68% · ปัดสลับ", 10.6, p.muted, 600)
    bx = x + 31
    for lbl, bh, col in [("1", 20, "#CBD5E1"), ("2", 30, p.rose), ("3", 44, p.amber),
                         ("4", 64, "url(#v5_indigo)"), ("5", 52, "url(#v5_emerald)")]:
        b.rect(bx, y + 474 - bh, 22, bh, col, 7)
        b.text(bx + 11, y + 490, lbl, 10.6, p.muted, 700, anchor="middle", latin_display=True)
        bx += 30
    b.rect(x + 83, y + 506, 14, 5, p.brand, 2.5)
    b.circle(x + 104, y + 508.5, 2.5, "#CBD5E1")
    b.circle(x + 114, y + 508.5, 2.5, "#CBD5E1")

    # Right 2×2: Exam & Practice Hub Card
    p.card(x + 203, y + 346, 174, 176, 24, fill=p.brand_tint, stroke="#D4DAFC")
    b.circle(x + 237, y + 382, 20, p.brand)
    draw_icon(b, "target", x + 237, y + 382, 18, "#FFFFFF", "#C7D2FE")
    b.text(x + 219, y + 428, "คลังแบบฝึกหัด", 14.5, "#1E1B4B", 900)
    b.text(x + 219, y + 448, "6 โหมด · จับคู่ · สะกด", 11, "#4338CA", 600)
    b.text(x + 219, y + 467, "ซ่อมคำผิด 5 คำ", 11, p.rose_dark, 800)
    b.rect(x + 219, y + 478, 142, 34, "url(#v5_indigo)", 17)
    b.text(x + 290, y + 500, "เลือกโหมดฝึก →", 11.4, "#FFFFFF", 800, anchor="middle")

    # Quick Action Strip: Daily Quests + 4-Way Word Import
    p.card(x + 16, y + 536, 174, 62, 20)
    b.circle(x + 44, y + 567, 17, p.amber_tint)
    draw_icon(b, "trophy", x + 44, y + 567, 17, p.amber_dark, "#FDE68A")
    b.text(x + 68, y + 563, "ภารกิจ 2/3", 12.6, p.ink, 800)
    b.text(x + 68, y + 581, "รับเพิ่ม +25 แต้ม", 10.6, p.muted, 600)

    p.card(x + 203, y + 536, 174, 62, 20)
    b.circle(x + 231, y + 567, 17, p.emerald_tint)
    draw_icon(b, "book", x + 231, y + 567, 16, p.emerald_dark, "#6EE7B7")
    b.text(x + 255, y + 563, "เพิ่มคำ 4 วิธี", 12.6, p.ink, 800)
    b.text(x + 255, y + 581, "CSV · คลัง A1", 10.6, p.muted, 600)

    # Primary Start Review CTA
    p.primary_btn(x + 16, y + 612, 361, 52, "เริ่มทบทวนอัจฉริยะ 5 นาที  →", r=22)

    # Live Golden Time Reminder Capsule (Bottom Thumb Zone!)
    p.card(x + 16, y + 678, 361, 68, 24, fill=p.amber_tint, stroke="#FDE68A")
    b.circle(x + 48, y + 712, 18, "#FFFFFF")
    draw_icon(b, "clock", x + 48, y + 712, 17, p.amber_dark, "#FCD34D")
    b.text(x + 76, y + 708, "ช่วงเวลาทอง · ทบทวนด่วน 7 คำ", 12.6, "#78350F", 900)
    b.text(x + 76, y + 727, "ทบทวนก่อนลืม ใช้เวลา ~2 นาที", 10.8, "#92400E", 600)
    b.rect(x + 294, y + 692, 70, 40, "url(#v5_amber)", 20)
    b.text(x + 329, y + 717, "ทวนเลย", 11.4, "#FFFFFF", 800, anchor="middle")

    p.draw_bottom_nav(active_tab=0)


# ==============================================================================
# ROW 2: VOCABULARY LIBRARY, DIRECT-LAUNCH DECKS & 4-WAY IMPORT (05–08)
# ==============================================================================

def draw_05_categories(p: PhoneV5) -> None:
    """Unified Categories with Direct-Launch Quick Pills + Bottom Thumb Search."""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    b.text(x + 20, y + 76, "คลังหมวดหมู่คำศัพท์", 22, p.ink, 900)
    b.rect(x + 278, y + 52, 99, 38, "url(#v5_indigo)", 19)
    b.text(x + 327.5, y + 76, "+ เพิ่มหมวด", 11.6, "#FFFFFF", 800, anchor="middle")

    cx = x + 16
    for lbl, sel in [("ทั้งหมด (6)", True), ("กำลังเรียน (3)", False), ("สร้างเอง (1)", False)]:
        cw = len(lbl) * 7.6 + 26
        b.rect(cx, y + 102, cw, 34, p.brand if sel else p.surface, 17, stroke="none" if sel else p.border)
        b.text(cx + cw / 2, y + 123.5, lbl, 11.2, "#FFFFFF" if sel else p.ink, 700, anchor="middle")
        cx += cw + 8

    decks = [
        ("การท่องเที่ยว (Travel)", "สนามบิน โรงแรม · พื้นฐาน A1", "plane", p.brand_tint, p.brand, "#818CF8", 9, 12, True),
        ("อาหารและเครื่องดื่ม (Food)", "เมนูอาหาร รสชาติ การสั่งอาหาร", "food", p.amber_tint, p.amber_dark, "#FBBF24", 6, 10, False),
        ("สัตว์โลก (Animals)", "สัตว์เลี้ยงและสัตว์ป่าน่ารู้", "paw", p.emerald_tint, p.emerald_dark, "#34D399", 4, 10, False),
        ("ศัพท์ไอทีของฉัน", "หมวดคำศัพท์ที่สร้างเอง", "code", "#F3E8FF", "#6D28D9", "#C4B5FD", 2, 6, False),
    ]
    dy = y + 150
    for title, desc, ico, ibg, ifg, isec, done, total, show_quick in decks:
        h_card = 148 if show_quick else 120
        p.card(x + 16, dy, 361, h_card, 22)
        b.rect(x + 30, dy + 16, 48, 48, ibg, 16)
        draw_icon(b, ico, x + 54, dy + 40, 22, ifg, isec)

        b.text(x + 92, dy + 36, title, 14.4, p.ink, 900)
        b.text(x + 92, dy + 56, desc, 11.2, p.muted, 500)

        if show_quick:
            # Direct-launch 1-tap sub-mode buttons inside hero folder!
            b.rect(x + 92, dy + 66, 86, 28, p.rose_tint, 14)
            b.text(x + 135, dy + 84.5, "ทวนด่วน 4", 10.6, p.rose_dark, 800, anchor="middle")
            b.rect(x + 184, dy + 66, 84, 28, p.brand_tint, 14)
            b.text(x + 226, dy + 84.5, "ฟัง-สะกด", 10.6, p.brand, 800, anchor="middle")
            b.rect(x + 274, dy + 66, 86, 28, p.emerald_tint, 14)
            b.text(x + 317, dy + 84.5, "เปิดดูคำ", 10.6, p.emerald_dark, 800, anchor="middle")

        bar_y = dy + h_card - 38
        tx = x + 30
        for ti in range(5):
            b.rect(tx, bar_y, 28, 7, ifg if ti < 3 else p.container, 3.5)
            tx += 32
        b.text(x + 30, bar_y + 24, f"จำแม่น {done}/{total} คำ", 10.8, p.muted, 700)

        b.rect(x + 278, bar_y - 6, 84, 34, p.container, 17)
        b.text(x + 320, bar_y + 15.5, "เปิดหมวด →", 10.8, p.ink, 800, anchor="middle")
        dy += h_card + 10

    # Bottom Thumb-Zone Search Input
    p.card(x + 16, y + 706, 361, 48, 24, fill=p.surface, shadow=False)
    draw_icon(b, "search", x + 42, y + 730, 16, p.muted, "#94A3B8")
    b.text(x + 62, y + 735, "ค้นหาหมวดหมู่คำศัพท์...", 12, p.muted, 500)

    p.draw_bottom_nav(active_tab=1)


def draw_06_vocab_list(p: PhoneV5) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("การท่องเที่ยว (12 คำ)", "เริ่มฝึก →", p.brand_tint, p.brand)

    b.rect(x + 16, y + 106, 174, 44, "url(#v5_indigo)", 22)
    b.text(x + 103, y + 133, "+ เพิ่มคำ 4 วิธี", 12.2, "#FFFFFF", 800, anchor="middle")
    p.card(x + 203, y + 106, 174, 44, 22, fill=p.surface, stroke=p.brand, stroke_w=1.2, shadow=False)
    b.text(x + 290, y + 133, "โหลดชุดคำ A1", 12.2, p.brand, 800, anchor="middle")

    wy = y + 166
    for en, ipa, th, pos, lv, due, is_due in [
        ("airport", "/ˈeə.pɔːt/", "สนามบิน", "คำนาม", 4, "ทวนอีก 6 วัน", False),
        ("platform", "/ˈplæt.fɔːm/", "ชานชาลา", "คำนาม", 3, "ทวนอีก 2 วัน", False),
        ("ticket", "/ˈtɪk.ɪt/", "ตั๋วโดยสาร", "คำนาม", 5, "จำได้แม่นยำ", False),
        ("travel", "/ˈtræv.əl/", "เดินทาง", "คำกริยา", 2, "ถึงรอบทบทวนวันนี้", True),
        ("luggage", "/ˈlʌɡ.ɪdʒ/", "กระเป๋าเดินทาง", "คำนาม", 1, "คำศัพท์ใหม่", False),
    ]:
        pfg = p.emerald_dark if pos == "คำกริยา" else p.brand
        pbg = p.emerald_tint if pos == "คำกริยา" else p.brand_tint
        p.card(x + 16, wy, 361, 108, 20)
        b.text(x + 32, wy + 32, en, 17.5, p.ink, 900, latin_display=True)
        b.rect(x + 120, wy + 15, 58, 22, pbg, 11)
        b.text(x + 149, wy + 30, pos, 10.6, pfg, 800, anchor="middle")

        for di in range(5):
            b.rect(x + 188 + di * 11, wy + 22, 7, 10, pfg if di < lv else p.container, 2.5)
        b.text(x + 32, wy + 58, f"{th}  ·  {ipa}", 12.4, p.ink, 600)
        b.text(x + 32, wy + 84, f"● {due}", 11, p.rose_dark if is_due else p.muted, 700)

        # Clean >=44px audio + detail action triggers
        b.circle(x + 286, wy + 54, 22, p.brand_tint)
        draw_icon(b, "speaker", x + 286, wy + 54, 17, p.brand, "#818CF8")
        b.circle(x + 340, wy + 54, 22, p.container)
        draw_icon(b, "edit", x + 340, wy + 54, 15, p.ink, "#94A3B8")
        wy += 116

    p.card(x + 16, y + 758, 361, 48, 24, fill=p.surface, shadow=False)
    draw_icon(b, "search", x + 42, y + 782, 16, p.muted, "#94A3B8")
    b.text(x + 62, y + 787, "ค้นหาคำศัพท์ภาษาอังกฤษ หรือภาษาไทย...", 12, p.muted, 500)


def draw_07_word_detail(p: PhoneV5) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("รายละเอียดคำศัพท์", "ระดับ 4/5", p.emerald_tint, p.emerald_dark)

    # Hero Word Card (Unified Lumina Indigo Deep Gradient!)
    b.rect(x + 16, y + 108, 361, 188, "url(#v5_indigo_deep)", 26, filter_id="v5_cta")
    b.rect(x + 34, y + 124, 64, 24, "rgba(255,255,255,0.16)", 12)
    b.text(x + 66, y + 140, "คำนาม", 10.8, "#FFFFFF", 800, anchor="middle")
    b.rect(x + 278, y + 124, 82, 24, "rgba(251,191,36,0.22)", 12)
    b.text(x + 319, y + 140, "พื้นฐาน A1", 10.6, "#FDE68A", 800, anchor="middle")
    b.text(x + 196.5, y + 194, "air · port", 38, "#FFFFFF", 900, anchor="middle", latin_display=True)
    b.text(x + 196.5, y + 221, "/ˈeə.pɔːt/  ·  สนามบิน", 14, "#E0E7FF", 700, anchor="middle")
    for bx_s, lbl in [(x + 76, "เสียง US"), (x + 206, "เสียง UK")]:
        b.rect(bx_s, y + 238, 112, 42, "rgba(255,255,255,0.16)", 21)
        draw_icon(b, "speaker", bx_s + 26, y + 259, 15, "#FFFFFF", "#A5B4FC")
        b.text(bx_s + 66, y + 264, lbl, 12, "#FFFFFF", 800, anchor="middle")

    # Memory Strength Bar (Natural Thai copy — zero jargon!)
    p.card(x + 16, y + 310, 361, 114, 24)
    b.text(x + 34, y + 338, "ระดับความแม่นยำของคำนี้", 13, p.ink, 800)
    b.rect(x + 262, y + 321, 98, 26, p.emerald_tint, 13)
    b.text(x + 311, y + 338, "ทวนอีก 6 วัน", 10.8, p.emerald_dark, 800, anchor="middle")
    for i in range(20):
        b.rect(x + 34 + i * 16.4, y + 358, 11, 22, p.emerald if i < 16 else p.container, 3.5)
    b.text(x + 34, y + 406, "ตอบถูกต่อเนื่อง 4 ครั้ง  ·  อัตราจำได้ 94%", 11.2, p.muted, 700)

    # Related Word Family
    p.card(x + 16, y + 438, 361, 92, 24)
    b.text(x + 34, y + 465, "ตระกูลคำศัพท์และรูปผันที่เกี่ยวข้อง", 12.6, p.ink, 800)
    lx = x + 34
    for wlbl, wbg, wfg in [("airport (n)", p.brand_tint, p.brand), ("airports (pl)", "#F3E8FF", "#6D28D9"), ("airline (n)", p.emerald_tint, p.emerald_dark)]:
        b.rect(lx, y + 478, 102, 36, wbg, 14)
        b.text(lx + 51, y + 501, wlbl, 11.2, wfg, 800, anchor="middle", latin_display=True)
        lx += 111

    # Context Example Sentence
    p.card(x + 16, y + 544, 361, 106, 24, fill=p.amber_tint, stroke="#FDE68A")
    draw_icon(b, "bulb", x + 42, y + 568, 16, p.amber_dark, "#FDE68A")
    b.text(x + 60, y + 573, "ประโยคตัวอย่างการใช้งานจริง", 12.2, p.amber_dark, 800)
    b.text(x + 34, y + 603, "We arrive at the airport at 8 AM.", 14.4, p.ink, 800, latin_display=True)
    b.text(x + 34, y + 628, "พวกเราถึงสนามบินเวลา 8 โมงเช้า", 12, "#78350F", 600)

    # Longdo Dict Link
    p.card(x + 16, y + 664, 361, 52, 20, fill=p.surface)
    draw_icon(b, "book", x + 42, y + 690, 17, p.brand, "#818CF8")
    b.text(x + 62, y + 695, "เปิดดูความหมายเพิ่มเติมใน Longdo Dict", 12.2, p.ink, 800)
    b.text(x + 354, y + 695, "↗", 16, p.brand, 800, anchor="middle")

    p.primary_btn(x + 16, y + 732, 361, 52, "ฝึกคำศัพท์นี้ทันที  →", r=22)


def draw_08_4way_import(p: PhoneV5) -> None:
    """4-Way Word Import (Manual · CSV/JSON · Auto Fetch 1-50 · 1-Tap A1 Pack) in Clean Thai Copy."""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("เพิ่มคำศัพท์ (4 วิธี)", "Travel", p.brand_tint, p.brand)

    # 4 Mode Tabs (all >=44px tall!)
    tabs = [("พิมพ์เอง", False, 82), ("CSV / JSON", True, 96), ("ดึงคำ 1-50", False, 86), ("ชุด A1", False, 82)]
    tx = x + 16
    for lbl, act, tw in tabs:
        b.rect(tx, y + 106, tw, 44, "url(#v5_indigo)" if act else p.surface, 16,
               stroke="none" if act else p.border)
        b.text(tx + tw / 2, y + 132.5, lbl, 11.2, "#FFFFFF" if act else p.ink, 800, anchor="middle")
        tx += tw + 5

    # Paste Editor Card
    p.card(x + 16, y + 164, 361, 166, 24)
    b.text(x + 32, y + 190, "วางรายการคำศัพท์จากชีทหรือไฟล์ CSV / JSON", 12.6, p.ink, 800)
    b.rect(x + 30, y + 202, 333, 84, "#171E36", 16)
    b.text(x + 44, y + 225, "airport, สนามบิน, We arrive at the airport.", 10.6, "#A7F3D0", 600, latin_display=True)
    b.text(x + 44, y + 246, "passport, หนังสือเดินทาง, Show your passport.", 10.6, "#A7F3D0", 600, latin_display=True)
    b.text(x + 44, y + 267, "luggage, กระเป๋าเดินทาง, Heavy luggage.", 10.6, "#A7F3D0", 600, latin_display=True)
    b.text(x + 32, y + 312, "✓ พบ 3 คำพร้อมนำเข้า · ไม่มีคำซ้ำในหมวดนี้", 11.2, p.emerald_dark, 800)

    # Preview List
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

    p.primary_btn(x + 16, y + 562, 361, 50, "บันทึก 3 คำลงหมวดการท่องเที่ยว  ✓", r=20)

    # 1-Tap A1 Preset Pack Card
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
# ROW 3: EXAM ARCADE HUB (09), FLASHCARD (10), UNIFIED QUIZ (11) & DICTATION (12)
# ==============================================================================

def draw_09_exam_hub(p: PhoneV5) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("คลังแบบฝึกและทดสอบ", "6 โหมด", p.brand_tint, p.brand)

    # Featured 2 Cards: Weakness Clinic + Speed Exam
    p.card(x + 16, y + 108, 174, 138, 24, fill=p.rose_tint, stroke="#FECDD3")
    b.circle(x + 48, y + 140, 18, p.rose)
    draw_icon(b, "flame", x + 48, y + 140, 16, "#FFFFFF", "#FEF08A")
    b.text(x + 30, y + 184, "คลินิกซ่อมคำผิด", 14, p.rose_dark, 900)
    b.text(x + 30, y + 204, "คัดเฉพาะ 5 คำที่ผิดบ่อย", 11, "#9F1239", 600)
    b.text(x + 30, y + 228, "เข้าซ่อมคำ →", 11.4, p.rose_dark, 800)

    b.rect(x + 203, y + 108, 174, 138, "url(#v5_indigo_deep)", 24, filter_id="v5_cta")
    b.circle(x + 235, y + 140, 18, "rgba(255,255,255,0.16)")
    draw_icon(b, "clock", x + 235, y + 140, 16, "#FFFFFF", "#A5B4FC")
    b.text(x + 217, y + 184, "สอบจับเวลา", 14, "#FFFFFF", 900)
    b.text(x + 217, y + 204, "ท้าทายสถิติเวลาเดิม", 11, "#C7D2FE", 600)
    b.text(x + 217, y + 228, "เริ่มทดสอบ →", 11.4, "#FDE68A", 800)

    b.text(x + 20, y + 276, "เลือกโหมดแบบฝึกหัด (สลับเล่นได้ไม่จำเจ)", 13, p.ink, 900)

    modes = [
        ("แฟลชการ์ดปัด", "ปัดทบทวนเร็ว ~1 นาที", "cards", p.brand_tint, p.brand, "#818CF8"),
        ("ควิซ 4 ตัวเลือก", "เลือกความหมายให้ไว", "target", p.emerald_tint, p.emerald_dark, "#34D399"),
        ("จับคู่ 3 หัวใจ", "จับคู่คำศัพท์ EN-TH", "swap", p.rose_tint, p.rose_dark, "#FDA4AF"),
        ("ฟังและสะกดคำ", "ฝึกฟังเสียงแล้วสะกด", "speaker", "#F3E8FF", "#6D28D9", "#C4B5FD"),
        ("ฝึกออกเสียง", "เช็กสำเนียงทีละคำ", "mic", p.amber_tint, p.amber_dark, "#FCD34D"),
        ("เรียงประโยค A1", "ฝึกใช้คำในประโยคจริง", "book", p.container, p.ink, "#94A3B8"),
    ]
    for idx, (ttl, sub, ico, ibg, ifg, isec) in enumerate(modes):
        mr, mc = divmod(idx, 2)
        mx = x + 16 + mc * 187
        my = y + 292 + mr * 134
        p.card(mx, my, 174, 120, 22)
        b.rect(mx + 14, my + 14, 44, 44, ibg, 14)
        draw_icon(b, ico, mx + 36, my + 36, 20, ifg, isec)
        b.text(mx + 14, my + 84, ttl, 13.4, p.ink, 900)
        b.text(mx + 14, my + 104, sub, 10.8, p.muted, 600)

    p.primary_btn(x + 16, y + 716, 361, 52, "สุ่มแบบฝึกผสมอัตโนมัติ (~3 นาที)  →", r=22)


def draw_10_flashcard(p: PhoneV5) -> None:
    """Unified Daylight Flashcard with 3D Swipe Tilt + 4-Level Tactile Rating Pills."""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("แฟลชการ์ดทบทวน", "คอมโบ x1.5", p.amber_tint, p.amber_dark)

    b.rect(x + 20, y + 106, 353, 7, p.container, 3.5)
    b.rect(x + 20, y + 106, 152, 7, "url(#v5_indigo)", 3.5)

    b.rect(x + 20, y + 128, 136, 30, p.rose_tint, 15)
    b.text(x + 88, y + 147.5, "← ปัดซ้าย: ทวนใหม่", 10.8, p.rose_dark, 800, anchor="middle")
    b.rect(x + 237, y + 128, 136, 30, p.emerald_tint, 15)
    b.text(x + 305, y + 147.5, "ปัดขวา: จำได้แล้ว →", 10.8, p.emerald_dark, 800, anchor="middle")

    # Stacked rear card + foreground tilting card (live movement cue!)
    b.rect(x + 48, y + 190, 297, 360, "#E8ECF6", 28, transform=f"rotate(-3.5 {x+196.5} {y+370})")
    b.group_open(transform=f"rotate(2 {x+196.5} {y+370})")
    p.card(x + 30, y + 184, 333, 378, 28, stroke=p.emerald, stroke_w=2.2)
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

    # 4-Level Recall Rating Row (Natural Thai copy + expanded active pill!)
    b.text(x + 196.5, y + 608, "ประเมินความแม่นยำเพื่อกำหนดรอบทบทวนถัดไป", 11.4, p.muted, 700, anchor="middle")
    b.rect(x + 16, y + 626, 74, 62, p.rose_tint, 16)
    b.text(x + 53, y + 654, "ลืม", 12.6, p.rose_dark, 900, anchor="middle")
    b.text(x + 53, y + 674, "10 นาที", 10.6, p.muted, 600, anchor="middle")

    b.rect(x + 95, y + 626, 74, 62, p.amber_tint, 16)
    b.text(x + 132, y + 654, "ยาก", 12.6, p.amber_dark, 900, anchor="middle")
    b.text(x + 132, y + 674, "1 วัน", 10.6, p.muted, 600, anchor="middle")

    b.rect(x + 174, y + 622, 124, 70, "url(#v5_emerald)", 24, filter_id="v5_card")
    b.text(x + 236, y + 654, "พอได้ ✓", 14, "#FFFFFF", 900, anchor="middle")
    b.text(x + 236, y + 676, "ทวนอีก 4 วัน", 10.8, "#D1FAE5", 700, anchor="middle")

    b.rect(x + 303, y + 626, 74, 62, p.brand_tint, 16)
    b.text(x + 340, y + 654, "ง่าย", 12.6, p.brand, 900, anchor="middle")
    b.text(x + 340, y + 674, "10 วัน", 10.6, p.muted, 600, anchor="middle")

    p.primary_btn(x + 16, y + 716, 361, 52, "ไปต่อแบบฝึกถัดไป  →", r=22)


def draw_11_meaning_quiz(p: PhoneV5) -> None:
    """UNIFIED DAYLIGHT QUIZ (No jarring sunset takeover! Same cohesive Lumina identity!)."""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("แบบทดสอบความหมาย · 1/10", "x1.5 🔥", p.amber_tint, p.amber_dark)

    b.rect(x + 20, y + 104, 353, 7, p.container, 3.5)
    b.rect(x + 20, y + 104, 110, 7, "url(#v5_indigo)", 3.5)

    # Elevated Question Card on Unified Daylight Canvas
    p.card(x + 16, y + 124, 361, 148, 26)
    b.rect(x + 162, y + 140, 69, 24, p.brand_tint, 12)
    b.text(x + 196.5, y + 156, "คำนาม", 10.8, p.brand, 800, anchor="middle")
    b.text(x + 196.5, y + 206, "Map", 40, p.ink, 900, anchor="middle", latin_display=True)
    b.rect(x + 114, y + 220, 165, 38, p.brand_tint, 19)
    draw_icon(b, "speaker", x + 142, y + 239, 15, p.brand, "#818CF8")
    b.text(x + 208, y + 244, "ฟังเสียงออกเสียง", 11.8, p.brand, 800, anchor="middle")

    # 4 Crisp Answer Tiles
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

    # Instant Explanation Bottom Sheet (Cohesive Daylight!)
    p.card(x + 16, y + 540, 361, 250, 26, stroke=p.emerald, stroke_w=1.4)
    b.rect(x + 34, y + 556, 130, 26, p.emerald_tint, 13)
    b.text(x + 99, y + 573, "✓ ตอบถูกต้องแล้ว!", 11.2, p.emerald_dark, 800, anchor="middle")
    b.text(x + 34, y + 604, "Map = แผนที่ (คำนาม)", 15, p.ink, 900)
    b.rect(x + 34, y + 618, 156, 48, p.emerald_tint, 14)
    b.text(x + 46, y + 636, "คำตอบที่เลือก", 10.6, p.muted, 600)
    b.text(x + 46, y + 656, "แผนที่ ✓", 12.6, p.emerald_dark, 800)
    b.rect(x + 202, y + 618, 156, 48, p.amber_tint, 14)
    b.text(x + 214, y + 636, "รางวัล (คอมโบ x1.5)", 10.6, p.muted, 600)
    b.text(x + 214, y + 656, "+15 แต้ม", 12.6, p.amber_dark, 800)
    b.rect(x + 34, y + 676, 324, 34, p.container, 12)
    b.text(x + 48, y + 698, "ตัวอย่าง: I use a map to travel.", 11.6, p.ink, 700, latin_display=True)
    p.primary_btn(x + 34, y + 722, 325, 50, "ไปต่อโหมดฟังและสะกดคำ  →", "url(#v5_emerald)", r=20)


def draw_12_audio_dictation(p: PhoneV5) -> None:
    """UNIFIED DAYLIGHT AUDIO DICTATION (Daylight Shell + Nested Acoustic Studio Box only!)."""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("ฝึกฟังและสะกดคำ", "ข้อ 3/10", p.brand_tint, p.brand)

    # Signature Wavy Audio Progress on Daylight Canvas
    draw_wave_line(b, x + 24, y + 112, 345, 210, col=p.brand, track_col="#DCE1EE")

    # Nested Acoustic Studio Box (Intentional audio focal module inside Daylight shell!)
    b.rect(x + 16, y + 132, 361, 166, "url(#v5_acoustic)", 26, filter_id="v5_cta")
    b.text(x + 196.5, y + 160, "ฟังเสียงแล้วสะกดคำศัพท์ให้ถูกต้อง", 12, "#C7D2FE", 600, anchor="middle")
    b.circle(x + 196.5, y + 214, 36, "url(#v5_indigo)")
    b.circle(x + 196.5, y + 214, 46, "#6366F1", opacity=0.22)
    draw_icon(b, "speaker", x + 196.5, y + 214, 26, "#FFFFFF", "#A5B4FC")
    # Decorative left/right soundbars
    for si, sh in enumerate([12, 24, 16, 28, 14]):
        b.rect(x + 64 + si * 14, y + 214 - sh / 2, 5, sh, "#818CF8", 2.5)
        b.rect(x + 264 + si * 14, y + 214 - sh / 2, 5, sh, "#34D399", 2.5)
    b.text(x + 196.5, y + 278, "แตะเพื่อฟังซ้ำ  ·  สลับความเร็ว 0.8x / 1.0x", 11.2, "#94A3B8", 600, anchor="middle")

    # Spelling Tiles Card (Unified White Card!)
    p.card(x + 16, y + 314, 361, 204, 26)
    b.text(x + 196.5, y + 344, "คำใบ้ความหมาย: “ แผนที่ ” (3 ตัวอักษร)", 12.6, p.ink, 800, anchor="middle")
    for idx, (ch, st) in enumerate([("M", "ok"), ("a", "ok"), ("p", "cur")]):
        sx = x + 76 + idx * 84
        b.rect(sx, y + 364, 72, 74, p.emerald_tint if st == "ok" else p.brand_tint, 20,
               stroke=p.emerald if st == "ok" else p.brand, stroke_w=2.0)
        b.text(sx + 36, y + 413, ch, 32, p.emerald_dark if st == "ok" else p.brand, 900, anchor="middle", latin_display=True)

    # Letter Accuracy Chips
    px = x + 64
    for lbl, cw, bg, fg in [("M ✓", 48, p.emerald_tint, p.emerald_dark), ("a ✓", 48, p.emerald_tint, p.emerald_dark),
                            ("p ✓", 48, p.emerald_tint, p.emerald_dark), ("ชัด 96%", 98, p.brand_tint, p.brand)]:
        b.rect(px, y + 462, cw, 32, bg, 16)
        b.text(px + cw / 2, y + 482.5, lbl, 11.2, fg, 800, anchor="middle", latin_display=True)
        px += cw + 8

    # Speak & Hint Controls
    p.card(x + 16, y + 536, 174, 50, 20)
    draw_icon(b, "mic", x + 48, y + 561, 17, p.brand, "#818CF8")
    b.text(x + 114, y + 566, "ฝึกพูดออกเสียง", 12, p.ink, 800, anchor="middle")

    p.card(x + 203, y + 536, 174, 50, 20, fill=p.amber_tint, stroke="#FDE68A")
    draw_icon(b, "bulb", x + 235, y + 561, 17, p.amber_dark, "#FCD34D")
    b.text(x + 300, y + 566, "ขอคำใบ้ 1 ตัว", 12, p.amber_dark, 800, anchor="middle")

    p.primary_btn(x + 16, y + 608, 361, 52, "ตรวจคำตอบและไปต่อ  →", r=22)
    p.card(x + 16, y + 676, 361, 46, 20, fill=p.surface, shadow=False)
    b.text(x + 196.5, y + 704, "สลับเป็นโหมดพิมพ์ / ข้ามเสียงชั่วคราว", 12, p.muted, 700, anchor="middle")


# ==============================================================================
# ROW 4: MATCHING PAIRS (13), SENTENCE BUILDER (14), CELEBRATION (15) & ANALYTICS (16)
# ==============================================================================

def draw_13_matching_pairs(p: PhoneV5) -> None:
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
            p.card(col_x, ty, 174, 72, 20, fill=bg, stroke=bd, stroke_w=2.0 if st != "idle" else 1.0)
            b.text(col_x + 87, ty + 42, txt, 14.5 if is_lat else 13.8, fg, 800 if st != "idle" else 700,
                   anchor="middle", latin_display=is_lat)
            if st == "matched":
                b.text(col_x + 156, ty + 24, "✓", 12, p.emerald_dark, 900, anchor="middle")
        ty += 84

    p.card(x + 16, y + 630, 361, 58, 20, fill=p.brand_tint, stroke="#D4DAFC")
    b.text(x + 196.5, y + 655, "กำลังจับคู่: “ ticket ”  ↔  “ ตั๋วโดยสาร ”", 12.6, p.brand, 900, anchor="middle")
    b.text(x + 196.5, y + 675, "จับคู่ถูกแล้ว 2 / 5 คู่ · ตอบไวรับโบนัสคอมโบ", 10.8, p.muted, 600, anchor="middle")

    p.primary_btn(x + 16, y + 706, 361, 52, "ยืนยันคู่ที่เลือก  →", r=22)


def draw_14_sentence_builder(p: PhoneV5) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("เรียงประโยคใช้งานจริง", "ออฟไลน์", p.emerald_tint, p.emerald_dark)
    b.rect(x + 20, y + 106, 353, 7, p.container, 3.5)
    b.rect(x + 20, y + 106, 353, 7, "url(#v5_emerald)", 3.5)

    p.card(x + 16, y + 128, 361, 102, 24)
    b.text(x + 34, y + 156, "ความหมายประโยคเป้าหมาย:", 11.4, p.muted, 700)
    b.text(x + 34, y + 186, "“ ฉันใช้แผนที่สำหรับการเดินทาง ”", 16.5, p.ink, 900)
    b.text(x + 34, y + 212, "ระบบเรียงประโยคพื้นฐาน A1 · ใช้งานได้แม้ไม่มีอินเทอร์เน็ต", 10.8, p.emerald_dark, 700)

    p.card(x + 16, y + 244, 361, 152, 24)
    b.text(x + 34, y + 272, "ประโยคที่คุณเรียง (สีแยกตามหน้าที่คำ):", 11.6, p.muted, 700)
    pos_chip = {"noun": (p.brand_tint, p.brand), "verb": (p.emerald_tint, p.emerald_dark), "fn": (p.container, p.ink)}
    px, py = x + 34, y + 292
    for w_txt, ww, kind in [("I", 46, "fn"), ("use", 60, "verb"), ("a", 42, "fn"), ("map", 64, "noun"), ("to", 46, "fn"), ("travel", 74, "verb")]:
        if px + ww > x + 356:
            px, py = x + 34, py + 48
        cbg, cfg = pos_chip[kind]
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

    p.primary_btn(x + 16, y + 608, 361, 52, "ตรวจสอบประโยคและสรุปผล  →", "url(#v5_emerald)", r=22)
    p.card(x + 16, y + 676, 361, 46, 20, fill=p.surface, shadow=False)
    b.text(x + 196.5, y + 704, "ล้างประโยคเพื่อเรียงใหม่", 12.6, p.muted, 700, anchor="middle")


def draw_15_celebration_score(p: PhoneV5) -> None:
    """Unified Celebration & Personal Best Result Card with Confetti + Equipped Lexi!"""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("สรุปผลแบบฝึกหัด", "สถิติใหม่!", p.amber_tint, p.amber_dark)

    # Shareable Celebration Card (Unified Indigo Deep Frame + Confetti Particles!)
    b.rect(x + 22, y + 108, 349, 514, "url(#v5_indigo_deep)", 30, filter_id="v5_cta")
    # Celebration Confetti Sparkles
    for cx_c, cy_c, r_c, col_c in [
        (x + 64, y + 144, 4, "#FBBF24"), (x + 324, y + 150, 5, "#34D399"),
        (x + 92, y + 210, 3.5, "#F472B6"), (x + 308, y + 224, 4, "#60A5FA"),
        (x + 56, y + 276, 3, "#FDE68A"), (x + 338, y + 286, 3.5, "#A78BFA"),
    ]:
        b.circle(cx_c, cy_c, r_c, col_c, opacity=0.88)

    b.rect(x + 108, y + 128, 177, 26, "rgba(251,191,36,0.22)", 13)
    b.text(x + 196.5, y + 145, "ทำลายสถิติเวลาเดิมแล้ว!", 11, "#FDE68A", 800, anchor="middle")

    draw_lexi_v5(b, x + 196.5, y + 210, scale=1.08, mood="proud", accessory="scholar_cap")
    b.text(x + 196.5, y + 276, "เร็วขึ้น -4.2 วินาที!", 19, "#FFFFFF", 900, anchor="middle")
    b.text(x + 196.5, y + 300, "หมวดการท่องเที่ยว (Travel) · โหมดจับเวลา", 11.4, "#C7D2FE", 500, anchor="middle")

    # 24-Tick Accuracy Ring
    draw_tick_ring(b, x + 196.5, y + 378, 52, 24, 19, "#34D399", "rgba(255,255,255,0.16)", tick_len=10, stroke_w=3.6)
    b.text(x + 196.5, y + 384, "8/10", 28, "#FFFFFF", 900, anchor="middle", latin_display=True)
    b.text(x + 196.5, y + 405, "80% · 00:41", 10.8, "#A7F3D0", 700, anchor="middle", latin_display=True)

    for bx_p, val, sub, vc in [(x + 42, "+120 แต้ม", "คอมโบ x1.5", "#FDE68A"),
                               (x + 147, "5 วัน", "สตรีคต่อเนื่อง", "#FDA4AF"),
                               (x + 252, "+3 คำ", "จำแม่นขึ้น", "#A7F3D0")]:
        b.rect(bx_p, y + 458, 98, 56, "rgba(255,255,255,0.10)", 16)
        b.text(bx_p + 49, y + 483, val, 13.6, vc, 900, anchor="middle")
        b.text(bx_p + 49, y + 503, sub, 10.6, "#CBD5E1", 600, anchor="middle")

    b.rect(x + 42, y + 532, 309, 40, "rgba(16,185,129,0.20)", 16)
    b.text(x + 196.5, y + 557, "✓ บันทึกสถิติและปรับตารางทบทวนอัตโนมัติแล้ว", 11.2, "#A7F3D0", 800, anchor="middle")
    b.text(x + 196.5, y + 600, "@natapong  ·  LexiQuest", 10.6, "#94A3B8", 600, anchor="middle", latin_display=True)

    p.primary_btn(x + 20, y + 644, 353, 52, "แชร์การ์ดความสำเร็จ (9:16)  ↗", r=22)
    p.card(x + 20, y + 712, 353, 48, 22, fill=p.surface, shadow=False)
    b.text(x + 196.5, y + 741, "ดูสถิติความจำและปฏิทินสตรีค  →", 12.6, p.brand, 800, anchor="middle")


def draw_16_analytics(p: PhoneV5) -> None:
    """Unified Daylight Retention Analytics (Plain Thai labels + 28-Day Streak Matrix!)."""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("สถิติการเรียนรู้", "28 วัน", p.brand_tint, p.brand)

    for idx, (val, lbl, col, bg) in enumerate([
        ("68%", "คำที่จำแม่น", p.emerald_dark, p.emerald_tint),
        ("92%", "เรียนจบรอบ", p.brand, p.brand_tint),
        ("84%", "ความแม่นยำ", p.amber_dark, p.amber_tint),
    ]):
        kx = x + 16 + idx * 124
        b.rect(kx, y + 106, 113, 72, bg, 22)
        b.text(kx + 56.5, y + 142, val, 24, col, 900, anchor="middle", latin_display=True)
        b.text(kx + 56.5, y + 164, lbl, 11, p.ink, 700, anchor="middle")

    # 5-Level Memory Distribution
    p.card(x + 16, y + 192, 361, 184, 24)
    b.text(x + 34, y + 220, "ระดับความจำคำศัพท์ทั้งหมด (48 คำ)", 12.6, p.ink, 800)
    bx = x + 36
    for l1, l2, cnt, bh, fill in [("ขั้น 1", "ใหม่", "10", 40, "#CBD5E1"), ("ขั้น 2", "เริ่ม", "6", 30, p.rose),
                                  ("ขั้น 3", "คุ้น", "10", 52, p.amber), ("ขั้น 4", "ดี", "12", 74, "url(#v5_indigo)"), ("ขั้น 5", "แม่น", "10", 62, "url(#v5_emerald)")]:
        b.text(bx + 24, y + 326 - bh - 6, cnt, 11, p.ink, 800, anchor="middle", latin_display=True)
        b.rect(bx, y + 326 - bh, 48, bh, fill, 12)
        b.text(bx + 24, y + 345, l1, 10.6, p.ink, 800, anchor="middle")
        b.text(bx + 24, y + 361, l2, 10.5, p.muted, 500, anchor="middle")
        bx += 66

    # 7-Day Activity Bar Chart
    p.card(x + 16, y + 390, 361, 178, 24)
    b.text(x + 34, y + 418, "จำนวนคำที่ฝึกใน 7 วันล่าสุด", 12.6, p.ink, 800)
    b.rect(x + 286, y + 402, 74, 24, p.amber_tint, 12)
    b.text(x + 323, y + 418, "เป้า 10/วัน", 10.6, p.amber_dark, 800, anchor="middle")
    b.path(f"M{x+34} {y+494} L{x+358} {y+494}", stroke=p.amber, stroke_w=1.4, stroke_dash="4,4")
    dx = x + 42
    for dl, dh, met in [("จ", 36, True), ("อ", 56, True), ("พ", 24, False), ("พฤ", 68, True), ("ศ", 46, True), ("ส", 76, True), ("อา", 50, True)]:
        b.rect(dx, y + 532 - dh, 28, dh, "url(#v5_indigo)" if met else "#DCE1EE", 14)
        b.text(dx + 14, y + 552, dl, 11, p.ink if met else p.muted, 700, anchor="middle")
        dx += 46

    # 28-Day Streak Calendar Heatmap (Unified Light Card — cohesive!)
    p.card(x + 16, y + 582, 361, 206, 24)
    b.text(x + 34, y + 610, "ปฏิทินความสม่ำเสมอ · 25 / 28 วัน", 12.6, p.ink, 800)
    heat = [[0, 1, 2, 3, 2, 1, 3], [2, 3, 3, 0, 2, 3, 4], [1, 2, 4, 3, 2, 1, 3], [3, 4, 2, 4, 4, 3, 2]]
    hcols = ["#EEF1F8", "#C7D2FE", "#818CF8", "#4F46E5", "#10B981"]
    for rr, row_vals in enumerate(heat):
        for cc, lv in enumerate(row_vals):
            b.circle(x + 54 + cc * 47.5, y + 644 + rr * 32, 12, hcols[lv])
    b.text(x + 34, y + 772, "น้อย ●  ปานกลาง ●  เข้มข้น ●  ครบเป้า ●", 10.6, p.muted, 600)


# ==============================================================================
# ROW 5: QUESTS & BADGES (17), HIGH-MOTIVATION SHOP (18), THEME PREVIEW (19) & PROFILE (20)
# ==============================================================================

def draw_17_quests_badges(p: PhoneV5) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("ภารกิจและเหรียญรางวัล", "Lv.4", p.brand_tint, p.brand)

    # Level Progress Card
    b.rect(x + 16, y + 106, 361, 108, "url(#v5_indigo_deep)", 26, filter_id="v5_cta")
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
        p.card(x + 16, qy, 361, 78, 20)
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


def draw_18_reward_shop(p: PhoneV5) -> None:
    """HIGH-MOTIVATION SHOP (4 ARCS × SDT Tiers: Functional Boosters · Lexi Outfits · Full-App Theme Packs · Mastery Stars!)."""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    b.text(x + 20, y + 74, "ร้านค้ารางวัลและแรงจูงใจ", 21, p.ink, 900)

    # Dual-Currency Wallet (Spendable Points + Mastery Stars + Immutable Cumulative Score!)
    b.rect(x + 16, y + 96, 361, 80, "url(#v5_indigo_deep)", 24, filter_id="v5_cta")
    b.text(x + 34, y + 124, "แต้มใช้แลก: 53 แต้ม", 15, "#FFFFFF", 900)
    b.text(x + 34, y + 146, "คะแนนสะสม 128 (ไม่ลดเมื่อแลกรางวัล)", 10.8, "#C7D2FE", 600)
    b.rect(x + 244, y + 112, 58, 44, "rgba(251,191,36,0.22)", 16)
    draw_icon(b, "star", x + 263, y + 134, 15, "#FDE68A", "#F59E0B")
    b.text(x + 284, y + 139, "3", 14, "#FDE68A", 900, anchor="middle", latin_display=True)
    b.rect(x + 308, y + 112, 54, 44, "rgba(52,211,153,0.22)", 16)
    draw_icon(b, "shield", x + 326, y + 134, 15, "#A7F3D0", "#10B981")
    b.text(x + 346, y + 139, "1", 14, "#A7F3D0", 900, anchor="middle", latin_display=True)

    # 4 Value Tier Filter Pills
    cx = x + 16
    for lbl, sel in [("ทั้งหมด", True), ("ธีมทั้งแอป", False), ("ชุด Lexi", False), ("ตัวช่วย", False)]:
        cw = len(lbl) * 7.6 + 24
        b.rect(cx, y + 188, cw, 34, p.brand if sel else p.surface, 17, stroke="none" if sel else p.border)
        b.text(cx + cw / 2, y + 209.5, lbl, 11, "#FFFFFF" if sel else p.ink, 700, anchor="middle")
        cx += cw + 7

    # Tier 3: Functional Boosters Row (Real Practical Utility!)
    b.text(x + 20, y + 248, "ตัวช่วยการฝึก (ใช้งานได้จริงทันที)", 12.6, p.ink, 900)
    p.card(x + 16, y + 258, 174, 88, 20)
    b.circle(x + 42, y + 286, 15, p.brand_tint)
    draw_icon(b, "shield", x + 42, y + 286, 15, p.brand, "#818CF8")
    b.text(x + 64, y + 284, "โล่รักษาสตรีค", 12, p.ink, 800)
    b.text(x + 64, y + 301, "กันสตรีคหลุด 1 วัน", 10.6, p.muted, 500)
    b.rect(x + 28, y + 312, 150, 26, p.brand_tint, 13)
    b.text(x + 103, y + 329.5, "แลก 25 แต้ม", 10.8, p.brand, 800, anchor="middle")

    p.card(x + 203, y + 258, 174, 88, 20)
    b.circle(x + 229, y + 286, 15, p.amber_tint)
    draw_icon(b, "sparkle", x + 229, y + 286, 15, p.amber_dark, "#FCD34D")
    b.text(x + 251, y + 284, "แต้มคูณ 2 (15 น.)", 12, p.ink, 800)
    b.text(x + 251, y + 301, "เร่งแต้มช่วงฝึกเข้ม", 10.6, p.muted, 500)
    b.rect(x + 215, y + 312, 150, 26, p.amber_tint, 13)
    b.text(x + 290, y + 329.5, "แลก 20 แต้ม", 10.8, p.amber_dark, 800, anchor="middle")

    # Tier 2 & 4: Lexi Mascot Outfit (Mastery-Gated with ⭐!)
    b.text(x + 20, y + 372, "ชุดน้อง Lexi (แสดงหน้าหลักและการ์ดแชร์)", 12.6, p.ink, 900)
    p.card(x + 16, y + 382, 361, 88, 22, fill=p.amber_tint, stroke="#FDE68A")
    draw_lexi_v5(b, x + 56, y + 426, scale=0.72, mood="proud", accessory="scholar_cap")
    b.text(x + 96, y + 412, "หมวกบัณฑิต Lexi (ชุดเกียรติยศ)", 12.8, "#78350F", 900)
    b.text(x + 96, y + 432, "ปลดล็อกเฉพาะผู้ทำคะแนนเต็ม 10/10", 10.8, "#92400E", 600)
    b.text(x + 96, y + 452, "ใส่คู่หน้าหลัก + การ์ดแชร์ผลสอบ", 10.6, p.amber_dark, 700)
    b.rect(x + 282, y + 404, 82, 44, "url(#v5_amber)", 18)
    draw_icon(b, "star", x + 301, y + 426, 14, "#FFFFFF", "#FEF3C7")
    b.text(x + 334, y + 431, "2 ดาว", 11.4, "#FFFFFF", 900, anchor="middle")

    # Tier 1: Full-System Theme Packs (Transforms Whole App — Not Just 1 Wallpaper!)
    b.text(x + 20, y + 498, "ธีมทั้งแอป (เปลี่ยนสี + เอฟเฟกต์ + กรอบแชร์)", 12.6, p.ink, 900)
    for idx, (ttl, sub, grad, cta, cbg, cfg, sx) in enumerate([
        ("Midnight Aurora", "สีเข้ม + ดาวตก + กรอบแชร์", "url(#v5_theme_midnight)", "ทดลอง · 40 แต้ม", "url(#v5_indigo)", "#FFFFFF", x + 16),
        ("Sakura Study", "โทนอุ่น + กลีบดอก + เสียงนุ่ม", "url(#v5_theme_sakura)", "ทดลอง · 35 แต้ม", p.brand_tint, p.brand, x + 203),
    ]):
        p.card(sx, y + 510, 174, 240, 22)
        b.rect(sx + 10, y + 520, 154, 112, grad, 16)
        # Mini preview card inside theme thumbnail
        b.rect(sx + 24, y + 544, 126, 62, "rgba(255,255,255,0.90)" if idx == 1 else "rgba(255,255,255,0.14)", 12)
        b.text(sx + 87, y + 572, "Aurora" if idx == 0 else "Sakura", 14, "#FFFFFF" if idx == 0 else p.ink, 900, anchor="middle", latin_display=True)
        b.text(sx + 87, y + 592, "เปลี่ยนทั้งแอป", 10.6, "#A7F3D0" if idx == 0 else p.brand, 700, anchor="middle")
        b.text(sx + 14, y + 654, ttl, 13.2, p.ink, 900, latin_display=True)
        b.text(sx + 14, y + 674, sub, 10.6, p.muted, 500)
        b.rect(sx + 12, y + 694, 150, 44, cbg, 18)
        b.text(sx + 87, y + 721, cta, 11.4, cfg, 800, anchor="middle")

    p.draw_bottom_nav(active_tab=2)


def draw_19_theme_preview(p: PhoneV5) -> None:
    """Explicitly Framed Shop Theme Live Preview — Shows Full-App Transformation & Value Proposition!"""
    b, x, y = p.b, p.x, p.y
    b.clip_open("v5_s19", x + 1, y + 1, p.w - 2, p.h - 2, 39)
    b.rect(x, y, p.w, p.h, "url(#v5_theme_midnight)")
    b.circle(x + 332, y + 168, 128, "#34D399", opacity=0.16)
    b.circle(x + 62, y + 610, 152, "#6366F1", opacity=0.20)
    # Ambient Starlight Particle Effect (Unlocked with this theme!)
    for sx_p, sy_p, sr in [(x+54, y+138, 2.5), (x+340, y+126, 3), (x+92, y+286, 2), (x+322, y+310, 2.5), (x+62, y+490, 2.5)]:
        b.circle(sx_p, sy_p, sr, "#FDE68A", opacity=0.75)
    b.clip_close()
    p.draw_status_bar(dark_text=False)
    p.sub_header("ตัวอย่างธีมจากร้านค้า", "40 แต้ม", "rgba(255,255,255,0.16)", "#FFFFFF", dark=True)

    # Explicit Preview Framing Pill
    b.rect(x + 68, y + 106, 257, 30, "rgba(52,211,153,0.22)", 15)
    b.text(x + 196.5, y + 125.5, "✦ พรีวิวสด: Midnight Aurora Theme", 11.2, "#A7F3D0", 800, anchor="middle")

    # Live Preview of Transformed Quiz Card
    b.rect(x + 20, y + 150, 353, 148, "rgba(255,255,255,0.96)", 24, filter_id="v5_card")
    b.rect(x + 162, y + 166, 69, 24, p.brand_tint, 12)
    b.text(x + 196.5, y + 182, "คำนาม", 10.8, p.brand, 800, anchor="middle")
    b.text(x + 196.5, y + 230, "Aurora", 36, p.ink, 900, anchor="middle", latin_display=True)
    b.text(x + 196.5, y + 256, "/ɔːˈrɔː.rə/  ·  แสงเหนือ", 13, p.muted, 600, anchor="middle")
    b.rect(x + 126, y + 266, 141, 24, p.emerald_tint, 12)
    b.text(x + 196.5, y + 282, "✓ อ่านชัดสบายตา", 10.6, p.emerald_dark, 800, anchor="middle")

    # Mini Transformed Choice Tile Preview
    b.rect(x + 20, y + 314, 353, 52, "#ECFDF5", 18, stroke="#10B981", stroke_w=2.0)
    b.text(x + 40, y + 345, "1.  แสงเหนือ", 13.6, p.emerald_dark, 800)
    b.rect(x + 286, y + 326, 74, 28, p.emerald, 14)
    b.text(x + 323, y + 344.5, "✓ ถูกต้อง", 10.8, "#FFFFFF", 800, anchor="middle")

    b.rect(x + 20, y + 378, 353, 48, "rgba(255,255,255,0.92)", 18)
    b.text(x + 40, y + 407, "2.  รุ้งกินน้ำ", 13.4, p.ink, 600)

    # Clear Value Checklist — Why Learners Want This Theme!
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

    # Action Footer
    p.primary_btn(x + 20, y + 654, 353, 52, "แลกและใช้งานธีมทั้งแอป (40 แต้ม)", "url(#v5_emerald)", r=22)
    b.rect(x + 20, y + 722, 353, 48, "rgba(255,255,255,0.14)", 22)
    b.text(x + 196.5, y + 751, "กลับไปใช้ธีมมาตรฐาน (Lumina Daylight)", 12.4, "#FFFFFF", 700, anchor="middle")


def draw_20_profile_settings(p: PhoneV5) -> None:
    """Unified Daylight Profile, Comfort Warm Paper & Deep Focus Settings (Zero Dev Jargon!)."""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()

    # Profile Card with Equipped Lexi
    p.card(x + 16, y + 48, 361, 174, 26)
    b.circle(x + 196.5, y + 98, 34, p.brand_tint)
    draw_lexi_v5(b, x + 196.5, y + 98, scale=0.78, mood="happy", accessory="glasses")
    b.text(x + 196.5, y + 152, "ณฐพงษ์ มณีรัตน์  (อายุ 21 ปี)", 15.2, p.ink, 900, anchor="middle")
    b.text(x + 196.5, y + 174, "natapong@kmutnb.ac.th · ยืนยันแล้ว", 11.2, p.emerald_dark, 700, anchor="middle", latin_display=True)
    b.rect(x + 42, y + 188, 309, 24, p.container, 12)
    b.text(x + 196.5, y + 204, "Lv.4 นักสำรวจคำ · สตรีค 5 วัน · โล่ 1 ชิ้น", 10.8, p.ink, 700, anchor="middle")

    # 2×2 Clean Stat Cards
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
    frames_dir = out_dir / "frames_20_v5"
    if frames_dir.exists():
        shutil.rmtree(frames_dir)
    frames_dir.mkdir(parents=True)
    board_groups = [
        ("board20_v5_1_auth_recovery_home.png", 0),
        ("board20_v5_2_vocab_4way_import.png", 1),
        ("board20_v5_3_exam_quiz_dictation.png", 2),
        ("board20_v5_4_matching_celebration_stats.png", 3),
        ("board20_v5_5_quests_shop_theme_profile.png", 4),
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
            ("สมัครและรับลิงก์", "03_auth_recovery", 20, 592, 353, 52),
            ("กลับเข้าสู่ระบบ", "01_login", 20, 662, 353, 48),
        ],
        "03_auth_recovery": [
            ("ย้อนกลับ", "@back", 16, 46, 48, 46),
            ("เข้าสู่หน้าหลัก", "04_unified_home", 20, 536, 353, 52),
            ("กลับเข้าสู่ระบบ", "01_login", 80, 666, 233, 30),
        ],
        "04_unified_home": [
            ("สถิติการเรียนรู้", "16_analytics", 16, 346, 174, 176),
            ("คลังแบบฝึกหัด", "09_exam_hub", 203, 346, 174, 176),
            ("ภารกิจ", "17_quests_badges", 16, 536, 174, 62),
            ("เพิ่มคำ 4 วิธี", "08_4way_import", 203, 536, 174, 62),
            ("เริ่มทบทวน 5 นาที", "10_flashcard", 16, 612, 361, 52),
            ("ช่วงเวลาทอง", "09_exam_hub", 16, 678, 361, 68),
            *nav_tabs,
        ],
        "05_categories": [
            ("ทวนด่วน Travel", "10_flashcard", 92, 216, 86, 28),
            ("ฟัง-สะกด Travel", "12_audio_dictation", 184, 216, 84, 28),
            ("เปิดหมวด Travel", "06_vocab_list", 274, 216, 90, 80),
            ("เปิดหมวด Food", "06_vocab_list", 274, 370, 90, 44),
            *nav_tabs,
        ],
        "06_vocab_list": [
            ("ย้อนกลับ", "05_categories", 16, 46, 48, 46),
            ("เพิ่มคำ 4 วิธี", "08_4way_import", 16, 106, 361, 44),
            ("รายละเอียด airport", "07_word_detail", 16, 166, 250, 108),
        ],
        "07_word_detail": [
            ("ย้อนกลับ", "06_vocab_list", 16, 46, 48, 46),
            ("ฝึกคำนี้ทันที", "09_exam_hub", 16, 732, 361, 52),
        ],
        "08_4way_import": [
            ("ย้อนกลับ", "06_vocab_list", 16, 46, 48, 46),
            ("บันทึก 3 คำ", "06_vocab_list", 16, 562, 361, 50),
        ],
        "09_exam_hub": [
            ("ย้อนกลับ", "04_unified_home", 16, 46, 48, 46),
            ("สอบจับเวลา", "15_celebration_score", 203, 108, 174, 138),
            ("แฟลชการ์ด", "10_flashcard", 16, 292, 174, 120),
            ("ควิซ 4 ตัวเลือก", "11_meaning_quiz", 203, 292, 174, 120),
            ("จับคู่ 3 หัวใจ", "13_matching_pairs", 16, 426, 174, 120),
            ("ฟังและสะกด", "12_audio_dictation", 203, 426, 174, 120),
            ("เรียงประโยค", "14_sentence_builder", 203, 560, 174, 120),
            ("สุ่มแบบฝึกผสม", "10_flashcard", 16, 716, 361, 52),
        ],
        "10_flashcard": [("ย้อนกลับ", "09_exam_hub", 16, 46, 48, 46), ("ไปควิซ", "11_meaning_quiz", 16, 716, 361, 52)],
        "11_meaning_quiz": [("ย้อนกลับ", "09_exam_hub", 16, 46, 48, 46), ("ไปฟัง-สะกด", "12_audio_dictation", 34, 722, 325, 50)],
        "12_audio_dictation": [("ย้อนกลับ", "09_exam_hub", 16, 46, 48, 46), ("ไปจับคู่", "13_matching_pairs", 16, 608, 361, 52)],
        "13_matching_pairs": [("ย้อนกลับ", "09_exam_hub", 16, 46, 48, 46), ("ไปเรียงประโยค", "14_sentence_builder", 16, 706, 361, 52)],
        "14_sentence_builder": [("ย้อนกลับ", "13_matching_pairs", 16, 46, 48, 46), ("ดูสรุปผล", "15_celebration_score", 16, 608, 361, 52)],
        "15_celebration_score": [("ย้อนกลับ", "04_unified_home", 16, 46, 48, 46), ("ดูสถิติ", "16_analytics", 20, 712, 353, 48)],
        "16_analytics": [("ย้อนกลับ", "04_unified_home", 16, 46, 48, 46)],
        "17_quests_badges": [("ย้อนกลับ", "04_unified_home", 16, 46, 48, 46), ("ไปจับคู่", "13_matching_pairs", 266, 358, 96, 42)],
        "18_reward_shop": [("ทดลองธีม Midnight Aurora", "19_theme_preview", 16, 510, 174, 240), *nav_tabs],
        "19_theme_preview": [
            ("ย้อนกลับ", "18_reward_shop", 16, 46, 48, 46),
            ("ใช้งานธีมนี้", "18_reward_shop", 20, 654, 353, 52),
            ("กลับธีมมาตรฐาน", "18_reward_shop", 20, 722, 353, 48),
        ],
        "20_profile_settings": [
            ("ภารกิจ", "17_quests_badges", 16, 490, 361, 56),
            ("สถิติ", "16_analytics", 16, 552, 361, 56),
            ("ออกจากระบบ", "01_login", 16, 690, 361, 48),
            *nav_tabs,
        ],
    }

    frames_dir = out_dir / "frames_20_v5"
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
    proto_html = out_dir / "LexiQuest-Thesis-20-v5-Prototype.html"
    proto_html.write_text(
        f"""<!doctype html>
<html lang="th"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>LexiQuest-Thesis V5 · Lumina Unified Signature Prototype</title>
<style>
*{{box-sizing:border-box;font-family:'Noto Sans Thai',system-ui,sans-serif}}
body{{margin:0;background:linear-gradient(160deg,#ECEFFA 0%,#F6F7FB 55%,#EEF1F8 100%);color:#111827;min-height:100vh;display:flex;flex-direction:column;align-items:center;padding:18px;gap:14px}}
header{{max-width:1040px;width:100%;background:#fff;border-radius:22px;padding:12px 16px;display:flex;flex-wrap:wrap;gap:6px;align-items:center;box-shadow:0 8px 24px rgba(17,24,39,0.07);border:1px solid #E2E7F2}}
header strong{{margin-right:8px;color:#4F46E5}}
header button{{border:none;background:#EEF1F8;color:#111827;border-radius:12px;padding:5px 10px;font-size:11.5px;cursor:pointer;font-weight:700}}
header button:hover{{background:#4F46E5;color:#fff}}
#motion-bar{{max-width:680px;width:100%;background:#FFFFFF;border:1px solid #D4DAFC;border-radius:16px;padding:10px 16px;font-size:12.5px;color:#312E81;text-align:center;font-weight:700;box-shadow:0 4px 12px rgba(79,70,229,0.08)}}
main{{width:393px;max-width:100%;background:#F6F7FB;border-radius:40px;overflow:hidden;box-shadow:0 24px 60px rgba(17,24,39,0.18);border:6px solid #B8C1D6;position:relative}}
section{{position:relative;aspect-ratio:393/852;animation:v5fade .26s cubic-bezier(0.05,0.7,0.1,1)}}
@keyframes v5fade{{from{{opacity:.4;transform:translateY(8px)}}to{{opacity:1;transform:none}}}}
img{{width:100%;height:100%;display:block}}
a{{position:absolute;border-radius:14px;transition:background .15s}}
a:hover{{background:rgba(79,70,229,0.12);outline:1.5px dashed rgba(79,70,229,0.55)}}
</style></head>
<body>
<header><strong>LexiQuest V5 · Lumina Unified Signature (20 Screens):</strong>{pills}</header>
<div id="motion-bar">✦ Motion Choreography</div>
<main>{''.join(sections)}</main>
<script>
const stack = ['01_login'];
function render(id) {{
  const el = document.getElementById(id) || document.getElementById('01_login');
  document.querySelectorAll('section').forEach(s => s.hidden = true);
  el.hidden = false;
  document.title = el.dataset.title + ' · LexiQuest V5';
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
    init_v5_defs(board)

    board.text(73, 56, "LEXIQUEST THESIS 2569 · VERSION 5 — LUMINA UNIFIED SIGNATURE (6-AGENT SE EDITION)", 23, "#111827", 900, latin_display=True)
    board.text(
        73, 84,
        "เวอร์ชัน 5 (ไม่ทับ V1–V4): เทมเพลตเดียวเป็นเอกภาพทั้ง 20 หน้าจอ · หน้าล็อกอิน + ลืมรหัสผ่านธรรมชาติ 100% · ร้านค้าแรงจูงใจ 4 ระดับ (ARCS×SDT) · กำกับ Flutter Motion Animation ครบทุกหน้าจอ",
        12.4, "#475569", 500,
    )

    for ry, rlabel in [
        (106, "ROW 1: CLEAN AUTH & PASSWORD RECOVERY (01–03) + UNIFIED DAILY HOME (04)"),
        (1066, "ROW 2: DIRECT-LAUNCH CATEGORIES (05), VOCAB LIST (06), WORD DETAIL (07) & 4-WAY IMPORT (08)"),
        (2026, "ROW 3: 6-MODE EXAM HUB (09), 3D SWIPE FLASHCARD (10), UNIFIED QUIZ (11) & DAYLIGHT AUDIO DICTATION (12)"),
        (2986, "ROW 4: MATCHING PAIRS 3 HEARTS (13), SENTENCE BUILDER (14), CELEBRATION CARD (15) & RETENTION ANALYTICS (16)"),
        (3946, "ROW 5: DAILY QUESTS & BADGES (17), HIGH-MOTIVATION SHOP (18), FULL-APP THEME PREVIEW (19) & COMFORT SETTINGS (20)"),
    ]:
        board.text(73, ry, rlabel, 12.6, "#3E36C9", 800)

    screens = [
        ("01_login", "เข้าสู่ระบบ", "SCREEN 01", "เข้าสู่ระบบ", "Lexi Float", "Entry: SlideUp 280ms · Idle: Lexi Float ±4dp · Tap: Scale 0.96 + Haptic", draw_01_login, False),
        ("02_register", "สร้างบัญชีใหม่", "SCREEN 02", "สมัครสมาชิก", "SharedAxis X", "Entry: SharedAxis(X) · Tap: Focus Ring Morph · Submit: Check Pop", draw_02_register, False),
        ("03_auth_recovery", "ยืนยัน & กู้รหัส", "SCREEN 03", "กู้รหัส/ยืนยัน", "Cheer Bounce", "Entry: ScaleIn · Idle: Lexi Cheer + 00:45 Pulse · Tap: Check Morph", draw_03_auth_recovery, False),
        ("04_unified_home", "หน้าหลักวันนี้", "SCREEN 04", "หน้าหลักวันนี้", "3D Flip+Stack", "Entry: Stagger 40ms + Ring Sweep · Tap: 3D Y-Flip & Stack Swipe", draw_04_unified_home, False),
        ("05_categories", "คลังหมวดหมู่", "SCREEN 05", "คลังหมวดหมู่", "OpenContainer", "Entry: FadeThrough · Idle: 5-Bar Fill · Tap: Direct Pill + Hero Morph", draw_05_categories, False),
        ("06_vocab_list", "รายการคำศัพท์", "SCREEN 06", "รายการคำศัพท์", "Hero+Ripple", "Entry: OpenContainer · Idle: Due Dot Pulse · Tap: TTS Audio Ripple", draw_06_vocab_list, False),
        ("07_word_detail", "รายละเอียดคำ", "SCREEN 07", "รายละเอียดคำ", "20-Bar Sweep", "Entry: Hero Word Expand · Idle: 20-Bar Sweep · Tap: US/UK Pulse", draw_07_word_detail, False),
        ("08_4way_import", "เพิ่มคำ 4 วิธี", "SCREEN 08", "นำเข้า 4 วิธี", "Tab Cascade", "Entry: SlideUp Spring · Tap: Tab Morph · Preview Rows Cascade", draw_08_4way_import, False),
        ("09_exam_hub", "คลังแบบฝึก", "SCREEN 09", "คลังแบบฝึก", "Bento Tilt", "Entry: SharedAxis(Z) · Idle: Flame Flicker · Tap: Card Spring Tilt", draw_09_exam_hub, False),
        ("10_flashcard", "แฟลชการ์ด", "SCREEN 10", "แฟลชการ์ด", "Swipe Physics", "Entry: Deal-In · Drag: Tilt + Spring Fling · Tap: 3D Flip + Pill Widen", draw_10_flashcard, False),
        ("11_meaning_quiz", "แบบทดสอบ", "SCREEN 11", "ควิซ 4 ตัวเลือก", "Sheet Spring", "Entry: FadeScale · Tap: Choice Lock + Spark · Sheet: Spring SlideUp", draw_11_meaning_quiz, False),
        ("12_audio_dictation", "ฟังและสะกดคำ", "SCREEN 12", "ฟัง-สะกดคำ", "Wave+Snap", "Entry: FadeIn · Idle: Sine Wave Phase · Tap: Tile Snap-In Spring", draw_12_audio_dictation, False),
        ("13_matching_pairs", "จับคู่คำศัพท์", "SCREEN 13", "จับคู่ 3 หัวใจ", "Pair Lock", "Entry: L/R SlideIn · Idle: Heartbeat · Match: Bounce / Miss: Shake", draw_13_matching_pairs, False),
        ("14_sentence_builder", "เรียงประโยค", "SCREEN 14", "เรียงประโยค", "Chip Flight", "Entry: SharedAxis(X) · Tap: Word Chip Arcs Bank → Slot Spring", draw_14_sentence_builder, False),
        ("15_celebration_score", "สรุปผลสอบ", "SCREEN 15", "สรุปผลสอบ", "Confetti+Odo", "Entry: Card Flip + Ring Sweep · Idle: Confetti + Lexi Bob + CountUp", draw_15_celebration_score, False),
        ("16_analytics", "สถิติการเรียน", "SCREEN 16", "สถิติการเรียน", "Wave Matrix", "Entry: KPI CountUp + Bar Rise · Idle: 28-Day Ripple · Tap: Tooltip", draw_16_analytics, False),
        ("17_quests_badges", "ภารกิจ/เหรียญ", "SCREEN 17", "ภารกิจ/เหรียญ", "Coin+Sheen", "Entry: XP Fill · Idle: Medal Sheen · Claim: Morph + Coin Float", draw_17_quests_badges, False),
        ("18_reward_shop", "ร้านค้ารางวัล", "SCREEN 18", "ร้านค้ารางวัล", "Hero+BuyPop", "Entry: FadeThrough · Idle: Star Twinkle · Tap: Theme Hero + Buy Pop", draw_18_reward_shop, False),
        ("19_theme_preview", "พรีวิวธีม", "SCREEN 19", "ตัวอย่างธีม", "Live Theme", "Entry: Hero Expand · Idle: Starlight Drift · Equip: AnimatedTheme", draw_19_theme_preview, True),
        ("20_profile_settings", "โปรไฟล์/ตั้งค่า", "SCREEN 20", "โปรไฟล์/ตั้งค่า", "Theme Shift", "Entry: FadeThrough · Idle: Lexi Breathe · Toggle: 350ms Warm/Focus", draw_20_profile_settings, False),
    ]

    for idx, (sid, _, code, ttag, mtag, mfoot, fn, is_prev) in enumerate(screens):
        r, c = divmod(idx, 4)
        phone = PhoneV5(board, XS[c], YS_V5[r], sid, code, ttag, mtag, mfoot, is_theme_preview=is_prev)
        fn(phone)

    svg_path = OUT / "definitive-thesis-20-v5.svg"
    png_path = OUT / "definitive-thesis-20-v5.png"
    fc_path = OUT / "LexiQuest-Thesis-20-v5.figcraft"

    svg_text = board.to_svg()
    svg_path.write_text(svg_text, encoding="utf-8")

    res = subprocess.run([CLI, "convert", str(svg_path), str(fc_path)], capture_output=True, encoding="utf-8")
    if res.returncode != 0:
        with tempfile.TemporaryDirectory(prefix="lqv5-svg-fc-") as td:
            clean_svg = Path(td) / "clean.svg"
            clean_svg.write_text(normalize_svg_for_figcraft(svg_text), encoding="utf-8")
            res2 = subprocess.run([CLI, "convert", str(clean_svg), str(fc_path)], capture_output=True, encoding="utf-8")
            if res2.returncode != 0:
                raise RuntimeError(f"figcraft-cli convert failed:\n1) {res.stderr}\n2) {res2.stderr}")
    info = subprocess.run([CLI, "info", str(fc_path)], capture_output=True, encoding="utf-8").stdout

    render_svg_to_png_playwright(svg_path, png_path, board.width, board.height)
    slice_frames_and_boards(png_path, OUT, [s[0] for s in screens])
    proto_html = build_interactive_html(OUT, [(s[0], s[1], s[5]) for s in screens])

    print("=== V5 LUMINA UNIFIED SIGNATURE (6-AGENT SE) SUCCESS ===")
    print(info.strip()[:1200])
    print(f"Master PNG: {png_path} ({png_path.stat().st_size:,} bytes)")
    print(f"Native FigCraft: {fc_path} ({fc_path.stat().st_size:,} bytes)")
    print(f"Interactive Prototype: {proto_html} ({proto_html.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
