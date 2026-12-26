#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LexiQuest-Thesis 2569 · VERSION 2 ("Editorial Lumina · iOS 26 Liquid Glass")
Strictly non-destructive: outputs only *_v2 / *-v2 artifacts alongside Version 1.

V2 Visual Upgrades over V1:
  1) 60-30-10 Chromatic Discipline (Ceramic #F5F6FB canvas, Deep Sapphire/Obsidian-Indigo brand,
     Golden Time as the sole warm focal hero on Home, Tinted Glass mode cards).
  2) Specular Top-Rim Elevation (replaces harsh gray 1px borders with layered shadows + white rim).
  3) 100% Custom Vector Duotone Icons (ZERO raw OS emojis anywhere).
  4) 3D Metallic / Glass Medallion Badges (Gold · Emerald · Silver · Locked).
  5) Editorial EN/Numeric Typography pairing ('SF Pro Display'/'Plus Jakarta Sans' + 'NotoSansThai').
  6) Dynamic Wallpaper Seed Color (Screen 11 warm coral-amber · Screen 19 luminous cyan-teal).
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


class EditorialBoard:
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
        <filter id="card_elev" x="-12%" y="-12%" width="124%" height="128%">
            <feDropShadow dx="0" dy="6" stdDeviation="12" flood-color="#141838" flood-opacity="0.06"/>
            <feDropShadow dx="0" dy="1" stdDeviation="2" flood-color="#141838" flood-opacity="0.04"/>
        </filter>
        <filter id="hero_elev" x="-14%" y="-14%" width="128%" height="136%">
            <feDropShadow dx="0" dy="10" stdDeviation="18" flood-color="#D97706" flood-opacity="0.22"/>
        </filter>
        <filter id="indigo_elev" x="-14%" y="-14%" width="128%" height="136%">
            <feDropShadow dx="0" dy="10" stdDeviation="18" flood-color="#1E1B4B" flood-opacity="0.20"/>
        </filter>
        <filter id="phone_elev" x="-6%" y="-3%" width="112%" height="108%">
            <feDropShadow dx="0" dy="16" stdDeviation="20" flood-color="#141838" flood-opacity="0.11"/>
        </filter>
        <filter id="dock_elev" x="-10%" y="-30%" width="120%" height="170%">
            <feDropShadow dx="0" dy="8" stdDeviation="16" flood-color="#141838" flood-opacity="0.12"/>
        </filter>
        <linearGradient id="obsidian_brand" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#2D358A"/>
            <stop offset="55%" stop-color="#1B204A"/>
            <stop offset="100%" stop-color="#111432"/>
        </linearGradient>
        <linearGradient id="sapphire_cta" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#434BE0"/>
            <stop offset="100%" stop-color="#2A3096"/>
        </linearGradient>
        <linearGradient id="golden_focal" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#FF8A3D"/>
            <stop offset="52%" stop-color="#F59E0B"/>
            <stop offset="100%" stop-color="#EAB308"/>
        </linearGradient>
        <linearGradient id="violet_accent" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#7C3AED"/>
            <stop offset="100%" stop-color="#4F46E5"/>
        </linearGradient>
        <linearGradient id="teal_accent" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#14B8A6"/>
            <stop offset="60%" stop-color="#0D9488"/>
            <stop offset="100%" stop-color="#0F766E"/>
        </linearGradient>
        <linearGradient id="coral_accent" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#FB7185"/>
            <stop offset="100%" stop-color="#E11D48"/>
        </linearGradient>
        <linearGradient id="ceramic_wash" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#ECEFFA"/>
            <stop offset="50%" stop-color="#F3F4FA"/>
            <stop offset="100%" stop-color="#F5F6FB"/>
        </linearGradient>
        <linearGradient id="nebula_stage" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#0D1126"/>
            <stop offset="58%" stop-color="#171A42"/>
            <stop offset="100%" stop-color="#271452"/>
        </linearGradient>
        <linearGradient id="wp_sunset" x1="0%" y1="0%" x2="45%" y2="100%">
            <stop offset="0%" stop-color="#FDBA74"/>
            <stop offset="48%" stop-color="#FBCFE8"/>
            <stop offset="100%" stop-color="#DDD6FE"/>
        </linearGradient>
        <linearGradient id="wp_cyber" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#091124"/>
            <stop offset="50%" stop-color="#262870"/>
            <stop offset="100%" stop-color="#0D9488"/>
        </linearGradient>
        <linearGradient id="wp_sakura" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#FCE7F3"/>
            <stop offset="55%" stop-color="#EDE9FE"/>
            <stop offset="100%" stop-color="#E0F2FE"/>
        </linearGradient>
        <linearGradient id="wp_starlight" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#17153B"/>
            <stop offset="55%" stop-color="#3730A3"/>
            <stop offset="100%" stop-color="#B45309"/>
        </linearGradient>
        <linearGradient id="med_gold" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#FEF08A"/>
            <stop offset="45%" stop-color="#F59E0B"/>
            <stop offset="100%" stop-color="#B45309"/>
        </linearGradient>
        <linearGradient id="med_emerald" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#99F6E4"/>
            <stop offset="48%" stop-color="#0D9488"/>
            <stop offset="100%" stop-color="#065F46"/>
        </linearGradient>
        <linearGradient id="med_silver" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#F1F5F9"/>
            <stop offset="55%" stop-color="#CBD5E1"/>
            <stop offset="100%" stop-color="#64748B"/>
        </linearGradient>
        <linearGradient id="med_coral" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#FECDD3"/>
            <stop offset="55%" stop-color="#F43F5E"/>
            <stop offset="100%" stop-color="#9F1239"/>
        </linearGradient>
        <linearGradient id="ring_aqua" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#38BDF8"/>
            <stop offset="100%" stop-color="#34D399"/>
        </linearGradient>
        <linearGradient id="bar_indigo" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#6366F1"/>
            <stop offset="100%" stop-color="#312E81"/>
        </linearGradient>
        <linearGradient id="bar_teal" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#2DD4BF"/>
            <stop offset="100%" stop-color="#0F766E"/>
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

    def specular_card(self, x: float, y: float, w: float, h: float, radius: float = 24,
                      fill: str = "#FFFFFF", filter_id: str = "card_elev") -> None:
        """Borderless elevated card with crisp iOS specular white top rim."""
        self.rect(x, y, w, h, fill, radius, stroke="rgba(255,255,255,0.92)", stroke_w=1.2, filter_id=filter_id)
        self.path(f"M{x+radius*0.8} {y+1.2} L{x+w-radius*0.8} {y+1.2}", stroke="#FFFFFF", stroke_w=1.4, opacity=0.95)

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

    def text(self, x: float, y: float, content: str, size: float = 13, color: str = "#141838",
             weight: int = 400, anchor: str = "start", letter_spacing: float = 0,
             opacity: float = 1.0, latin_display: bool = False) -> None:
        safe_c = saxutils.escape(str(content))
        fam = (
            "'SF Pro Display', 'Plus Jakarta Sans', 'Segoe UI', 'NotoSansThai', sans-serif"
            if latin_display else
            "'NotoSansThai', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif"
        )
        ls = f' letter-spacing="{letter_spacing}px"' if letter_spacing != 0 else ""
        op = f' opacity="{opacity}"' if opacity < 1.0 else ""
        self.elements.append(
            f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" '
            f'text-anchor="{anchor}" font-family="{fam}"{ls}{op}>{safe_c}</text>'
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
            f'<rect width="{self.width}" height="{self.height}" fill="#EAEDF6"/>\n'
            f'{"".join(self.elements)}\n</svg>'
        )


def normalize_svg_for_figcraft(svg_text: str) -> str:
    cleaned = re.sub(r"<style>.*?</style>", "", svg_text, flags=re.DOTALL)

    def _replace_attr(match: re.Match[str]) -> str:
        attr, r, g, b, a = match.group(1), int(match.group(2)), int(match.group(3)), int(match.group(4)), float(match.group(5))
        hex_col = f"#{r:02X}{g:02X}{b:02X}"
        op_attr = "fill-opacity" if attr == "fill" else "stroke-opacity"
        return f'{attr}="{hex_col}" {op_attr}="{a:.3f}"'

    return re.sub(
        r'(fill|stroke)="rgba\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*([0-9.]+)\s*\)"',
        _replace_attr,
        cleaned,
    )


def draw_icon(b: EditorialBoard, kind: str, cx: float, cy: float, size: float = 16,
              primary: str = "#2D358A", secondary: str = "#A5B4FC", opacity: float = 1.0) -> None:
    """100% Custom Vector Duotone Icons — ZERO OS emojis."""
    s = size / 24.0
    b.group_open(transform=f"translate({cx} {cy}) scale({s})", opacity=opacity)
    if kind == "flame":
        b.path("M0 -11 C4 -6 9 -3 9 3 C9 8 5 11 0 11 C-5 11 -9 8 -9 3 C-9 -1 -6 -5 -3 -7 C-3 -4 -1 -3 0 -5 C1 -7 0 -9 0 -11 Z",
               fill=primary)
        b.path("M0 -1 C2 2 4 4 4 6.5 C4 9 2 10.5 0 10.5 C-2 10.5 -4 9 -4 6.5 C-4 4 -2 2 0 -1 Z", fill=secondary)
    elif kind == "star":
        b.path("M0 -10.5 L3.1 -3.4 L10.6 -2.6 L5.0 2.5 L6.5 10.0 L0 6.2 L-6.5 10.0 L-5.0 2.5 L-10.6 -2.6 L-3.1 -3.4 Z",
               fill=primary)
        b.path("M0 -10.5 L3.1 -3.4 L0 6.2 Z", fill=secondary, opacity=0.45)
    elif kind == "sparkle":
        b.path("M0 -11 L2.6 -2.6 L11 0 L2.6 2.6 L0 11 L-2.6 2.6 L-11 0 L-2.6 -2.6 Z", fill=primary)
        b.circle(7, -7, 2.2, secondary)
    elif kind == "shield":
        b.path("M0 -10.5 L9 -7 L9 0.5 C9 6 4.8 9.8 0 11.5 C-4.8 9.8 -9 6 -9 0.5 L-9 -7 Z", fill=primary)
        b.path("M-3.8 0.5 L-1 3.4 L4.2 -2.4", stroke="#FFFFFF", stroke_w=2.4)
    elif kind == "clock":
        b.circle(0, 0, 9.5, secondary, stroke=primary, stroke_w=2.1)
        b.path("M0 -5.5 L0 0.5 L4 3", stroke=primary, stroke_w=2.2)
    elif kind == "plane":
        b.path("M-10 3 L-2 -1 L-5 -9 L-2 -10 L3 -2 L9 -4 C11 -4.5 12 -2 10 -1 L4 2.5 L7 9.5 L4 10.5 L0 4 L-6 6.5 L-8 4.5 Z",
               fill=primary)
    elif kind == "food":
        b.path("M-9 -1 L9 -1 C9 5.5 5 9.5 0 9.5 C-5 9.5 -9 5.5 -9 -1 Z", fill=primary)
        b.path("M-4 -4 Q-4 -8 -2 -9 M1 -4 Q1 -8 3 -9", stroke=secondary, stroke_w=2.0)
        b.rect(-6, 9, 12, 2.2, primary, 1.1)
    elif kind == "paw":
        b.ellipse(0, 3.5, 5.5, 4.6, primary)
        b.circle(-6.5, -3.5, 2.6, secondary)
        b.circle(-2.3, -7, 2.6, secondary)
        b.circle(2.5, -7, 2.6, secondary)
        b.circle(6.7, -3.5, 2.6, secondary)
    elif kind == "code":
        b.path("M-4.5 -5.5 L-9.5 0 L-4.5 5.5", stroke=primary, stroke_w=2.4)
        b.path("M4.5 -5.5 L9.5 0 L4.5 5.5", stroke=primary, stroke_w=2.4)
        b.path("M2 -7 L-2 7", stroke=secondary, stroke_w=2.2)
    elif kind == "cards":
        b.rect(-9, -6.5, 13, 15, secondary, 3, transform="rotate(-10 -2 1)")
        b.rect(-4, -8, 13, 15, primary, 3, transform="rotate(8 2 -1)")
    elif kind == "target":
        b.circle(0, 0, 9.5, "none", stroke=primary, stroke_w=2.0)
        b.circle(0, 0, 5.5, secondary, stroke=primary, stroke_w=1.8)
        b.circle(0, 0, 2.2, primary)
    elif kind == "speaker":
        b.path("M-9 -3.5 L-4 -3.5 L1.5 -8 L1.5 8 L-4 3.5 L-9 3.5 Z", fill=primary)
        b.path("M5 -3.5 Q8.5 0 5 3.5", stroke=secondary, stroke_w=2.2)
        b.path("M7.5 -6.5 Q12.5 0 7.5 6.5", stroke=primary, stroke_w=2.0)
    elif kind == "mic":
        b.rect(-3.6, -9.5, 7.2, 12, primary, 3.6)
        b.path("M-7 0 A7 7 0 0 0 7 0", stroke=secondary, stroke_w=2.1)
        b.path("M0 7 L0 10.5 M-4 10.5 L4 10.5", stroke=primary, stroke_w=2.1)
    elif kind == "chart":
        b.rect(-8.5, 1, 4.2, 8.5, secondary, 1.5)
        b.rect(-2.1, -4.5, 4.2, 14, primary, 1.5)
        b.rect(4.3, -9, 4.2, 18.5, primary, 1.5)
    elif kind == "trophy":
        b.path("M-6.5 -9 L6.5 -9 L5.5 -1 C5 3 2.5 5 0 5 C-2.5 5 -5 3 -5.5 -1 Z", fill=primary)
        b.path("M-6.5 -7 L-10 -7 C-10 -3 -8.5 -1.5 -5.8 -1.5 M6.5 -7 L10 -7 C10 -3 8.5 -1.5 5.8 -1.5",
               stroke=secondary, stroke_w=1.8)
        b.rect(-1.8, 4.5, 3.6, 4.2, primary, 1)
        b.rect(-5.5, 8.5, 11, 2.5, primary, 1.2)
    elif kind == "book":
        b.rect(-9.5, -7.5, 9, 15, secondary, 2, stroke=primary, stroke_w=1.6)
        b.rect(0.5, -7.5, 9, 15, primary, 2)
        b.path("M3 -3 L7 -3 M3 1 L7 1", stroke="#FFFFFF", stroke_w=1.5)
    elif kind == "edit":
        b.path("M-8 8 L-6.5 2 L4 -8.5 L8.5 -4 L-2 6.5 Z", fill=primary)
        b.path("M2.2 -6.7 L6.7 -2.2", stroke="#FFFFFF", stroke_w=1.8)
    elif kind == "eye":
        b.path("M-10.5 0 Q0 -8.5 10.5 0 Q0 8.5 -10.5 0 Z", fill=secondary, stroke=primary, stroke_w=1.9)
        b.circle(0, 0, 3.4, primary)
    elif kind == "share":
        b.path("M0 -9 L0 3.5 M-4.5 -4.5 L0 -9 L4.5 -4.5", stroke=primary, stroke_w=2.3)
        b.path("M-8 2 L-8 8 C-8 9.2 -7 10 -5.8 10 L5.8 10 C7 10 8 9.2 8 8 L8 2", stroke=secondary, stroke_w=2.2)
    elif kind == "lock":
        b.path("M-5 -1 L-5 -5 A5 5 0 0 1 5 -5 L5 -1", stroke=secondary, stroke_w=2.2)
        b.rect(-8, -1.5, 16, 11.5, primary, 3.2)
        b.circle(0, 4, 1.7, "#FFFFFF")
    elif kind == "check":
        b.path("M-7 0.5 L-2 5.5 L7.5 -4.5", stroke=primary, stroke_w=2.8)
    elif kind == "swap":
        b.path("M-8 -3.5 L6 -3.5 M2.5 -7 L6.5 -3.5 L2.5 0", stroke=primary, stroke_w=2.1)
        b.path("M8 3.5 L-6 3.5 M-2.5 0 L-6.5 3.5 L-2.5 7", stroke=secondary, stroke_w=2.1)
    elif kind == "search":
        b.circle(-1.5, -1.5, 6.8, "none", stroke=primary, stroke_w=2.2)
        b.path("M3.6 3.6 L9 9", stroke=secondary, stroke_w=2.4)
    elif kind == "bulb":
        b.circle(0, -2.5, 6.5, secondary, stroke=primary, stroke_w=1.8)
        b.rect(-3.2, 4.5, 6.4, 4.5, primary, 1.6)
    elif kind == "brain":
        b.ellipse(-3.5, -1, 5, 7, primary)
        b.ellipse(3.5, -1, 5, 7, secondary)
        b.path("M0 -7.5 L0 6.5", stroke="#FFFFFF", stroke_w=1.4)
    b.group_close()


def draw_medallion(b: EditorialBoard, cx: float, cy: float, r: float, tier: str, icon_kind: str) -> None:
    """3D Metallic / Glass Achievement Medallion with specular sheen stripe."""
    grads = {
        "gold": ("url(#med_gold)", "#FEF08A", "#92400E"),
        "emerald": ("url(#med_emerald)", "#CCFBF1", "#064E3B"),
        "coral": ("url(#med_coral)", "#FFE4E6", "#881337"),
        "locked": ("url(#med_silver)", "#E2E8F0", "#475569"),
    }
    fill, rim, dark = grads[tier]
    # Outer metallic bezel
    b.circle(cx, cy + 2, r, dark, opacity=0.22)
    b.circle(cx, cy, r, fill, stroke=rim, stroke_w=1.8)
    # Recessed inner coin
    b.circle(cx, cy, r * 0.78, "rgba(255,255,255,0.22)", stroke="rgba(255,255,255,0.5)", stroke_w=1)
    # Diagonal specular gloss
    b.clip_open(f"med_{int(cx)}_{int(cy)}", cx - r, cy - r, r * 2, r * 2, r)
    b.path(f"M{cx-r} {cy+r*0.2} L{cx+r*0.2} {cy-r} L{cx+r*0.7} {cy-r} L{cx-r*0.4} {cy+r} Z",
           fill="#FFFFFF", opacity=0.28)
    b.clip_close()
    draw_icon(b, icon_kind, cx, cy, size=r * 1.05, primary="#FFFFFF", secondary="rgba(255,255,255,0.85)",
              opacity=1.0 if tier != "locked" else 0.7)


def draw_lexi_mascot(b: EditorialBoard, cx: float, cy: float, scale: float = 1.0, mood: str = "happy") -> None:
    """Refined minimalist geometric spirit owl ('Lexi') with studio shading."""
    b.group_open(transform=f"translate({cx} {cy}) scale({scale})")
    aura = {"happy": "#C7D2FE", "cheering": "#FDE68A", "encouraging": "#FBCFE8", "proud": "#A7F3D0"}.get(mood, "#C7D2FE")
    b.circle(0, 2, 29, aura, opacity=0.35)
    b.path("M-19 -12 L-15 -26 L-5 -18 Z", fill="#3730A3")
    b.path("M19 -12 L15 -26 L5 -18 Z", fill="#3730A3")
    b.ellipse(0, 2, 22, 21, "url(#violet_accent)")
    b.ellipse(-6, -8, 9, 5, "#FFFFFF", opacity=0.18, transform="rotate(-20 -6 -8)")
    b.ellipse(0, 11.5, 12.5, 9.2, "#F5F3FF", opacity=0.92)
    b.ellipse(0, -2, 15.5, 9.8, "#FFFFFF", opacity=0.97)
    if mood == "cheering":
        b.path("M-9.5 -2 Q-5.5 -6.5 -1.8 -2", stroke="#1B204A", stroke_w=2.3)
        b.path("M1.8 -2 Q5.5 -6.5 9.5 -2", stroke="#1B204A", stroke_w=2.3)
    elif mood == "proud":
        b.circle(-5.8, -2, 2.9, "#1B204A")
        b.circle(5.8, -2, 2.9, "#1B204A")
        b.circle(-4.8, -3.1, 1.0, "#FFFFFF")
        b.circle(6.8, -3.1, 1.0, "#FFFFFF")
        b.path("M-8.5 -21 L-5.5 -29 L0 -24 L5.5 -29 L8.5 -21 Z", fill="#FBBF24", stroke="#D97706", stroke_w=0.8)
    else:
        b.circle(-5.8, -2, 3.0, "#1B204A")
        b.circle(5.8, -2, 3.0, "#1B204A")
        b.circle(-4.7, -3.2, 1.1, "#FFFFFF")
        b.circle(6.9, -3.2, 1.1, "#FFFFFF")
    b.path("M-3.2 2.8 L0 7.2 L3.2 2.8 Z", fill="#F59E0B")
    b.ellipse(-11.5, 2, 3, 1.6, "#FB7185", opacity=0.55)
    b.ellipse(11.5, 2, 3, 1.6, "#FB7185", opacity=0.55)
    if mood in ("happy", "cheering", "proud"):
        b.path("M21 -20 L22.3 -15.5 L27 -14.2 L22.3 -12.9 L21 -8.4 L19.7 -12.9 L15 -14.2 L19.7 -15.5 Z", fill="#FBBF24")
    b.group_close()


class PhoneV2:
    def __init__(self, board: EditorialBoard, x: float, y: float, sid: str, code: str, badge: str,
                 pillar: str, ambient: bool = True) -> None:
        self.b = board
        self.x = x
        self.y = y
        self.w = 393
        self.h = 852
        self.sid = sid
        self.bg = "#F5F6FB"
        self.surface = "#FFFFFF"
        self.container = "#EEF0F7"
        self.ink = "#141838"
        self.muted = "#5D657E"
        self.brand = "#2D358A"
        self.violet = "#6D28D9"
        self.teal = "#0D9488"
        self.amber = "#D97706"
        self.coral = "#E11D48"

        self._draw_shell(code, badge, pillar, ambient)

    def _draw_shell(self, code: str, badge: str, pillar: str, ambient: bool) -> None:
        self.b.rect(self.x, self.y - 34, 96, 22, "url(#obsidian_brand)", 6)
        self.b.text(self.x + 48, self.y - 19, code, 10, "#FFFFFF", 800, anchor="middle", latin_display=True)

        self.b.rect(self.x + 102, self.y - 34, 140, 22, "#E4E7F5", 6)
        self.b.text(self.x + 172, self.y - 19, badge, 9.6, self.brand, 700, anchor="middle")

        self.b.rect(self.x + 248, self.y - 34, 145, 22, "#FEF3C7", 6)
        self.b.text(self.x + 320.5, self.y - 19, pillar, 9.4, "#B45309", 700, anchor="middle")

        self.b.rect(self.x - 4, self.y - 4, self.w + 8, self.h + 8, "#C9D0E0", 48, filter_id="phone_elev")
        self.b.rect(self.x, self.y, self.w, self.h, self.bg, 44, stroke="#C1C9DC", stroke_w=1.8)

        if ambient:
            self.b.clip_open(f"v2amb_{self.sid}", self.x + 1, self.y + 1, self.w - 2, self.h - 2, 43)
            self.b.rect(self.x, self.y, self.w, 260, "url(#ceramic_wash)")
            self.b.circle(self.x + 345, self.y + 38, 120, "#C7D2FE", opacity=0.16)
            self.b.circle(self.x + 42, self.y + 84, 96, "#DDD6FE", opacity=0.14)
            self.b.clip_close()

    def draw_status_bar(self, dark_text: bool = True) -> None:
        fg = self.ink if dark_text else "#FFFFFF"
        self.b.text(self.x + 36, self.y + 25, "09:41", 12.8, fg, 700, anchor="middle", latin_display=True)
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

    def draw_liquid_dock(self, active_tab: int = 1) -> None:
        """iOS 26 Liquid Glass 4-Tab Floating Pill Dock with crisp specular top rim."""
        ny = self.y + self.h - 76
        self.b.rect(self.x + 18, ny, self.w - 36, 58, "rgba(255,255,255,0.88)", 29,
                    stroke="#FFFFFF", stroke_w=1.6, filter_id="dock_elev")
        self.b.path(f"M{self.x+46} {ny+1.5} L{self.x+self.w-46} {ny+1.5}", stroke="#FFFFFF", stroke_w=1.8)
        tabs = ["หมวดหมู่", "เรียนรู้", "ร้านค้า", "ตั้งค่า"]
        dw = self.w - 36
        tw = dw / len(tabs)
        for idx, lbl in enumerate(tabs):
            tx = self.x + 18 + idx * tw + tw / 2
            is_act = idx == active_tab
            col = self.brand if is_act else self.muted
            if is_act:
                self.b.rect(tx - 33, ny + 6, 66, 46, "#ECEFFA", 23, stroke="#FFFFFF", stroke_w=1.1)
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
                   right_bg: str = "#ECEFFA", right_fg: str = "#2D358A",
                   dark: bool = False) -> None:
        bg = "rgba(255,255,255,0.12)" if dark else "rgba(255,255,255,0.88)"
        bd = "rgba(255,255,255,0.26)" if dark else "#FFFFFF"
        fg = "#FFFFFF" if dark else self.ink
        self.b.rect(self.x + 16, self.y + 52, 361, 46, bg, 18, stroke=bd, stroke_w=1.3,
                    filter_id="none" if dark else "card_elev")
        self.b.circle(self.x + 39, self.y + 75, 14, "rgba(255,255,255,0.16)" if dark else self.container)
        self.b.path(f"M{self.x+42} {self.y+70} L{self.x+36} {self.y+75} L{self.x+42} {self.y+80}", stroke=fg, stroke_w=2)
        self.b.text(self.x + 196.5, self.y + 80, title, 13.8, fg, 800, anchor="middle")
        if right_pill:
            pw = max(64, len(right_pill) * 6.8 + 20)
            self.b.rect(self.x + 367 - pw, self.y + 62, pw, 26, right_bg, 13)
            self.b.text(self.x + 367 - pw / 2, self.y + 79, right_pill, 10, right_fg, 800, anchor="middle")

    def tactile_btn(self, bx: float, by: float, bw: float, bh: float, label: str,
                    fill: str, lip: str, fg: str = "#FFFFFF", size: float = 13.5, radius: float = 16) -> None:
        self.b.rect(bx, by + 4, bw, bh, lip, radius)
        self.b.rect(bx, by, bw, bh, fill, radius)
        self.b.path(f"M{bx+radius} {by+1.2} L{bx+bw-radius} {by+1.2}", stroke="#FFFFFF", stroke_w=1.1, opacity=0.32)
        self.b.text(bx + bw / 2, by + bh / 2 + 4.8, label, size, fg, 800, anchor="middle")


# ==============================================================================
# ROW 1: AUTH & 60-30-10 EDITORIAL BENTO HOME
# ==============================================================================

def draw_01_login(p: PhoneV2) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()

    b.specular_card(x + 62, y + 54, 269, 28, 14, fill="rgba(255,255,255,0.88)")
    draw_icon(b, "sparkle", x + 84, y + 68, 13, p.brand, "#818CF8")
    b.text(x + 204, y + 72, "FSRS 5-Level · ไร้โฆษณา 100%", 10, p.brand, 800, anchor="middle")

    draw_lexi_mascot(b, x + 196.5, y + 146, scale=1.22, mood="happy")
    b.text(x + 196.5, y + 218, "LexiQuest", 32, p.ink, 900, anchor="middle", letter_spacing=-0.6, latin_display=True)
    b.text(x + 196.5, y + 241, "จำคำศัพท์ได้นานขึ้น ด้วยระบบแรงจูงใจยุคใหม่", 11.8, p.muted, 500, anchor="middle")

    b.specular_card(x + 20, y + 268, 353, 284, 28)
    b.text(x + 196.5, y + 302, "เข้าสู่ระบบบัญชีผู้เรียน", 15.8, p.ink, 900, anchor="middle")
    b.text(x + 196.5, y + 322, "ซิงค์คลังคำศัพท์ ระดับความจำ และสตรีคอัตโนมัติ", 10.8, p.muted, 500, anchor="middle")

    b.text(x + 38, y + 352, "อีเมลผู้ใช้งาน", 10.8, p.muted, 700)
    b.rect(x + 36, y + 360, 321, 44, p.container, 14)
    b.text(x + 50, y + 387, "natapong@kmutnb.ac.th", 12.6, p.ink, 600, latin_display=True)

    b.text(x + 38, y + 424, "รหัสผ่าน", 10.8, p.muted, 700)
    b.rect(x + 36, y + 432, 321, 44, p.container, 14)
    b.text(x + 50, y + 459, "••••••••••••", 12.6, p.ink, 600)

    p.tactile_btn(x + 36, y + 492, 321, 46, "เข้าสู่ระบบ  →", "url(#obsidian_brand)", "#0A0D22", size=14)

    b.path(f"M{x+46} {y+584} L{x+148} {y+584}", stroke="#CBD5E1", stroke_w=1)
    b.text(x + 196.5, y + 588, "ยังไม่มีบัญชี?", 11, p.muted, 600, anchor="middle")
    b.path(f"M{x+245} {y+584} L{x+347} {y+584}", stroke="#CBD5E1", stroke_w=1)

    b.specular_card(x + 24, y + 606, 345, 48, 16, fill="#ECEFFA")
    b.text(x + 196.5, y + 635, "สมัครสมาชิกใหม่ (2 ขั้นตอน)", 13, p.brand, 800, anchor="middle")
    b.text(x + 196.5, y + 682, "ยังไม่ได้ยืนยันอีเมล? ตรวจสอบสถานะที่นี่", 11.2, p.muted, 600, anchor="middle")

    b.clip_open("v2_login_sec", x + 24, y + 712, 345, 90, 22)
    b.rect(x + 24, y + 712, 345, 90, "url(#obsidian_brand)", 22, filter_id="indigo_elev")
    b.circle(x + 332, y + 738, 44, "#6366F1", opacity=0.22)
    b.clip_close()
    draw_icon(b, "lock", x + 48, y + 740, 15, "#FFFFFF", "#93C5FD")
    b.text(x + 64, y + 744, "ปลอดภัยและทำงานออฟไลน์ได้", 11.6, "#FFFFFF", 800)
    b.text(x + 42, y + 766, "• ทบทวน Golden Time และ FSRS 5 ระดับได้แม้ไม่มีเน็ต", 10, "#CBD5E1", 500)
    b.text(x + 42, y + 785, "• ซิงค์ข้อมูลคะแนนวิจัยและรางวัลบนคลาวด์อัตโนมัติ", 10, "#6EE7B7", 600)


def draw_02_register(p: PhoneV2) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("สมัครสมาชิกใหม่", "ขั้นที่ 1/2", "#ECEFFA", p.brand)

    b.rect(x + 24, y + 114, 345, 6, "#E2E8F0", 3)
    b.rect(x + 24, y + 114, 172, 6, "url(#sapphire_cta)", 3)

    b.text(x + 24, y + 154, "สร้างบัญชีผู้เรียน", 21, p.ink, 900)
    b.text(x + 24, y + 176, "เริ่มต้นสะสมคลังคำศัพท์ A1 และสตรีคส่วนตัว", 11.8, p.muted, 500)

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

    p.tactile_btn(x + 24, y + 530, 345, 50, "ส่งลิงก์ยืนยันทางอีเมล  →", "url(#obsidian_brand)", "#0A0D22")

    b.specular_card(x + 24, y + 598, 345, 46, 16)
    b.text(x + 196.5, y + 626, "มีบัญชีอยู่แล้ว? กลับไปเข้าสู่ระบบ", 12.5, p.muted, 700, anchor="middle")

    b.specular_card(x + 24, y + 670, 345, 114, 22, fill="#ECEFFA")
    draw_lexi_mascot(b, x + 76, y + 727, scale=0.80, mood="happy")
    b.text(x + 124, y + 714, "สวัสดี เราชื่อ Lexi", 13.5, p.brand, 900)
    b.text(x + 124, y + 736, "จะคอยเตือนช่วง Golden Time", 10.8, p.ink, 600)
    b.text(x + 124, y + 754, "และฉลองทุกครั้งที่จำคำศัพท์ได้แม่น!", 10.8, p.muted, 500)


def draw_03_verify_email(p: PhoneV2) -> None:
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
    b.text(x + 196.5, y + 386, "กดลิงก์ในอีเมลเพื่อปลดล็อก Golden Time", 11.4, p.muted, 500, anchor="middle")
    b.text(x + 196.5, y + 404, "และเริ่มสะสมแต้ม · ดาว · ภารกิจรายวัน", 11.4, p.muted, 500, anchor="middle")

    b.rect(x + 42, y + 428, 309, 52, "#FEF3C7", 15)
    draw_icon(b, "clock", x + 82, y + 448, 13, "#B45309", "#FDE68A")
    b.text(x + 204, y + 451, "สถานะ: รอการกดลิงก์ยืนยัน", 11.2, "#B45309", 800, anchor="middle")
    b.text(x + 196.5, y + 469, "ส่งลิงก์ใหม่ได้อีกใน 00:45 วินาที", 10, "#92400E", 600, anchor="middle")

    p.tactile_btn(x + 24, y + 532, 345, 52, "ฉันยืนยันอีเมลแล้ว — ไปต่อ  →", "url(#teal_accent)", "#065F46")
    b.specular_card(x + 24, y + 602, 345, 46, 16)
    b.text(x + 196.5, y + 630, "ส่งอีเมลยืนยันใหม่อีกครั้ง", 12.6, p.brand, 700, anchor="middle")
    b.text(x + 196.5, y + 680, "กลับสู่หน้าเข้าสู่ระบบ", 11.6, p.muted, 600, anchor="middle")


def draw_04_ios_widget_home(p: PhoneV2) -> None:
    """60-30-10 Editorial Bento: Golden Time is the SOLE warm hero; Tinted Glass secondary cards."""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()

    # Clean Minimal Header (Lexi + Greeting + Vector Pills)
    draw_lexi_mascot(b, x + 42, y + 79, scale=0.64, mood="happy")
    b.text(x + 76, y + 72, "สวัสดี, ณฐพงษ์", 18.5, p.ink, 900)
    b.rect(x + 76, y + 80, 128, 20, "#E4E7F5", 10)
    b.text(x + 140, y + 93.5, "Lv.4 · 420 / 500 XP", 9.6, p.brand, 800, anchor="middle", latin_display=True)

    b.specular_card(x + 266, y + 56, 111, 24, 12, fill="#FFF1F2")
    draw_icon(b, "flame", x + 283, y + 68, 12.5, p.coral, "#FDE68A")
    b.text(x + 332, y + 72, "5 วัน", 10, p.coral, 800, anchor="middle")

    b.specular_card(x + 266, y + 84, 53, 21, 10.5, fill="#FFFFFF")
    draw_icon(b, "star", x + 280, y + 94.5, 10.5, "#D97706", "#FEF08A")
    b.text(x + 301, y + 98, "53", 9.8, p.ink, 800, anchor="middle", latin_display=True)

    b.specular_card(x + 324, y + 84, 53, 21, 10.5, fill="#FFFFFF")
    draw_icon(b, "sparkle", x + 338, y + 94.5, 10.5, p.teal, "#99F6E4")
    b.text(x + 359, y + 98, "3", 9.8, p.ink, 800, anchor="middle", latin_display=True)

    # 4×2 SOLE WARM HERO: GOLDEN TIME WIDGET
    b.clip_open("v2_gt_hero", x + 16, y + 120, 361, 166, 28)
    b.rect(x + 16, y + 120, 361, 166, "url(#golden_focal)", 28, filter_id="hero_elev")
    b.circle(x + 344, y + 150, 88, "#FFFFFF", opacity=0.16)
    b.circle(x + 56, y + 286, 76, "#C2410C", opacity=0.18)
    b.clip_close()
    b.path(f"M{x+44} {y+121.5} L{x+349} {y+121.5}", stroke="#FFFFFF", stroke_w=1.4, opacity=0.5)

    b.rect(x + 34, y + 138, 146, 22, "rgba(255,255,255,0.26)", 11)
    draw_icon(b, "clock", x + 48, y + 149, 12, "#FFFFFF", "rgba(255,255,255,0.35)")
    b.text(x + 114, y + 153, "GOLDEN TIME", 9.6, "#FFFFFF", 800, anchor="middle", latin_display=True)

    b.text(x + 34, y + 190, "7 คำกำลังจะลืม", 24, "#FFFFFF", 900)
    b.text(x + 34, y + 212, "ทบทวนตอนนี้จำแม่น 2 เท่า · ใช้เวลา ~2 นาที", 11, "#FFF7ED", 600)

    b.rect(x + 34, y + 228, 148, 40, "#FFFFFF", 20)
    b.text(x + 108, y + 252, "ทวนเลยตอนนี้  →", 12, "#C2410C", 900, anchor="middle")

    b.rect(x + 286, y + 150, 74, 74, "rgba(255,255,255,0.22)", 22, stroke="rgba(255,255,255,0.45)")
    b.text(x + 323, y + 188, "7", 34, "#FFFFFF", 900, anchor="middle", latin_display=True)
    b.text(x + 323, y + 210, "รอทวน", 9.6, "#FFF7ED", 700, anchor="middle")

    # 2×2 BENTO ROW: Ceramic White FSRS Widget + Obsidian-Indigo Quest Widget
    b.specular_card(x + 16, y + 302, 174, 192, 26)
    b.text(x + 32, y + 328, "ความจำ FSRS", 12.2, p.ink, 900)
    b.text(x + 32, y + 344, "48 คำ · WMR 68%", 9.6, p.muted, 500, latin_display=True)
    bx = x + 31
    for lbl, cnt, bh, col in [("L1", 10, 24, "#CBD5E1"), ("L2", 6, 36, "#FB7185"),
                              ("L3", 10, 56, "#FBBF24"), ("L4", 12, 74, "url(#bar_indigo)"), ("L5", 10, 62, "url(#bar_teal)")]:
        b.text(bx + 11, y + 448 - bh - 6, str(cnt), 9.2, p.ink, 800, anchor="middle", latin_display=True)
        b.rect(bx, y + 448 - bh, 22, bh, col, 7)
        b.text(bx + 11, y + 467, lbl, 9.2, p.muted, 700, anchor="middle", latin_display=True)
        bx += 30

    b.clip_open("v2_home_quest", x + 203, y + 302, 174, 192, 26)
    b.rect(x + 203, y + 302, 174, 192, "url(#obsidian_brand)", 26, filter_id="indigo_elev")
    b.circle(x + 356, y + 326, 52, "#6366F1", opacity=0.26)
    b.clip_close()
    b.text(x + 219, y + 328, "ภารกิจรายวัน", 12.2, "#FFFFFF", 800)
    b.text(x + 219, y + 344, "ครบรับ +25 แต้ม", 9.6, "#CBD5E1", 500)

    b.circle(x + 250, y + 388, 24, "none", stroke="rgba(255,255,255,0.16)", stroke_w=5.5)
    b.circle(x + 250, y + 388, 24, "none", stroke="url(#ring_aqua)", stroke_w=5.5,
             stroke_dash="100, 155", transform=f"rotate(-90 {x+250} {y+388})")
    b.text(x + 250, y + 393, "2/3", 12, "#FFFFFF", 900, anchor="middle", latin_display=True)
    b.text(x + 286, y + 383, "เหลืออีก 1", 11, "#FFFFFF", 800)
    b.text(x + 286, y + 399, "ทวน 5 คำ", 9.6, "#6EE7B7", 700)

    b.rect(x + 219, y + 428, 142, 48, "rgba(255,255,255,0.10)", 14)
    draw_icon(b, "shield", x + 236, y + 452, 16, "#38BDF8", "#FFFFFF")
    b.text(x + 252, y + 448, "โล่กันสตรีค: 1", 10.2, "#FFFFFF", 800)
    b.text(x + 252, y + 464, "ดูภารกิจ & เหรียญ", 9, "#CBD5E1", 500)

    # TINTED GLASS SECONDARY MODE CARDS (Calm 60-30-10!)
    b.specular_card(x + 16, y + 510, 174, 84, 22, fill="#FFFFFF")
    b.rect(x + 28, y + 526, 44, 44, "#F3E8FF", 15)
    draw_icon(b, "cards", x + 50, y + 548, 20, p.violet, "#C4B5FD")
    b.text(x + 82, y + 543, "Flashcard เร็ว", 11.8, p.ink, 900)
    b.text(x + 82, y + 561, "ปัดการ์ด · ~1 นาที", 9.6, p.muted, 500)
    b.text(x + 82, y + 577, "เริ่มเลย →", 9.4, p.violet, 800)

    b.specular_card(x + 203, y + 510, 174, 84, 22, fill="#FFFFFF")
    b.rect(x + 215, y + 526, 44, 44, "#ECFDF5", 15)
    draw_icon(b, "target", x + 237, y + 548, 20, p.teal, "#99F6E4")
    b.text(x + 269, y + 543, "ฝึก 4 ทักษะ", 11.8, p.ink, 900)
    b.text(x + 269, y + 561, "ครบทุกด้าน · ~3 น.", 9.6, p.muted, 500)
    b.text(x + 269, y + 577, "เริ่มเลย →", 9.4, p.teal, 800)

    # Clean Wallpaper & Analytics Strips
    b.specular_card(x + 16, y + 610, 361, 66, 20)
    b.rect(x + 28, y + 621, 44, 44, "url(#wp_sunset)", 14)
    b.text(x + 84, y + 639, "วอลเปเปอร์: Sunset Aurora", 11.8, p.ink, 800)
    b.text(x + 84, y + 657, "แสดงบนหน้า Quiz · ขาดวันหัก -1 แต้ม", 9.8, p.muted, 500)
    b.rect(x + 292, y + 629, 70, 28, "#ECEFFA", 14)
    b.text(x + 327, y + 647, "สถิติ →", 10.2, p.brand, 800, anchor="middle")

    b.specular_card(x + 16, y + 688, 361, 64, 20, fill="#FFFFFF")
    b.rect(x + 28, y + 700, 40, 40, "#ECEFFA", 13)
    draw_icon(b, "chart", x + 48, y + 720, 18, p.brand, "#818CF8")
    b.text(x + 80, y + 716, "ความก้าวหน้า 7 วัน: ต่อเนื่อง 5/7 วัน", 11.4, p.ink, 800)
    b.text(x + 80, y + 734, "WMR 68%  ·  SCR 92%  ·  ความแม่นยำ 84%", 9.8, p.muted, 600, latin_display=True)

    p.draw_liquid_dock(active_tab=1)


# ==============================================================================
# ROW 2: PERSONALIZED VOCAB STUDIO & WORD DETAIL
# ==============================================================================

def draw_05_categories(p: PhoneV2) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()

    b.specular_card(x + 16, y + 54, 266, 44, 22)
    draw_icon(b, "search", x + 38, y + 76, 15, p.muted, "#94A3B8")
    b.text(x + 56, y + 81, "ค้นหาหมวดหมู่คำศัพท์...", 11.6, p.muted, 500)

    b.rect(x + 290, y + 54, 87, 44, "url(#obsidian_brand)", 22)
    b.text(x + 333.5, y + 80, "+ เพิ่มหมวด", 11, "#FFFFFF", 800, anchor="middle")

    chips = [("ทั้งหมด (6)", True), ("เรียนแล้ว (3)", False), ("สร้างเอง (1)", False)]
    cx = x + 16
    for lbl, sel in chips:
        cw = len(lbl) * 7.2 + 24
        b.rect(cx, y + 112, cw, 30, "url(#obsidian_brand)" if sel else "#FFFFFF", 15,
               filter_id="none" if sel else "card_elev")
        b.text(cx + cw / 2, y + 131, lbl, 10.6, "#FFFFFF" if sel else p.ink, 700, anchor="middle")
        cx += cw + 8

    decks = [
        ("การท่องเที่ยว (Travel)", "สนามบิน โรงแรม การเดินทาง A1", "plane", "#EEF2FF", p.brand, "#818CF8", "12 คำ", "รอทวน 3", 9, 12),
        ("อาหาร (Food)", "เมนูอาหาร เครื่องดื่ม รสชาติ", "food", "#FEF3C7", "#D97706", "#FBBF24", "10 คำ", "รอทวน 2", 6, 10),
        ("สัตว์ (Animals)", "สัตว์เลี้ยงและสัตว์ป่าพื้นฐาน", "paw", "#ECFDF5", p.teal, "#5EEAD4", "10 คำ", "รอทวน 2", 4, 10),
        ("ศัพท์ไอทีของฉัน", "หมวดสร้างเอง · แก้ชื่อ/ลบได้", "code", "#F3E8FF", p.violet, "#C4B5FD", "6 คำ", "สร้างเอง", 2, 6),
    ]
    dy = y + 156
    for title, desc, ico, ibg, ifg, isec, cnt, badge, done, total in decks:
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
        for col in ["#0D9488", "#4F46E5", "#F59E0B", "#FB7185", "#CBD5E1"]:
            b.rect(seg_x, dy + 108, 30, 5.5, col, 2.8)
            seg_x += 34
        b.text(x + 200, dy + 114, f"{done}/{total}", 9.5, p.muted, 700, latin_display=True)

        b.rect(x + 236, dy + 93, 54, 28, p.container, 14)
        b.text(x + 263, dy + 111, "แก้ไข", 10.4, p.muted, 700, anchor="middle")
        b.rect(x + 296, dy + 93, 68, 28, ifg, 14)
        b.text(x + 330, dy + 111, "เปิด →", 10.4, "#FFFFFF", 800, anchor="middle")
        dy += 146

    p.draw_liquid_dock(active_tab=0)


def draw_06_vocab_list(p: PhoneV2) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("การท่องเที่ยว (12 คำ)", "เริ่มฝึก →", "#ECFDF5", p.teal)

    b.specular_card(x + 16, y + 110, 361, 42, 21)
    draw_icon(b, "search", x + 38, y + 131, 14.5, p.muted, "#94A3B8")
    b.text(x + 56, y + 136, "ค้นหาคำศัพท์ EN / TH หรือระดับ FSRS...", 11.2, p.muted, 500)

    b.rect(x + 16, y + 164, 174, 38, "url(#obsidian_brand)", 15)
    b.text(x + 103, y + 188, "+ เพิ่มคำศัพท์เอง", 11.6, "#FFFFFF", 800, anchor="middle")
    b.specular_card(x + 203, y + 164, 174, 38, 15, fill="#FFFFFF")
    draw_icon(b, "sparkle", x + 228, y + 183, 13, p.violet, "#C4B5FD")
    b.text(x + 298, y + 188, "ดึงชุดคำ A1 (API)", 11.4, p.violet, 800, anchor="middle")

    pos_colors = {"noun": ("#ECEFFA", p.brand), "verb": ("#ECFDF5", p.teal)}
    words = [
        ("airport", "/ˈeə.pɔːt/", "สนามบิน", "noun", 4, "ทวนอีก 6 วัน"),
        ("platform", "/ˈplæt.fɔːm/", "ชานชาลา", "noun", 3, "ทวนอีก 2 วัน"),
        ("ticket", "/ˈtɪk.ɪt/", "ตั๋วโดยสาร", "noun", 5, "จำแม่นถาวร"),
        ("travel", "/ˈtræv.əl/", "เดินทาง", "verb", 2, "Golden Time"),
        ("luggage", "/ˈlʌɡ.ɪdʒ/", "กระเป๋าเดินทาง", "noun", 1, "คำใหม่"),
    ]
    wy = y + 216
    for en, ipa, th, pos, lv, due in words:
        pbg, pfg = pos_colors.get(pos, ("#ECEFFA", p.brand))
        b.specular_card(x + 16, wy, 361, 108, 22)
        b.text(x + 32, wy + 29, en, 17, p.ink, 900, latin_display=True)
        b.rect(x + 118, wy + 13, 46, 20, pbg, 8)
        b.text(x + 141, wy + 26.5, pos, 9.6, pfg, 800, anchor="middle", latin_display=True)

        for di in range(5):
            b.circle(x + 180 + di * 10, wy + 23, 3.5, pfg if di < lv else "#E2E8F0")
        b.text(x + 232, wy + 26.5, f"Lv.{lv}", 9.5, pfg, 800, latin_display=True)

        b.text(x + 32, wy + 54, f"{th}  ·  {ipa}", 11.8, p.ink, 600)
        due_col = "#D97706" if due == "Golden Time" else p.muted
        b.text(x + 32, wy + 79, f"● {due}  ·  แตะดูรายละเอียด", 10, due_col, 700 if due == "Golden Time" else 500)

        b.circle(x + 274, wy + 31, 15, "#ECFDF5")
        draw_icon(b, "speaker", x + 274, wy + 31, 14, p.teal, "#5EEAD4")
        b.rect(x + 298, wy + 18, 66, 26, p.container, 10)
        b.text(x + 331, wy + 35, "แก้ไข", 10, p.brand, 700, anchor="middle")
        b.rect(x + 298, wy + 56, 66, 26, "#FFF1F2", 10)
        b.text(x + 331, wy + 73, "ลบ", 10, p.coral, 700, anchor="middle")
        wy += 120


def draw_07_word_detail(p: PhoneV2) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("รายละเอียดคำศัพท์", "Lv.4 ดี", "#ECEFFA", p.brand)

    b.clip_open("v2_wd_hero", x + 16, y + 112, 361, 186, 28)
    b.rect(x + 16, y + 112, 361, 186, "url(#obsidian_brand)", 28, filter_id="indigo_elev")
    b.circle(x + 344, y + 144, 78, "#6366F1", opacity=0.25)
    b.clip_close()

    b.rect(x + 34, y + 128, 54, 22, "rgba(255,255,255,0.18)", 11)
    b.text(x + 61, y + 143, "noun", 10.2, "#FFFFFF", 800, anchor="middle", latin_display=True)
    b.rect(x + 286, y + 128, 74, 22, "rgba(45,212,191,0.22)", 11)
    b.text(x + 323, y + 143, "A1 Travel", 9.8, "#99F6E4", 800, anchor="middle", latin_display=True)

    b.text(x + 196.5, y + 196, "air · port", 38, "#FFFFFF", 900, anchor="middle", letter_spacing=-0.5, latin_display=True)
    b.text(x + 196.5, y + 222, "/ˈeə.pɔːt/  ·  สนามบิน", 13.8, "#E0E7FF", 700, anchor="middle")

    for bx_s, lbl in [(x + 86, "เสียง US"), (x + 202, "เสียง UK")]:
        b.rect(bx_s, y + 244, 102, 34, "rgba(255,255,255,0.16)", 17)
        draw_icon(b, "speaker", bx_s + 24, y + 261, 13.5, "#FFFFFF", "#99F6E4")
        b.text(bx_s + 60, y + 265, lbl, 11, "#FFFFFF", 800, anchor="middle")

    b.specular_card(x + 16, y + 314, 361, 116, 24)
    b.text(x + 34, y + 340, "สถานะความจำ FSRS (ระดับ 4 / 5)", 12.6, p.ink, 900)
    b.rect(x + 266, y + 324, 94, 24, "#ECFDF5", 12)
    b.text(x + 313, y + 340, "อีก 6 วันทวน", 10, p.teal, 800, anchor="middle")
    gx = x + 34
    for lv, col, active in [(1, "#CBD5E1", True), (2, "#FB7185", True), (3, "#FBBF24", True),
                            (4, "#4F46E5", True), (5, "#0D9488", False)]:
        b.rect(gx, y + 358, 58, 11, col if active else "#E2E8F0", 5.5)
        b.text(gx + 29, y + 386, f"Lv.{lv}", 9.5, col if active else p.muted, 700, anchor="middle", latin_display=True)
        gx += 66
    b.text(x + 34, y + 412, "Stability 6.4d  ·  ถูกต่อเนื่อง 4 ครั้ง  ·  Recall 94%", 10, p.muted, 600, latin_display=True)

    b.specular_card(x + 16, y + 444, 361, 90, 22)
    b.text(x + 34, y + 470, "ตระกูลคำศัพท์ & รูปผัน (Lemma)", 12, p.ink, 800)
    lx = x + 34
    for wlbl, wbg, wfg in [("airport (n)", "#ECEFFA", p.brand), ("airports (pl)", "#F3E8FF", p.violet),
                           ("airline (n)", "#ECFDF5", p.teal)]:
        b.rect(lx, y + 484, 102, 34, wbg, 12)
        b.text(lx + 51, y + 505, wlbl, 10.6, wfg, 800, anchor="middle", latin_display=True)
        lx += 111

    b.specular_card(x + 16, y + 548, 361, 108, 22, fill="#FFFBEB")
    draw_icon(b, "bulb", x + 42, y + 572, 15, "#B45309", "#FDE68A")
    b.text(x + 58, y + 576, "ประโยคตัวอย่างระดับ A1 (Context)", 11.8, "#B45309", 800)
    b.text(x + 34, y + 607, "We arrive at the airport at 8 AM.", 14.5, p.ink, 800, latin_display=True)
    b.text(x + 34, y + 631, "พวกเราถึงสนามบินเวลา 8 โมงเช้า", 11.8, p.muted, 500)

    b.specular_card(x + 16, y + 670, 361, 52, 18, fill="#ECEFFA")
    draw_icon(b, "book", x + 42, y + 696, 16, p.brand, "#818CF8")
    b.text(x + 60, y + 700, "เปิดดูคำแปลเพิ่มเติมใน Longdo Dict", 12, p.brand, 800)
    b.text(x + 354, y + 701, "↗", 16, p.brand, 800, anchor="middle")

    p.tactile_btn(x + 16, y + 738, 361, 50, "ฝึกคำนี้ทันที (Flashcard / Quiz)  →", "url(#teal_accent)", "#065F46")


def draw_08_add_edit_import(p: PhoneV2) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("เพิ่ม / ดึงชุดคำศัพท์", "Travel")

    b.specular_card(x + 16, y + 110, 361, 44, 16, fill=p.container)
    b.rect(x + 20, y + 114, 176, 36, "url(#obsidian_brand)", 13)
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
    for lbl, cbg, cfg in [("noun", p.brand, "#FFFFFF"), ("verb", "#ECFDF5", p.teal),
                          ("adj", "#FEF3C7", "#D97706"), ("adv", "#F3E8FF", p.violet)]:
        b.rect(cx, y + 346, 76, 32, cbg, 10)
        b.text(cx + 38, y + 366, lbl, 11, cfg, 800, anchor="middle", latin_display=True)
        cx += 84
    b.text(x + 34, y + 404, "ตรวจคำซ้ำอัตโนมัติ  ·  รองรับ Offline A1 Template", 10, p.teal, 700)

    p.tactile_btn(x + 16, y + 436, 361, 48, "บันทึกคำศัพท์ลงหมวดหมู่  →", "url(#obsidian_brand)", "#0A0D22")

    draw_icon(b, "sparkle", x + 30, y + 514, 14, p.violet, "#C4B5FD")
    b.text(x + 44, y + 518, "แนะนำจาก Datamuse API (ติ๊กเพิ่มพร้อมกันได้)", 11.8, p.ink, 800)
    b.specular_card(x + 16, y + 530, 361, 186, 22)
    for idx, (en, th, pos, chk) in enumerate([
        ("luggage", "กระเป๋าเดินทาง", "noun", True),
        ("boarding", "การขึ้นเครื่อง", "noun", True),
        ("flight", "เที่ยวบิน", "noun", False),
    ]):
        iy = y + 544 + idx * 56
        b.rect(x + 30, iy, 333, 46, "#ECEFFA" if chk else p.container, 13)
        b.rect(x + 42, iy + 13, 20, 20, p.brand if chk else "#FFFFFF", 6)
        if chk:
            draw_icon(b, "check", x + 52, iy + 23, 12, "#FFFFFF", "#FFFFFF")
        b.text(x + 74, iy + 23, en, 13.2, p.ink, 800, latin_display=True)
        b.text(x + 74, iy + 39, f"{th} · {pos}", 10, p.muted, 500)

    b.specular_card(x + 16, y + 730, 361, 56, 18, fill="#ECEFFA")
    draw_icon(b, "book", x + 42, y + 758, 16, p.brand, "#818CF8")
    b.text(x + 58, y + 754, "เช็กคำอ่าน / ตัวอย่างเพิ่มใน Longdo Dict", 11.6, p.brand, 800)
    b.text(x + 58, y + 772, "timeout 5s + fallback ไป A1 Bank ออฟไลน์อัตโนมัติ", 9.6, p.muted, 500)


# ==============================================================================
# ROW 3: FLASHCARD SWIPE & PRACTICE ENTRY (DYNAMIC WALLPAPER SEED)
# ==============================================================================

def draw_09_practice_setup(p: PhoneV2) -> None:
    b, x, y = p.b, p.x, p.y
    b.clip_open("v2_s09", x + 1, y + 1, p.w - 2, p.h - 2, 43)
    b.rect(x, y, p.w, 175, "#111432", 0, opacity=0.46)
    b.clip_close()
    p.draw_status_bar(dark_text=False)

    b.specular_card(x + 1, y + 120, p.w - 2, 712, 32)
    b.rect(x + 170, y + 132, 52, 5, "#CBD5E1", 2.5)
    b.rect(x + 126, y + 838, 140, 4.5, "#94A3B8", 2.2)

    b.text(x + 24, y + 172, "ตั้งค่าก่อนเริ่มฝึกคำศัพท์", 18.5, p.ink, 900)
    b.text(x + 24, y + 194, "เลือกแหล่งคำศัพท์ หมวดหมู่ และรูปแบบการฝึก", 11, p.muted, 500)

    b.text(x + 24, y + 228, "1. แหล่งคำศัพท์", 12, p.ink, 800)
    for idx, (ttl, dsc, sel) in enumerate([
        ("คิว Golden Time (FSRS แนะนำ)", "7 คำที่กำลังจะลืม · ประหยัดเวลารอบทวน 30%", True),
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
        b.rect(x + 24, cy, 345, 46, "#ECFDF5" if sel else p.container, 14,
               stroke=p.teal if sel else "none", stroke_w=1.4)
        b.text(x + 40, cy + 21, cname, 12.2, p.ink, 800)
        b.text(x + 40, cy + 37, ccnt, 9.8, p.teal if sel else p.muted, 600)
        if sel:
            b.rect(x + 298, cy + 11, 56, 24, p.teal, 12)
            b.text(x + 326, cy + 27, "เลือกอยู่", 9.6, "#FFFFFF", 800, anchor="middle")

    b.text(x + 24, y + 586, "3. เลือกโหมดการฝึก (ประมาณเวลา)", 12, p.ink, 800)
    b.rect(x + 24, y + 598, 166, 110, "url(#obsidian_brand)", 22, filter_id="indigo_elev")
    b.rect(x + 87, y + 612, 40, 40, "rgba(255,255,255,0.14)", 13)
    draw_icon(b, "cards", x + 107, y + 632, 20, "#FFFFFF", "#818CF8")
    b.text(x + 107, y + 670, "Flashcard ปัดการ์ด", 11.8, "#FFFFFF", 900, anchor="middle")
    b.text(x + 107, y + 688, "Quizlet Swipe · ~1 นาที", 9.6, "#CBD5E1", 600, anchor="middle")

    b.specular_card(x + 203, y + 598, 166, 110, 22, fill="#ECFDF5")
    b.rect(x + 266, y + 612, 40, 40, "#D1FAE5", 13)
    draw_icon(b, "target", x + 286, y + 632, 20, p.teal, "#5EEAD4")
    b.text(x + 286, y + 670, "ฝึกครบ 4 ทักษะ", 11.8, p.teal, 900, anchor="middle")
    b.text(x + 286, y + 688, "ทาย·พูด·สะกด · ~3 น.", 9.6, p.muted, 600, anchor="middle")

    p.tactile_btn(x + 24, y + 730, 345, 52, "เริ่มรอบการฝึก (7 คำ · ~1 นาที)  →", "url(#golden_focal)", "#B45309")


def draw_10_flashcard_swipe(p: PhoneV2) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("Flashcard ปัดการ์ด", "x1.5 COMBO", "#FEF3C7", "#B45309")

    b.rect(x + 24, y + 112, 345, 6, "#E2E8F0", 3)
    b.rect(x + 24, y + 112, 138, 6, "url(#sapphire_cta)", 3)
    b.text(x + 196.5, y + 138, "ใบที่ 4 / 10  ·  แตะการ์ดเพื่อพลิกดูความหมาย", 10.8, p.muted, 600, anchor="middle")

    b.rect(x + 20, y + 154, 128, 28, "#FFF1F2", 14)
    b.text(x + 84, y + 172, "← ปัดซ้าย: ทวนใหม่", 10, p.coral, 800, anchor="middle")
    b.rect(x + 245, y + 154, 128, 28, "#ECFDF5", 14)
    b.text(x + 309, y + 172, "ปัดขวา: จำได้แล้ว →", 10, p.teal, 800, anchor="middle")

    b.rect(x + 48, y + 208, 297, 360, "#E0E7FF", 30, transform=f"rotate(-4 {x+196.5} {y+388})")
    b.rect(x + 38, y + 204, 317, 368, "#F1F5F9", 30, transform=f"rotate(-1.8 {x+196.5} {y+388})")

    b.group_open(transform=f"rotate(2.2 {x+196.5} {y+388})")
    b.rect(x + 30, y + 200, 333, 382, p.surface, 30, stroke="#10B981", stroke_w=2.4, filter_id="indigo_elev")
    b.rect(x + 30, y + 200, 333, 12, "url(#teal_accent)", 6)

    b.rect(x + 194, y + 228, 148, 28, "#ECFDF5", 14)
    draw_icon(b, "check", x + 210, y + 242, 12, p.teal, p.teal)
    b.text(x + 276, y + 246, "จำได้แล้ว +10 XP", 10.2, p.teal, 900, anchor="middle")

    b.rect(x + 48, y + 228, 56, 26, "#ECEFFA", 13)
    b.text(x + 76, y + 245, "noun", 10.2, p.brand, 800, anchor="middle", latin_display=True)

    b.text(x + 196.5, y + 328, "Map", 48, p.ink, 900, anchor="middle", letter_spacing=-0.8, latin_display=True)
    b.text(x + 196.5, y + 358, "/mæp/", 14, p.muted, 600, anchor="middle", latin_display=True)

    b.path(f"M{x+74} {y+386} L{x+319} {y+386}", stroke="#E2E8F0", stroke_w=1.2)
    b.text(x + 196.5, y + 424, "แผนที่", 24, p.teal, 900, anchor="middle")
    b.text(x + 196.5, y + 456, "“ I use a map to travel. ”", 13, p.ink, 700, anchor="middle", latin_display=True)
    b.text(x + 196.5, y + 478, "ฉันใช้แผนที่สำหรับการเดินทาง", 11, p.muted, 500, anchor="middle")

    b.rect(x + 122, y + 506, 149, 36, "#ECEFFA", 18)
    draw_icon(b, "speaker", x + 148, y + 524, 14, p.brand, "#818CF8")
    b.text(x + 206, y + 528, "ฟังเสียงออกเสียง", 11, p.brand, 800, anchor="middle")
    b.group_close()

    b.text(x + 196.5, y + 632, "หรือแตะประเมินระดับความจำ FSRS เอง", 10.6, p.muted, 600, anchor="middle")
    rx = x + 18
    for lbl, sub, rbg, rfg in [
        ("ลืม", "10 น.", "#FFF1F2", p.coral),
        ("ยาก", "1 วัน", "#FEF3C7", "#D97706"),
        ("พอได้", "4 วัน", "#ECFDF5", p.teal),
        ("ง่าย", "10 วัน", "#ECEFFA", p.brand),
    ]:
        b.specular_card(rx, y + 648, 84, 54, 16, fill=rbg)
        b.text(rx + 42, y + 672, lbl, 12.8, rfg, 900, anchor="middle")
        b.text(rx + 42, y + 690, sub, 9.6, p.muted, 600, anchor="middle")
        rx += 91

    p.tactile_btn(x + 20, y + 724, 353, 50, "สลับไปโหมดฝึกครบ 4 ทักษะ  →", "url(#obsidian_brand)", "#0A0D22")


def draw_11_quiz_wallpaper(p: PhoneV2) -> None:
    """Dynamic Wallpaper Seed Color: Sunset Aurora tints accents warm coral-amber."""
    b, x, y = p.b, p.x, p.y
    b.clip_open("v2_s11", x + 1, y + 1, p.w - 2, p.h - 2, 43)
    b.rect(x, y, p.w, p.h, "url(#wp_sunset)")
    b.circle(x + 320, y + 128, 72, "#FFF7ED", opacity=0.72)
    b.circle(x + 42, y + 648, 220, "#F472B6", opacity=0.25)
    b.circle(x + 345, y + 740, 230, "#7C3AED", opacity=0.24)
    b.clip_close()

    p.draw_status_bar()
    b.rect(x + 16, y + 52, 361, 44, "rgba(255,255,255,0.88)", 18, stroke="#FFFFFF", stroke_w=1.4)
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
    b.rect(x + 34, y + 558, 122, 24, "#ECFDF5", 12)
    b.text(x + 95, y + 574, "✓ ตอบถูกต้องแล้ว", 10.2, p.teal, 800, anchor="middle")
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


def draw_12_speak_practice(p: PhoneV2) -> None:
    b, x, y = p.b, p.x, p.y
    b.clip_open("v2_s12", x + 1, y + 1, p.w - 2, p.h - 2, 43)
    b.rect(x, y, p.w, p.h, "url(#nebula_stage)")
    b.circle(x + 340, y + 150, 145, "#4F46E5", opacity=0.26)
    b.circle(x + 56, y + 530, 155, "#0D9488", opacity=0.22)
    b.clip_close()

    p.draw_status_bar(dark_text=False)
    p.sub_header("ฝึกออกเสียงคำศัพท์", "ขั้น 2/4", "rgba(56,189,248,0.18)", "#7DD3FC", dark=True)

    b.text(x + 196.5, y + 148, "ออกเสียงคำศัพท์ภาษาอังกฤษนี้", 11.6, "#CBD5E1", 600, anchor="middle")
    b.text(x + 196.5, y + 202, "Map", 48, "#FFFFFF", 900, anchor="middle", letter_spacing=-0.8, latin_display=True)
    b.text(x + 196.5, y + 232, "/mæp/  ·  แผนที่ (noun)", 13.5, "#6EE7B7", 700, anchor="middle")

    bars = [14, 26, 44, 22, 38, 58, 34, 20, 48, 30, 18, 40, 26, 14, 24]
    bx = x + 106
    for idx, bh in enumerate(bars):
        col = "#38BDF8" if idx < 5 else ("#A78BFA" if idx < 10 else "#34D399")
        b.rect(bx + idx * 12, y + 292 - bh / 2, 5.5, bh, col, 2.8)

    b.rect(x + 16, y + 348, 361, 212, "rgba(255,255,255,0.08)", 26, stroke="rgba(255,255,255,0.18)", stroke_w=1.2)
    b.text(x + 196.5, y + 376, "ผลการตรวจจับเสียงพูด (Speech-to-Text)", 12.2, "#E0E7FF", 700, anchor="middle")

    b.circle(x + 196.5, y + 426, 32, "rgba(52,211,153,0.20)")
    b.circle(x + 196.5, y + 426, 22, "#10B981")
    draw_icon(b, "check", x + 196.5, y + 426, 16, "#FFFFFF", "#FFFFFF")

    b.text(x + 196.5, y + 480, "ได้ยินคำว่า “ map ” · ออกเสียงชัดเจน!", 13.2, "#6EE7B7", 800, anchor="middle")

    px = x + 66.5
    for lbl, cw, bg, fg in [
        ("M ✓", 46, "rgba(16,185,129,0.20)", "#A7F3D0"),
        ("a ✓", 46, "rgba(16,185,129,0.20)", "#A7F3D0"),
        ("p ✓", 46, "rgba(16,185,129,0.20)", "#A7F3D0"),
        ("96% ชัดเจน", 96, "rgba(129,140,248,0.24)", "#E0E7FF"),
    ]:
        b.rect(px, y + 498, cw, 28, bg, 14, stroke=fg, stroke_w=0.8)
        b.text(px + cw / 2, y + 516, lbl, 10.2, fg, 800, anchor="middle", latin_display=True)
        px += cw + 8
    b.text(x + 196.5, y + 546, "แตะปุ่มด้านล่างเพื่อฝึกพูดซ้ำ หรือไปต่อเกมเรียงตัวอักษร", 10, "#94A3B8", 500, anchor="middle")

    b.rect(x + 20, y + 586, 353, 46, "rgba(255,255,255,0.10)", 16, stroke="rgba(255,255,255,0.18)")
    draw_icon(b, "speaker", x + 114, y + 609, 15, "#E0E7FF", "#7DD3FC")
    b.text(x + 208, y + 613, "ฟังเสียงต้นฉบับอีกครั้ง (TTS)", 12.4, "#E0E7FF", 800, anchor="middle")

    p.tactile_btn(x + 20, y + 650, 353, 52, "ไปต่อเกมเรียงตัวอักษร  →", "url(#sapphire_cta)", "#1E1B4B")
    b.rect(x + 20, y + 720, 353, 42, "none", 14, stroke="rgba(255,255,255,0.18)")
    b.text(x + 196.5, y + 745, "ข้ามขั้นตอนนี้ชั่วคราว (ไม่สะดวกใช้ไมค์)", 11.4, "#CBD5E1", 600, anchor="middle")


# ==============================================================================
# ROW 4: ACTIVE RECALL, LETTER-DIFF, SHARE CARD & ANALYTICS
# ==============================================================================

def draw_13_word_scramble_diff(p: PhoneV2) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("เกมเรียงตัวอักษร", "ขั้น 3/4", "#FEF3C7", "#B45309")

    b.rect(x + 24, y + 112, 345, 6, "#E2E8F0", 3)
    b.rect(x + 24, y + 112, 258, 6, "url(#sapphire_cta)", 3)

    b.specular_card(x + 16, y + 136, 361, 108, 24)
    b.text(x + 196.5, y + 166, "เรียงตัวอักษรให้ตรงกับความหมาย", 11.6, p.muted, 600, anchor="middle")
    b.text(x + 196.5, y + 202, "“ แผนที่ ”", 24, p.ink, 900, anchor="middle")
    b.text(x + 196.5, y + 228, "noun · 3 ตัวอักษร · Bokseub Letter-Diff", 10.4, p.brand, 700, anchor="middle", latin_display=True)

    b.text(x + 196.5, y + 280, "คำตอบที่ตรวจแล้ว (ไฮไลต์เฉพาะตัวที่ผิด)", 11.2, p.muted, 700, anchor="middle")
    for idx, (ch, mark, top, lip, badge_c) in enumerate([
        ("M", "✓", "#0D9488", "#065F46", "#ECFDF5"),
        ("p", "⇄", "#E11D48", "#9F1239", "#FFF1F2"),
        ("a", "⇄", "#F59E0B", "#B45309", "#FEF3C7"),
    ]):
        sx = x + 76 + idx * 84
        b.rect(sx, y + 298 + 4, 72, 72, lip, 20)
        b.rect(sx, y + 298, 72, 72, top, 20)
        b.text(sx + 36, y + 347, ch, 30, "#FFFFFF", 900, anchor="middle", latin_display=True)
        b.circle(sx + 60, y + 310, 10, badge_c)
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

    p.tactile_btn(x + 20, y + 606, 353, 52, "สลับเป็น M-a-p และตรวจคำตอบ  →", "url(#obsidian_brand)", "#0A0D22")
    b.specular_card(x + 20, y + 676, 353, 46, 16)
    b.text(x + 196.5, y + 704, "เริ่มเรียงตัวอักษรใหม่", 12.6, p.muted, 700, anchor="middle")


def draw_14_sentence_builder(p: PhoneV2) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("เรียงประโยคบริบท", "ขั้น 4/4", "#ECFDF5", p.teal)

    b.rect(x + 24, y + 112, 345, 6, "#E2E8F0", 3)
    b.rect(x + 24, y + 112, 345, 6, "url(#teal_accent)", 3)

    b.specular_card(x + 16, y + 134, 361, 102, 24)
    b.text(x + 34, y + 162, "ความหมายประโยคเป้าหมาย:", 10.6, p.muted, 700)
    b.text(x + 34, y + 191, "“ ฉันใช้แผนที่สำหรับการเดินทาง ”", 16.5, p.ink, 900)
    b.text(x + 34, y + 217, "Offline A1 Sentence Engine · ทำงานได้ 100%", 10.2, p.teal, 700)

    b.specular_card(x + 16, y + 250, 361, 148, 24, fill="#FFFFFF")
    b.text(x + 34, y + 278, "ประโยคที่เรียง (สีแยกตามชนิดคำ POS):", 11, p.muted, 700)

    pos_chip = {
        "noun": ("#ECEFFA", p.brand, "#C7D2FE"),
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


def draw_15_score_share_card(p: PhoneV2) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("ผลลัพธ์ & การ์ดแชร์", "รอบที่ 15", "#ECFDF5", p.teal)

    b.clip_open("v2_share", x + 36, y + 114, 321, 514, 32)
    b.rect(x + 36, y + 114, 321, 514, "url(#obsidian_brand)", 32, filter_id="indigo_elev")
    b.circle(x + 324, y + 156, 110, "#6366F1", opacity=0.30)
    b.circle(x + 68, y + 564, 128, "#0D9488", opacity=0.28)
    b.clip_close()

    b.rect(x + 118, y + 138, 157, 24, "rgba(255,255,255,0.14)", 12)
    b.text(x + 196.5, y + 154, "LEXIQUEST ACHIEVEMENT", 8.8, "#E0E7FF", 800, anchor="middle", latin_display=True)

    draw_lexi_mascot(b, x + 196.5, y + 218, scale=1.18, mood="proud")
    b.text(x + 196.5, y + 282, "ยอดเยี่ยมมาก! จบรอบฝึก", 19, "#FFFFFF", 900, anchor="middle")
    b.text(x + 196.5, y + 304, "หมวด: การท่องเที่ยว (Travel)", 11, "#CBD5E1", 500, anchor="middle")

    cx, cy = x + 196.5, y + 382
    b.circle(cx, cy, 56, "none", stroke="rgba(255,255,255,0.16)", stroke_w=10)
    b.circle(cx, cy, 56, "none", stroke="url(#ring_aqua)", stroke_w=10,
             stroke_dash="281, 360", transform=f"rotate(-90 {cx} {cy})")
    b.text(cx, cy + 5, "8/10", 28, "#FFFFFF", 900, anchor="middle", latin_display=True)
    b.text(cx, cy + 25, "แม่นยำ 80%", 10.2, "#99F6E4", 700, anchor="middle")

    for bx_p, val, sub, vc in [
        (x + 56, "+120 XP", "Combo x1.5", "#FDE68A"),
        (x + 152, "5 วัน", "สตรีคต่อเนื่อง", "#FFFFFF"),
        (x + 248, "+3 คำ", "จำได้แล้ว!", "#6EE7B7"),
    ]:
        b.rect(bx_p, y + 464, 88, 52, "rgba(255,255,255,0.11)", 15)
        b.text(bx_p + 44, y + 487, val, 14, vc, 900, anchor="middle", latin_display=True)
        b.text(bx_p + 44, y + 505, sub, 8.8, "#CBD5E1", 600, anchor="middle")

    b.rect(x + 56, y + 536, 280, 40, "rgba(45,212,191,0.18)", 14, stroke="#5EEAD4", stroke_w=0.8)
    b.text(x + 196, y + 560, "รับเพิ่ม +8 แต้ม  ·  Lv.4 (420/500 XP)", 11, "#FFFFFF", 800, anchor="middle")
    b.text(x + 196.5, y + 606, "@natapong  ·  LexiQuest-Thesis 2569", 9.4, "#CBD5E1", 600, anchor="middle", latin_display=True)

    p.tactile_btn(x + 20, y + 650, 353, 52, "แชร์การ์ดความสำเร็จ (9:16)  ↗", "url(#obsidian_brand)", "#0A0D22")
    b.specular_card(x + 20, y + 718, 353, 46, 16)
    b.text(x + 196.5, y + 746, "ดูกราฟสถิติความจำและกิจกรรม 7 วัน  →", 12, p.brand, 800, anchor="middle")


def draw_16_retention_analytics(p: PhoneV2) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("วิเคราะห์ความจำ & สถิติ", "7 วันล่าสุด", "#ECEFFA", p.brand)

    for idx, (val, lbl, col, bg) in enumerate([
        ("68%", "WMR จำแม่น", p.teal, "#ECFDF5"),
        ("92%", "SCR จบรอบ", p.brand, "#ECEFFA"),
        ("84%", "ความแม่นยำ", "#B45309", "#FEF3C7"),
    ]):
        kx = x + 16 + idx * 124
        b.specular_card(kx, y + 112, 113, 72, 20, fill=bg)
        b.text(kx + 56.5, y + 148, val, 23, col, 900, anchor="middle", latin_display=True)
        b.text(kx + 56.5, y + 169, lbl, 9.6, p.muted, 700, anchor="middle")

    b.specular_card(x + 16, y + 198, 361, 212, 26)
    b.text(x + 34, y + 228, "กราฟระดับความจำ FSRS (5 ระดับ)", 13.2, p.ink, 900)
    b.text(x + 34, y + 247, "กระจายคำศัพท์ทั้งหมด 48 คำตามค่า Stability", 10.2, p.muted, 500)

    bx = x + 38
    for l1, l2, cnt, bh, fill in [
        ("Lv.1", "ใหม่", "10", 48, "#CBD5E1"),
        ("Lv.2", "เริ่ม", "6", 34, "#FB7185"),
        ("Lv.3", "คุ้น", "10", 62, "url(#golden_focal)"),
        ("Lv.4", "ดี", "12", 84, "url(#bar_indigo)"),
        ("Lv.5", "แม่น", "10", 72, "url(#bar_teal)"),
    ]:
        b.text(bx + 23, y + 362 - bh - 7, f"{cnt} คำ", 10, p.ink, 800, anchor="middle")
        b.rect(bx, y + 362 - bh, 46, bh, fill, 12)
        b.text(bx + 23, y + 380, l1, 9.6, p.ink, 700, anchor="middle", latin_display=True)
        b.text(bx + 23, y + 394, l2, 8.8, p.muted, 500, anchor="middle")
        bx += 66

    b.specular_card(x + 16, y + 424, 361, 200, 26)
    b.text(x + 34, y + 454, "กิจกรรมฝึกคำศัพท์ 7 วันย้อนหลัง", 13.2, p.ink, 900)
    b.text(x + 34, y + 473, "เป้าหมายรายวัน: 10 คำ · เฉลี่ย 14 คำ/วัน", 10.2, p.muted, 500)
    b.rect(x + 300, y + 444, 60, 20, "#FEF3C7", 10)
    b.text(x + 330, y + 457.5, "เป้า 10/วัน", 8.6, "#B45309", 800, anchor="middle")
    b.path(f"M{x+34} {y+542} L{x+358} {y+542}", stroke="#F59E0B", stroke_w=1.4, stroke_dash="4,4")

    dx = x + 42
    for dl, dh, met in [("จ", 42, True), ("อ", 68, True), ("พ", 28, False), ("พฤ", 82, True),
                        ("ศ", 56, True), ("ส", 90, True), ("อา", 60, True)]:
        b.rect(dx, y + 586 - dh, 28, dh, "url(#bar_indigo)" if met else "#CBD5E1", 9)
        b.text(dx + 14, y + 605, dl, 10.4, p.ink if met else p.muted, 700, anchor="middle")
        dx += 46

    b.specular_card(x + 16, y + 638, 361, 148, 24)
    b.text(x + 34, y + 664, "ประวัติการฝึกย้อนหลัง (review_logs)", 12, p.ink, 800)
    for idx, (cat, sc, rw, col) in enumerate([
        ("การท่องเที่ยว · วันนี้ 11:40", "8/10", "+8 แต้ม", p.teal),
        ("อาหาร · เมื่อวาน 19:15", "10/10", "+10 · +1 ดาว", "#D97706"),
        ("สัตว์ · 23 ธ.ค. 20:05", "7/10", "+7 แต้ม", p.brand),
    ]):
        ry = y + 678 + idx * 32
        b.text(x + 34, ry + 16, cat, 10.6, p.ink, 600)
        b.text(x + 258, ry + 16, sc, 11.2, p.ink, 900, anchor="end", latin_display=True)
        b.text(x + 356, ry + 16, rw, 10, col, 800, anchor="end")


# ==============================================================================
# ROW 5: 3D METALLIC MEDALLIONS, SHOP, CYBER SEED COLOR & COMFORT MODE
# ==============================================================================

def draw_17_quests_badges(p: PhoneV2) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("ภารกิจ & เหรียญตรา", "Lv.4", "#FEF3C7", "#B45309")

    b.clip_open("v2_lv_banner", x + 16, y + 112, 361, 128, 26)
    b.rect(x + 16, y + 112, 361, 128, "url(#obsidian_brand)", 26, filter_id="indigo_elev")
    b.circle(x + 344, y + 138, 66, "#FBBF24", opacity=0.20)
    b.clip_close()
    draw_lexi_mascot(b, x + 70, y + 176, scale=0.90, mood="cheering")
    b.text(x + 122, y + 150, "Lv.4 · Word Explorer", 17.5, "#FFFFFF", 900, latin_display=True)
    b.text(x + 122, y + 172, "420 / 500 XP  ·  อีก 80 XP ขึ้น Lv.5", 10.6, "#CBD5E1", 600)
    b.rect(x + 122, y + 188, 234, 10, "rgba(255,255,255,0.18)", 5)
    b.rect(x + 122, y + 188, 196, 10, "url(#golden_focal)", 5)
    b.text(x + 122, y + 220, "เก็บแล้ว 2/4 เหรียญตรา  ·  ภารกิจวันนี้ 2/3", 9.8, "#6EE7B7", 700)

    b.text(x + 20, y + 266, "ภารกิจรายวัน (Daily Quests)", 13.2, p.ink, 900)
    qy = y + 280
    for ico, ic, qtitle, qsub, prog, btn_lbl, bbg, bfg in [
        ("clock", "#D97706", "ทบทวนช่วง Golden Time 5 คำ", "5 / 5 สำเร็จแล้ว!", 1.0, "รับ +15 แต้ม", "url(#golden_focal)", "#FFFFFF"),
        ("target", p.brand, "ฝึกครบ 4 ทักษะ 1 รอบ", "กำลังดำเนินการ 2 / 3", 0.66, "กำลังทำ", "#ECEFFA", p.brand),
        ("flame", p.teal, "รักษาความแม่นยำ ≥ 80%", "1 / 1 รับรางวัลแล้ว ✓", 1.0, "รับแล้ว", "#ECFDF5", p.teal),
    ]:
        b.specular_card(x + 16, qy, 361, 82, 22)
        b.rect(x + 28, qy + 18, 36, 36, "#F5F6FB", 12)
        draw_icon(b, ico, x + 46, qy + 36, 18, ic, "#CBD5E1")
        b.text(x + 76, qy + 28, qtitle, 12, p.ink, 800)
        b.text(x + 76, qy + 46, qsub, 9.8, p.muted, 500)
        b.rect(x + 76, qy + 57, 174, 7, "#E2E8F0", 3.5)
        b.rect(x + 76, qy + 57, round(174 * prog), 7, "url(#teal_accent)" if prog == 1.0 else "url(#sapphire_cta)", 3.5)
        b.rect(x + 266, qy + 25, 96, 32, bbg, 16)
        b.text(x + 314, qy + 45, btn_lbl, 10, bfg, 800, anchor="middle")
        qy += 94

    # 3D METALLIC / GLASS MEDALLION BADGES (2×2 Grid)
    b.text(x + 20, y + 584, "เหรียญตราความสำเร็จ (3D Medallions)", 13.2, p.ink, 900)
    for idx, (tier, ico, nm, st, fg, earned) in enumerate([
        ("locked", "flame", "7-Day Fire", "สตรีค 5 / 7 วัน", p.muted, False),
        ("gold", "star", "Perfect 10", "ปลดล็อกแล้ว ✓", "#B45309", True),
        ("locked", "brain", "50 Mastered", "จำได้ 22 / 50 คำ", p.muted, False),
        ("emerald", "clock", "Golden Timer", "ปลดล็อกแล้ว ✓", p.teal, True),
    ]):
        br, bc = divmod(idx, 2)
        bx = x + 16 + bc * 187
        by = y + 598 + br * 98
        b.specular_card(bx, by, 174, 86, 22, fill="#FFFFFF" if earned else "#F8FAFC")
        draw_medallion(b, bx + 38, by + 43, 24, tier, ico)
        b.text(bx + 72, by + 39, nm, 12.2, p.ink if earned else p.muted, 900, latin_display=True)
        b.text(bx + 72, by + 58, st, 9.6, fg, 700)


def draw_18_motivational_shop(p: PhoneV2) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    b.text(x + 20, y + 74, "ร้านค้ารางวัล & ไอเทม", 20, p.ink, 900)

    b.clip_open("v2_wallet", x + 16, y + 88, 361, 66, 22)
    b.rect(x + 16, y + 88, 361, 66, "url(#obsidian_brand)", 22, filter_id="indigo_elev")
    b.circle(x + 344, y + 120, 52, "#FBBF24", opacity=0.20)
    b.clip_close()
    draw_icon(b, "star", x + 40, y + 114, 15, "#FBBF24", "#FEF08A")
    b.text(x + 56, y + 118, "แต้มใช้แลก: 53", 13.5, "#FFFFFF", 900)
    b.text(x + 34, y + 137, "ไม่หักจากคะแนนสะสมวิจัย (128)", 9.4, "#CBD5E1", 500)

    b.rect(x + 218, y + 105, 68, 32, "rgba(255,255,255,0.14)", 16)
    draw_icon(b, "sparkle", x + 239, y + 121, 13, "#FDE68A", "#FFFFFF")
    b.text(x + 260, y + 125, "3", 11.5, "#FDE68A", 800, anchor="middle", latin_display=True)

    b.rect(x + 294, y + 105, 68, 32, "rgba(255,255,255,0.14)", 16)
    draw_icon(b, "shield", x + 315, y + 121, 13, "#38BDF8", "#FFFFFF")
    b.text(x + 336, y + 125, "1", 11.5, "#7DD3FC", 800, anchor="middle", latin_display=True)

    b.specular_card(x + 16, y + 168, 361, 78, 22, fill="#EFF6FF")
    b.circle(x + 54, y + 207, 24, "#DBEAFE")
    draw_icon(b, "shield", x + 54, y + 207, 22, "#2563EB", "#93C5FD")
    b.text(x + 90, y + 199, "Streak Freeze (โล่กันสตรีคหลุด)", 12.6, "#1E3A8A", 900)
    b.text(x + 90, y + 218, "ป้องกันสตรีครีเซ็ตอัตโนมัติ 1 วัน · มีอยู่ 1 ชิ้น", 9.8, "#1D4ED8", 600)
    b.rect(x + 286, y + 191, 76, 32, "url(#obsidian_brand)", 16)
    b.text(x + 324, y + 211, "25 แต้ม", 10.2, "#FFFFFF", 800, anchor="middle")

    b.text(x + 20, y + 272, "ธีมวอลเปเปอร์หน้าฝึกคำศัพท์ (ดูดสีอัตโนมัติ)", 11.8, p.ink, 800)
    for name, status, grad, fg, bgp, eq, wx, wy in [
        ("Sunset Aurora", "กำลังใช้งาน ✓", "url(#wp_sunset)", p.teal, "#ECFDF5", True, x + 16, y + 286),
        ("Cyber Midnight", "พรีวิว · 40 แต้ม", "url(#wp_cyber)", p.brand, "#ECEFFA", False, x + 203, y + 286),
        ("Sakura Breeze", "แลกแล้ว · กดใช้", "url(#wp_sakura)", p.violet, "#F3E8FF", False, x + 16, y + 518),
        ("Starlight Gold", "แลกด้วย 3 ดาว", "url(#wp_starlight)", "#B45309", "#FEF3C7", False, x + 203, y + 518),
    ]:
        b.specular_card(wx, wy, 174, 218, 24)
        if eq:
            b.rect(wx, wy, 174, 218, "none", 24, stroke=p.teal, stroke_w=2.0)
        b.rect(wx + 10, wy + 10, 154, 122, grad, 18)
        b.circle(wx + 132, wy + 40, 18, "#FFFFFF", opacity=0.28)
        b.text(wx + 14, wy + 153, name, 13, p.ink, 900, latin_display=True)
        b.rect(wx + 12, wy + 170, 150, 34, p.teal if eq else bgp, 12)
        b.text(wx + 87, wy + 191, status, 10.4, "#FFFFFF" if eq else fg, 800, anchor="middle")

    p.draw_liquid_dock(active_tab=2)


def draw_19_wallpaper_preview(p: PhoneV2) -> None:
    """Dynamic Wallpaper Seed Color: Cyber Midnight tints progress/accent pills cyan-teal."""
    b, x, y = p.b, p.x, p.y
    b.clip_open("v2_s19", x + 1, y + 1, p.w - 2, p.h - 2, 43)
    b.rect(x, y, p.w, p.h, "url(#wp_cyber)")
    b.circle(x + 332, y + 168, 155, "#6366F1", opacity=0.34)
    b.circle(x + 48, y + 622, 195, "#2DD4BF", opacity=0.28)
    b.circle(x + 220, y + 78, 72, "#38BDF8", opacity=0.20)
    b.clip_close()

    p.draw_status_bar(dark_text=False)
    p.sub_header("พรีวิว: Cyber Midnight", "40 แต้ม", "rgba(45,212,191,0.22)", "#99F6E4", dark=True)

    b.rect(x + 74, y + 114, 245, 26, "rgba(255,255,255,0.14)", 13)
    draw_icon(b, "sparkle", x + 94, y + 127, 12, "#7DD3FC", "#FFFFFF")
    b.text(x + 204, y + 131, "สีปุ่ม & แถบดูดเฉดจากธีมอัตโนมัติ", 10, "#E0F2FE", 700, anchor="middle")

    b.specular_card(x + 20, y + 164, 353, 190, 28, fill="rgba(255,255,255,0.92)")
    b.rect(x + 162, y + 184, 69, 22, "#E0F2FE", 11)
    b.text(x + 196.5, y + 199, "noun", 10.5, "#0369A1", 800, anchor="middle", latin_display=True)
    b.text(x + 196.5, y + 260, "Aurora", 40, p.ink, 900, anchor="middle", letter_spacing=-0.6, latin_display=True)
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

    b.rect(x + 16, y + 636, 361, 166, "rgba(9,17,36,0.72)", 28, stroke="rgba(255,255,255,0.20)", stroke_w=1.2)
    b.text(x + 36, y + 668, "Cyber Midnight Aurora", 15, "#FFFFFF", 900, latin_display=True)
    b.text(x + 36, y + 688, "Seed Color Cyan-Teal · ผ่านคอนทราสต์ WCAG AA", 9.8, "#99F6E4", 600)
    p.tactile_btn(x + 32, y + 706, 329, 46, "✓  แลกและติดตั้งวอลเปเปอร์นี้ (40 แต้ม)", "url(#teal_accent)", "#065F46", size=12.6)
    b.text(x + 196.5, y + 782, "กลับไปยังร้านค้ารางวัล", 11.8, "#CBD5E1", 600, anchor="middle")


def draw_20_profile_comfort_settings(p: PhoneV2) -> None:
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()

    b.specular_card(x + 16, y + 54, 361, 178, 26)
    draw_lexi_mascot(b, x + 196.5, y + 104, scale=0.84, mood="happy")
    b.text(x + 196.5, y + 158, "ณฐพงษ์ มณีรัตน์  (อายุ 21 ปี)", 15.2, p.ink, 900, anchor="middle")
    b.text(x + 196.5, y + 178, "natapong@kmutnb.ac.th · ยืนยันแล้ว", 10.8, p.teal, 700, anchor="middle", latin_display=True)
    b.rect(x + 38, y + 192, 317, 26, "#ECEFFA", 13)
    b.text(x + 196.5, y + 209, "Lv.4 Word Explorer  ·  สตรีค 5 วัน  ·  โล่ 1 ชิ้น", 10.2, p.brand, 800, anchor="middle")

    for val, lbl, col, bg, sx, sy in [
        ("53 แต้ม", "แต้มใช้แลกรางวัล", p.brand, "#ECEFFA", x + 16, y + 246),
        ("3 ดาว", "ดาวพิเศษ (10/10)", "#B45309", "#FEF3C7", x + 203, y + 246),
        ("128", "คะแนนสะสมวิจัย", p.teal, "#ECFDF5", x + 16, y + 328),
        ("68%", "WMR คำจำแม่น", p.violet, "#F3E8FF", x + 203, y + 328),
    ]:
        b.specular_card(sx, sy, 174, 70, 20, fill=bg)
        b.text(sx + 16, sy + 32, val, 19, col, 900, latin_display=True)
        b.text(sx + 16, sy + 53, lbl, 10, p.muted, 600)

    b.text(x + 20, y + 424, "การตั้งค่าและเครื่องมือการเรียนรู้", 12.4, p.ink, 800)
    ry = y + 436
    for ico, ic, rt, rs in [
        ("edit", p.brand, "แก้ไขชื่อ-นามสกุล และอายุ", "อัปเดตข้อมูลโปรไฟล์ส่วนตัว (UC-04)"),
        ("trophy", "#D97706", "ภารกิจรายวัน & เหรียญตรา", "2/3 ภารกิจ · 2/4 เหรียญตรา"),
        ("chart", p.teal, "กราฟสถิติความจำ FSRS", "5 ระดับความจำ & กิจกรรม 7 วัน"),
    ]:
        b.specular_card(x + 16, ry, 361, 52, 16)
        b.rect(x + 26, ry + 10, 32, 32, "#F5F6FB", 10)
        draw_icon(b, ico, x + 42, ry + 26, 15.5, ic, "#CBD5E1")
        b.text(x + 68, ry + 23, rt, 12, p.ink, 800)
        b.text(x + 68, ry + 41, rs, 9.6, p.muted, 500)
        b.text(x + 354, ry + 32, "›", 18, p.muted, 700, anchor="middle")
        ry += 58

    b.specular_card(x + 16, y + 610, 361, 56, 18, fill="#FAF6EE")
    b.rect(x + 26, y + 622, 32, 32, "#F0E9DA", 10)
    draw_icon(b, "eye", x + 42, y + 638, 16, "#57534E", "#D6CFC0")
    b.text(x + 68, y + 634, "โหมดอ่านสบายตา (ครีมอุ่น + ตัวใหญ่)", 11.6, "#2B2620", 800)
    b.text(x + 68, y + 652, "Promova Comfort Mode · ลดแสงจ้า", 9.4, "#665E53", 500)
    b.rect(x + 318, y + 626, 42, 24, p.teal, 12)
    b.circle(x + 348, y + 638, 9.5, "#FFFFFF")

    b.specular_card(x + 16, y + 680, 361, 46, 16, fill="#FFF1F2")
    b.text(x + 196.5, y + 708, "ออกจากระบบ", 12.8, p.coral, 800, anchor="middle")

    p.draw_liquid_dock(active_tab=3)


# ==============================================================================
# RENDERING, SLICING & INTERACTIVE HTML PROTOTYPE
# ==============================================================================

def render_svg_to_png_playwright(svg_path: Path, png_path: Path, width: int, height: int) -> None:
    from playwright.sync_api import sync_playwright

    html_content = (
        "<!doctype html><html lang='th'><head><meta charset='utf-8'>"
        "<style>html,body{margin:0;padding:0;line-height:0;overflow:hidden;background:#EAEDF6}"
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
    frames_dir = out_dir / "frames_20_v2"
    if frames_dir.exists():
        shutil.rmtree(frames_dir)
    frames_dir.mkdir(parents=True)

    board_groups = [
        ("board20_v2_1_auth_widget_home.png", 0),
        ("board20_v2_2_vocab_word_detail.png", 1),
        ("board20_v2_3_flashcard_quiz_speak.png", 2),
        ("board20_v2_4_diff_sentence_analytics.png", 3),
        ("board20_v2_5_motivation_settings.png", 4),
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
        "01_login": [("เข้าสู่ระบบ", "04_ios_widget_home", 36, 492, 321, 48), ("สมัครสมาชิก", "02_register", 24, 606, 345, 48), ("ตรวจสถานะอีเมล", "03_verify_email", 60, 668, 273, 28)],
        "02_register": [("ย้อนกลับ", "@back", 16, 52, 48, 46), ("ส่งลิงก์ยืนยัน", "03_verify_email", 24, 530, 345, 52), ("กลับเข้าสู่ระบบ", "01_login", 24, 598, 345, 46)],
        "03_verify_email": [("ย้อนกลับ", "@back", 16, 52, 48, 46), ("ฉันยืนยันแล้ว", "04_ios_widget_home", 24, 532, 345, 54), ("กลับเข้าสู่ระบบ", "01_login", 100, 660, 193, 30)],
        "04_ios_widget_home": [("Golden Time ทวนเลย", "09_practice_setup", 34, 228, 148, 42), ("ระดับความจำ FSRS", "16_retention_analytics", 16, 302, 174, 192), ("ภารกิจรายวัน", "17_quests_badges", 203, 302, 174, 192), ("Flashcard เร็ว", "10_flashcard_swipe", 16, 510, 174, 84), ("ฝึก 4 ทักษะ", "11_quiz_wallpaper", 203, 510, 174, 84), ("สถิติ", "16_retention_analytics", 292, 629, 70, 28), *nav_tabs],
        "05_categories": [("เปิด Travel", "06_vocab_list", 296, 249, 68, 28), ("เปิด Food", "06_vocab_list", 296, 395, 68, 28), ("เปิด Animals", "06_vocab_list", 296, 541, 68, 28), ("เปิด IT", "06_vocab_list", 296, 687, 68, 28), *nav_tabs],
        "06_vocab_list": [("ย้อนกลับ", "05_categories", 16, 52, 48, 46), ("เริ่มฝึก", "11_quiz_wallpaper", 294, 60, 74, 30), ("เพิ่มเอง/ดึง API", "08_add_edit_import", 16, 164, 361, 38), ("รายละเอียด airport", "07_word_detail", 16, 216, 240, 108), ("แก้ไข airport", "08_add_edit_import", 298, 234, 66, 26)],
        "07_word_detail": [("ย้อนกลับ", "06_vocab_list", 16, 52, 48, 46), ("ฝึกคำนี้ทันที", "10_flashcard_swipe", 16, 738, 361, 52)],
        "08_add_edit_import": [("ย้อนกลับ", "06_vocab_list", 16, 52, 48, 46), ("บันทึกคำศัพท์", "06_vocab_list", 16, 436, 361, 50)],
        "09_practice_setup": [("ปิดชีต", "04_ios_widget_home", 0, 40, 393, 80), ("Flashcard", "10_flashcard_swipe", 24, 598, 166, 110), ("4 ทักษะ", "11_quiz_wallpaper", 203, 598, 166, 110), ("เริ่มรอบฝึก", "10_flashcard_swipe", 24, 730, 345, 54)],
        "10_flashcard_swipe": [("ย้อนกลับ", "09_practice_setup", 16, 52, 48, 46), ("สลับไป 4 ทักษะ", "11_quiz_wallpaper", 20, 724, 353, 52)],
        "11_quiz_wallpaper": [("ออก", "09_practice_setup", 16, 52, 70, 44), ("ไปฝึกพูด", "12_speak_practice", 34, 716, 325, 48)],
        "12_speak_practice": [("ย้อนกลับ", "11_quiz_wallpaper", 16, 52, 48, 46), ("ไปต่อเรียงตัวอักษร", "13_word_scramble_diff", 20, 650, 353, 54), ("ข้าม", "13_word_scramble_diff", 20, 720, 353, 42)],
        "13_word_scramble_diff": [("ย้อนกลับ", "12_speak_practice", 16, 52, 48, 46), ("ตรวจคำตอบ", "14_sentence_builder", 20, 606, 353, 54)],
        "14_sentence_builder": [("ย้อนกลับ", "13_word_scramble_diff", 16, 52, 48, 46), ("ตรวจประโยค", "15_score_share_card", 20, 612, 353, 54)],
        "15_score_share_card": [("ย้อนกลับ", "04_ios_widget_home", 16, 52, 48, 46), ("ดูกราฟสถิติ", "16_retention_analytics", 20, 718, 353, 46)],
        "16_retention_analytics": [("ย้อนกลับ", "04_ios_widget_home", 16, 52, 48, 46)],
        "17_quests_badges": [("ย้อนกลับ", "04_ios_widget_home", 16, 52, 48, 46)],
        "18_motivational_shop": [("พรีวิว Cyber Midnight", "19_wallpaper_preview", 203, 286, 174, 218), *nav_tabs],
        "19_wallpaper_preview": [("ย้อนกลับ", "18_motivational_shop", 16, 52, 48, 46), ("ติดตั้งวอลเปเปอร์", "11_quiz_wallpaper", 32, 706, 329, 48), ("กลับร้านค้า", "18_motivational_shop", 100, 766, 193, 28)],
        "20_profile_comfort_settings": [("ภารกิจ & เหรียญตรา", "17_quests_badges", 16, 494, 361, 52), ("กราฟสถิติความจำ", "16_retention_analytics", 16, 552, 361, 52), ("ออกจากระบบ", "01_login", 16, 680, 361, 46), *nav_tabs],
    }

    frames_dir = out_dir / "frames_20_v2"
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

    pills = "".join(f'<button onclick="go(\'{k}\')">{html.escape(k[:2] + " " + lbl)}</button>' for k, lbl in screens_meta)
    proto_html = out_dir / "LexiQuest-Thesis-20-v2-Prototype.html"
    proto_html.write_text(
        f"""<!doctype html>
<html lang="th"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>LexiQuest-Thesis V2 · Editorial Lumina Prototype</title>
<style>
*{{box-sizing:border-box;font-family:'Noto Sans Thai',system-ui,sans-serif}}
body{{margin:0;background:linear-gradient(160deg,#ECEFFA 0%,#F5F6FB 60%,#EAEDF6 100%);color:#141838;min-height:100vh;display:flex;flex-direction:column;align-items:center;padding:18px;gap:14px}}
header{{max-width:1040px;width:100%;background:rgba(255,255,255,0.88);backdrop-filter:blur(12px);border:1px solid #fff;border-radius:20px;padding:12px 16px;display:flex;flex-wrap:wrap;gap:6px;align-items:center;box-shadow:0 8px 24px rgba(20,24,56,0.08)}}
header strong{{margin-right:8px;color:#2D358A}}
header button{{border:none;background:#EEF0F7;color:#141838;border-radius:10px;padding:5px 10px;font-size:11.5px;cursor:pointer;font-weight:600}}
header button:hover{{background:#2D358A;color:#fff}}
main{{width:393px;max-width:100%;background:#F5F6FB;border-radius:44px;overflow:hidden;box-shadow:0 24px 60px rgba(20,24,56,0.20);border:6px solid #C1C9DC;position:relative}}
section{{position:relative;aspect-ratio:393/852}}
img{{width:100%;height:100%;display:block}}
a{{position:absolute;border-radius:14px;transition:background .15s}}
a:hover{{background:rgba(45,53,138,0.12);outline:1.5px dashed rgba(45,53,138,0.55)}}
</style></head>
<body>
<header><strong>LexiQuest V2 · Editorial Lumina (20 Screens):</strong>{pills}</header>
<main>{''.join(sections)}</main>
<script>
const stack = ['04_ios_widget_home'];
function render(id) {{
  const el = document.getElementById(id) || document.getElementById('04_ios_widget_home');
  document.querySelectorAll('section').forEach(s => s.hidden = true);
  el.hidden = false;
  document.title = el.dataset.title + ' · LexiQuest V2';
}}
function go(t) {{
  if (t === '@back') {{ if (stack.length > 1) stack.pop(); render(stack[stack.length - 1]); return; }}
  if (stack[stack.length - 1] !== t) stack.push(t);
  render(t);
}}
document.addEventListener('click', e => {{ const a = e.target.closest('a'); if (!a) return; e.preventDefault(); go(a.getAttribute('href').slice(1)); }});
const init = location.hash.slice(1) || '04_ios_widget_home';
stack[0] = init; render(init);
</script></body></html>""",
        encoding="utf-8",
    )
    return proto_html


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    board = EditorialBoard(width=BOARD_W, height=BOARD_H)

    board.text(73, 56, "LEXIQUEST THESIS 2569 · V2 EDITORIAL LUMINA (60-30-10 · iOS 26 LIQUID GLASS)", 26, "#141838", 900, latin_display=True)
    board.text(
        73, 84,
        "เวอร์ชัน 2 (ไม่ทับ V1): กฎสี 60-30-10 · Specular Top-Rim ไร้เส้นขอบหนา · Custom Vector Duotone 100% · เหรียญตรา 3D Medallion · Dynamic Seed Color · EN/TH Font Pairing",
        13.5, "#5D657E", 500,
    )

    for ry, rlabel in [
        (106, "ROW 1: AUTH & 60-30-10 EDITORIAL BENTO HOME (Golden Time Hero · Tinted Glass Mode Cards · Custom Vector Icons)"),
        (1026, "ROW 2: VOCAB STUDIO & WORD DETAIL (Borderless Specular Cards · Vector Duotone Icons · FSRS 5-Dot · Lemma & Longdo)"),
        (1946, "ROW 3: FLASHCARD SWIPE & DYNAMIC SEED COLOR (Sunset Aurora Coral-Amber Tint · 3D Stacked Deck · Nebula Acoustic)"),
        (2866, "ROW 4: LETTER-DIFF, POS SENTENCE, SHARE CARD & ANALYTICS (Tabular Editorial Numbers · 5-Level FSRS & 7-Day Activity)"),
        (3786, "ROW 5: 3D METALLIC MEDALLIONS, SHOP, CYBER SEED PREVIEW & COMFORT MODE (Zero Emojis · Cyan-Teal Dynamic Seed)"),
    ]:
        board.text(73, ry, rlabel, 13.2, "#2D358A", 800)

    screens = [
        ("01_login", "เข้าสู่ระบบ", "SCREEN 01", "V2 · UC-01", "Ceramic + Lexi", draw_01_login, True),
        ("02_register", "สมัครสมาชิก", "SCREEN 02", "V2 · UC-02", "2-Step Flow", draw_02_register, True),
        ("03_verify_email", "ยืนยันอีเมล", "SCREEN 03", "V2 · UC-03", "Cheering Lexi", draw_03_verify_email, True),
        ("04_ios_widget_home", "Widget Home", "SCREEN 04", "V2 · 60-30-10", "Golden Sole Hero", draw_04_ios_widget_home, True),
        ("05_categories", "คลังหมวดหมู่", "SCREEN 05", "V2 · UC-05/06", "Duotone Vector", draw_05_categories, True),
        ("06_vocab_list", "รายการคำศัพท์", "SCREEN 06", "V2 · UC-07-04", "POS + 5-Dot FSRS", draw_06_vocab_list, True),
        ("07_word_detail", "รายละเอียดคำ", "SCREEN 07", "V2 · Detail", "Obsidian Hero", draw_07_word_detail, True),
        ("08_add_edit_import", "เพิ่ม/ดึง API", "SCREEN 08", "V2 · Import", "Add & Datamuse", draw_08_add_edit_import, True),
        ("09_practice_setup", "ตั้งค่าก่อนฝึก", "SCREEN 09", "V2 · Setup", "Liquid Sheet", draw_09_practice_setup, False),
        ("10_flashcard_swipe", "Flashcard ปัด", "SCREEN 10", "V2 · UC-11", "Editorial Deck", draw_10_flashcard_swipe, True),
        ("11_quiz_wallpaper", "Quiz วอลเปเปอร์", "SCREEN 11", "V2 · Seed Warm", "Sunset Coral Tint", draw_11_quiz_wallpaper, False),
        ("12_speak_practice", "ฝึกออกเสียง", "SCREEN 12", "V2 · Speak", "Nebula + ELSA", draw_12_speak_practice, False),
        ("13_word_scramble_diff", "เรียงอักษร Diff", "SCREEN 13", "V2 · Diff", "Bokseub Keycaps", draw_13_word_scramble_diff, True),
        ("14_sentence_builder", "เรียงประโยค", "SCREEN 14", "V2 · POS", "Offline A1 Engine", draw_14_sentence_builder, True),
        ("15_score_share_card", "สรุปผล & แชร์", "SCREEN 15", "V2 · UC-14", "9:16 Obsidian", draw_15_score_share_card, True),
        ("16_retention_analytics", "กราฟวิเคราะห์", "SCREEN 16", "V2 · Charts", "Editorial Metrics", draw_16_retention_analytics, True),
        ("17_quests_badges", "ภารกิจ/เหรียญ", "SCREEN 17", "V2 · UC-13", "3D Medallions", draw_17_quests_badges, True),
        ("18_motivational_shop", "ร้านค้ารางวัล", "SCREEN 18", "V2 · UC-10", "Vector Shield", draw_18_motivational_shop, True),
        ("19_wallpaper_preview", "พรีวิวธีม", "SCREEN 19", "V2 · Seed Cyan", "Cyber Midnight", draw_19_wallpaper_preview, False),
        ("20_profile_comfort_settings", "โปรไฟล์/ตั้งค่า", "SCREEN 20", "V2 · UC-04/14", "Comfort Mode", draw_20_profile_comfort_settings, True),
    ]

    for idx, (sid, _, code, badge, pillar, fn, ambient) in enumerate(screens):
        r, c = divmod(idx, 4)
        phone = PhoneV2(board, XS[c], YS[r], sid, code, badge, pillar, ambient=ambient)
        fn(phone)

    svg_path = OUT / "definitive-thesis-20-v2.svg"
    png_path = OUT / "definitive-thesis-20-v2.png"
    fc_path = OUT / "LexiQuest-Thesis-20-v2.figcraft"

    svg_text = board.to_svg()
    svg_path.write_text(svg_text, encoding="utf-8")

    res = subprocess.run([CLI, "convert", str(svg_path), str(fc_path)], capture_output=True, encoding="utf-8")
    if res.returncode != 0:
        with tempfile.TemporaryDirectory(prefix="lqv2-svg-fc-") as td:
            clean_svg = Path(td) / "clean.svg"
            clean_svg.write_text(normalize_svg_for_figcraft(svg_text), encoding="utf-8")
            res2 = subprocess.run([CLI, "convert", str(clean_svg), str(fc_path)], capture_output=True, encoding="utf-8")
            if res2.returncode != 0:
                raise RuntimeError(f"figcraft-cli convert failed:\n1) {res.stderr}\n2) {res2.stderr}")
    info = subprocess.run([CLI, "info", str(fc_path)], capture_output=True, encoding="utf-8").stdout

    render_svg_to_png_playwright(svg_path, png_path, board.width, board.height)
    slice_frames_and_build_boards(png_path, OUT, [s[0] for s in screens])
    proto_html = build_interactive_html(OUT, [(s[0], s[1]) for s in screens])

    print("=== V2 EDITORIAL LUMINA BLUEPRINT SUCCESS ===")
    print(info.strip()[:1200])
    print(f"Master PNG: {png_path} ({png_path.stat().st_size:,} bytes)")
    print(f"Native FigCraft: {fc_path} ({fc_path.stat().st_size:,} bytes)")
    print(f"Interactive Prototype: {proto_html} ({proto_html.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
