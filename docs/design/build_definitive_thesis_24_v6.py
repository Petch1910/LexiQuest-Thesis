#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LexiQuest-Thesis 2569 · VERSION 6 ("Lumina Definitive 24-Screen Release Blueprint")
Canonical Drive D workspace: D:\\LexiQuest-Thesis\\docs\\design\\
Strictly non-destructive: outputs only *_v6 / *-v6 artifacts alongside V1–V5.5.

Closes ALL 6 Systemic & UX Gaps discovered in the 2024 vs V5.5 Visual Audit:
  1) GAP #1 — First-Time Quick Onboarding (Screen 04) + Day-1 Zero-State Home (Screen 06)
  2) GAP #2 — Dedicated Standalone Speak STT Screen + Quiet-Room / Mic-Denied Fallback (Screen 12)
  3) GAP #3 — Concrete Modal/Bottom Sheets: Add/Edit Category Sheet (Screen 07), Bulk Manage Toolbar (Screen 08),
              and Edit Profile / Daily Goal / Quiet-Hours Reminder Sheet (Screen 24)
  4) GAP #4 — Authentic Firebase Auth Magic-Link Recovery & Email Verification (Screen 03 — zero fake OTP boxes!)
  5) GAP #5 — Instant "ซ่อม 2 คำที่ตอบผิดทันที" Button on Celebration Screen (Screen 18) + 4-Skill Mastery Combo
              opt-in on Exam Hub (Screen 11)
  6) GAP #6 — Offline Sync Indicator Pill (Screen 05, 19, 23) + Golden Time Reminder & Quiet Hours (Screen 24)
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
    BOARD_W,
    CLI,
    XS,
    EditorialBoard,
    draw_icon,
    normalize_svg_for_figcraft,
    render_svg_to_png_playwright,
)
from build_definitive_thesis_20_v5 import (  # noqa: E402
    draw_heart,
    draw_lexi_v5,
    draw_medal_badge,
    draw_tick_ring,
    draw_wave_line,
)
from build_definitive_thesis_20_v5_5 import (  # noqa: E402
    PhoneV55,
    draw_01_login,
    draw_02_register,
    draw_07_word_detail,
    draw_08_4way_import,
    draw_10_flashcard,
    draw_11_meaning_quiz,
    draw_12_audio_dictation,
    draw_13_matching_pairs,
    draw_14_sentence_builder,
    draw_17_quests_badges,
    draw_18_reward_shop,
    draw_19_theme_preview,
    init_v5_5_defs,
)

# 6 Rows × 4 Columns = 24 Screens!
YS_V6 = [150, 1110, 2070, 3030, 3990, 4950]
BOARD_H_V6 = 5900


# ==============================================================================
# NEW & UPGRADED V6 SCREENS (CLOSING ALL 6 GAPS!)
# ==============================================================================

def draw_v6_02_register(p: PhoneV55) -> None:
    """V6 Hardened Register: Single-page + Age input + Mandatory PDPA / Guardian Research Consent Checkbox!"""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("สร้างบัญชีใหม่")

    b.text(x + 24, y + 124, "เริ่มต้นเส้นทางคำศัพท์ของคุณ", 20, p.ink, 900)
    b.text(x + 24, y + 146, "สมัครง่ายในหน้าเดียว พร้อมยืนยันสิทธิ์ข้อมูลส่วนบุคคล", 11.4, p.muted, 500)

    p.card(x + 20, y + 164, 353, 444, 26, specular=True)
    # Row 1: Nickname + Age side-by-side!
    b.text(x + 38, y + 190, "ชื่อเล่น", 11.6, p.ink, 700)
    b.rect(x + 36, y + 198, 212, 44, p.container, 14)
    b.text(x + 50, y + 225, "ณฐพงษ์", 12.8, p.ink, 600)

    b.text(x + 258, y + 190, "อายุ (ปี)", 11.6, p.ink, 700)
    b.rect(x + 256, y + 198, 99, 44, p.container, 14)
    b.text(x + 305.5, y + 225, "21 ปี", 12.8, p.ink, 700, anchor="middle")

    fy = y + 266
    for idx, (lbl, val, is_lat) in enumerate([
        ("อีเมลผู้ใช้งาน", "natapong@kmutnb.ac.th", True),
        ("รหัสผ่าน (อย่างน้อย 6 ตัวอักษร)", "••••••••••••", False),
        ("ยืนยันรหัสผ่านอีกครั้ง", "••••••••••••", False),
    ]):
        b.text(x + 38, fy, lbl, 11.6, p.ink, 700)
        b.rect(x + 36, fy + 8, 319, 44, "#FFFFFF" if idx == 0 else p.container, 14,
               stroke=p.brand if idx == 0 else "none", stroke_w=1.5)
        b.text(x + 50, fy + 35, val, 12.8, p.ink, 600, latin_display=is_lat)
        fy += 74

    # Mandatory Thai PDPA (มาตรา 20: ≥20 ปีบริบูรณ์ หรือได้รับความยินยอมผู้ปกครอง) Consent Checkbox!
    b.rect(x + 36, y + 494, 319, 98, p.brand_tint, 16, stroke="#D4DAFC")
    b.rect(x + 48, y + 510, 20, 20, p.brand, 6)
    draw_icon(b, "check", x + 58, y + 520, 12, "#FFFFFF", "#FFFFFF")
    b.text(x + 76, y + 520, "ยินยอมนโยบายความเป็นส่วนตัว (PDPA)", 11.4, "#1E1B4B", 800)
    b.text(x + 76, y + 539, "ยืนยันอายุ ≥20 ปีบริบูรณ์ (หรือผู้ปกครองยินยอมตาม", 10.1, "#4338CA", 600)
    b.text(x + 76, y + 556, "พ.ร.บ. PDPA) เพื่อเก็บสถิติวิจัยแบบไม่ระบุตัวตน", 10.1, "#4338CA", 600)
    b.text(x + 76, y + 577, "อ่านรายละเอียดนโยบายข้อมูลวิจัย ↗", 10.4, p.brand, 800)

    p.tactile_cta(x + 20, y + 628, 353, 50, "สมัครสมาชิกและส่งลิงก์ยืนยันอีเมล", r=18)

    p.card(x + 20, y + 694, 353, 46, 18, fill=p.surface, shadow=False)
    b.text(x + 196.5, y + 722, "มีบัญชีอยู่แล้ว? กลับเข้าสู่ระบบ", 12.6, p.ink, 700, anchor="middle")

    p.card(x + 20, y + 752, 353, 56, 20, fill=p.emerald_tint, stroke="none", shadow=False)
    draw_lexi_v5(b, x + 56, y + 780, scale=0.56, mood="happy")
    b.text(x + 88, y + 776, "ปลอดภัย 100% · ถอนความยินยอมหรือลบบัญชีได้ทุกเมื่อ", 10.6, p.emerald_dark, 800)
    b.text(x + 88, y + 793, "ส่งลิงก์ยืนยันอีเมลอัตโนมัติหลังกดสมัครสมาชิก", 10.2, "#065F46", 600)


def draw_v6_03_firebase_magic_link(p: PhoneV55) -> None:
    """GAP #4 CLOSED: Authentic Firebase Email Action Links (sendEmailVerification / sendPasswordResetEmail + user.reload())."""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("ยืนยันอีเมลและกู้รหัสผ่าน")

    b.rect(x + 20, y + 106, 353, 44, p.container, 22)
    b.rect(x + 24, y + 110, 172, 36, p.surface, 18, filter_id="v5_card")
    b.text(x + 110, y + 133, "ลิงก์กู้รหัสผ่าน", 12.2, p.brand, 800, anchor="middle")
    b.text(x + 284, y + 133, "ยืนยันอีเมลใหม่", 12.2, p.muted, 700, anchor="middle")

    p.card(x + 20, y + 168, 353, 356, 28, specular=True)
    b.circle(x + 196.5, y + 230, 42, p.brand_tint)
    draw_lexi_v5(b, x + 196.5, y + 230, scale=0.98, mood="cheering")

    b.rect(x + 102, y + 284, 189, 28, p.emerald_tint, 14)
    b.text(x + 196.5, y + 302, "✓ ส่งลิงก์ทางอีเมลเรียบร้อยแล้ว", 11.2, p.emerald_dark, 800, anchor="middle")

    b.text(x + 196.5, y + 340, "เปิดอีเมลแล้วแตะลิงก์ยืนยัน", 18, p.ink, 900, anchor="middle")
    b.text(x + 196.5, y + 365, "natapong@kmutnb.ac.th", 13.2, p.brand, 800, anchor="middle", latin_display=True)

    # Clear 2-Step Authentic Magic-Link Visual Guide + Cross-Device / No-Mail-App Fallback
    p.card(x + 38, y + 382, 317, 74, 16, fill=p.container, stroke="none", shadow=False)
    b.text(x + 52, y + 404, "1. แตะลิงก์ในอีเมล (เช็กอีเมลขยะ · เปิดข้ามเครื่องได้)", 10.8, p.ink, 700)
    b.text(x + 52, y + 425, "2. หากลิงก์ไม่เด้งกลับ ให้กลับมาแตะปุ่มตรวจสอบด้านล่าง", 10.6, p.muted, 600)
    b.text(x + 52, y + 445, "ไม่มีแอปเมล? เปิดดูลิงก์ผ่านเว็บเบราว์เซอร์ได้ทันที", 10.4, p.brand, 700)

    b.rect(x + 38, y + 466, 317, 46, p.amber_tint, 16)
    draw_icon(b, "clock", x + 62, y + 489, 16, p.amber_dark, "#FCD34D")
    b.text(x + 206, y + 486, "กำลังรอการยืนยัน · ส่งลิงก์ซ้ำได้ใน 01:00", 11.2, p.amber_dark, 800, anchor="middle")
    b.text(x + 206, y + 503, "คูลดาวน์ 60 วินาที ป้องกันการส่งซ้ำถี่เกินกำหนด", 10.4, "#92400E", 600, anchor="middle")

    p.tactile_cta(x + 20, y + 548, 353, 50, "ฉันแตะลิงก์แล้ว — ตรวจสอบสถานะ", "url(#v55_emerald_bevel)", "#047857", r=18)

    p.card(x + 20, y + 616, 353, 48, 18, fill=p.surface, stroke=p.brand, stroke_w=1.2, shadow=False)
    b.text(x + 196.5, y + 645, "เปิดแอปอีเมลบนเครื่อง  ↗", 13, p.brand, 800, anchor="middle")

    p.card(x + 20, y + 678, 353, 46, 18, fill=p.surface, shadow=False)
    b.text(x + 196.5, y + 706, "แก้ไขอีเมลที่กรอก", 12.6, p.ink, 700, anchor="middle")
    b.text(x + 196.5, y + 754, "กลับสู่หน้าเข้าสู่ระบบ", 12.4, p.muted, 700, anchor="middle")


def draw_v6_04_onboarding_setup(p: PhoneV55) -> None:
    """GAP #1 CLOSED (Part A): 1-Page First-Time Quick Onboarding (Daily Goal + Starter A1 Packs + Reminder Time)."""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()

    # Friendly Welcome Header
    b.rect(x + 20, y + 52, 108, 26, p.brand_tint, 13)
    b.text(x + 74, y + 69, "ตั้งค่าวันแรก", 11, p.brand, 800, anchor="middle")
    b.text(x + 373, y + 69, "ข้ามไปก่อน", 11.6, p.muted, 700, anchor="end")

    draw_lexi_v5(b, x + 56, y + 124, scale=0.78, mood="cheering")
    b.text(x + 98, y + 114, "ยินดีต้อนรับ, ณฐพงษ์!", 19, p.ink, 900)
    b.text(x + 98, y + 138, "ตั้งเป้าหมายสั้นๆ 3 อย่าง พร้อมเริ่มฝึกทันที", 11.8, p.muted, 500)

    # Step 1: Daily Goal Selection
    p.card(x + 16, y + 170, 361, 132, 24, specular=True)
    b.text(x + 32, y + 198, "1. เป้าหมายคำศัพท์ต่อวัน", 13.2, p.ink, 900)
    b.text(x + 32, y + 218, "ปรับเปลี่ยนภายหลังได้ตลอดเวลา", 10.8, p.muted, 500)
    gx = x + 30
    for glbl, gsub, sel in [("10 คำ", "สบายๆ 3 น.", False), ("20 คำ", "แนะนำ 5 น.", True), ("30 คำ", "เข้มข้น 8 น.", False)]:
        b.rect(gx, y + 232, 106, 56, "url(#v55_indigo_bevel)" if sel else p.container, 16)
        b.text(gx + 53, y + 258, glbl, 14, "#FFFFFF" if sel else p.ink, 900, anchor="middle")
        b.text(gx + 53, y + 277, gsub, 10.5, "#E0E7FF" if sel else p.muted, 600, anchor="middle")
        gx += 113

    # Step 2: Pick Starter A1 Word Packs (So Day-1 is immediately ready!)
    p.card(x + 16, y + 316, 361, 212, 24, specular=True)
    b.text(x + 32, y + 344, "2. เลือกชุดคำพื้นฐาน A1 ที่อยากเริ่มก่อน", 13.2, p.ink, 900)
    b.text(x + 32, y + 364, "โหลดเข้าคลังให้อัตโนมัติ พร้อมเสียงและประโยค", 10.8, p.muted, 500)
    packs = [
        ("การท่องเที่ยว (Travel)", "30 คำ · สนามบิน โรงแรม การเดินทาง", True),
        ("อาหารและเครื่องดื่ม (Food)", "25 คำ · เมนู รสชาติ การสั่งอาหาร", True),
        ("ชีวิตประจำวัน (Daily Life)", "40 คำ · เวลา กิจวัตร การทักทาย", False),
    ]
    py = y + 378
    for pttl, psub, chk in packs:
        b.rect(x + 30, py, 333, 44, p.brand_tint if chk else p.container, 14,
               stroke=p.brand if chk else "none", stroke_w=1.3)
        b.rect(x + 42, py + 12, 20, 20, p.brand if chk else "#FFFFFF", 6, stroke=p.border if not chk else "none")
        if chk:
            draw_icon(b, "check", x + 52, py + 22, 12, "#FFFFFF", "#FFFFFF")
        b.text(x + 72, py + 21, pttl, 12, p.ink, 800)
        b.text(x + 72, py + 37, psub, 10.5, p.muted, 500)
        py += 50

    # Step 3: Golden Time Reminder Hour
    p.card(x + 16, y + 542, 361, 106, 24)
    b.text(x + 32, y + 570, "3. เวลาแจ้งเตือนช่วงเวลาทอง", 13.2, p.ink, 900)
    b.text(x + 32, y + 590, "เตือนเบาๆ ก่อนคำศัพท์จะเริ่มลืม (ปิดได้ทุกเมื่อ)", 10.8, p.muted, 500)
    rx = x + 30
    for rlbl, sel in [("08:00 น.", False), ("12:30 น.", False), ("20:00 น.", True)]:
        b.rect(rx, y + 602, 106, 34, p.amber_tint if sel else p.container, 14,
               stroke=p.amber if sel else "none", stroke_w=1.3)
        b.text(rx + 53, y + 623.5, rlbl, 11.4, p.amber_dark if sel else p.muted, 800 if sel else 600, anchor="middle")
        rx += 113

    p.card(x + 16, y + 662, 361, 42, 16, fill=p.emerald_tint, stroke="none", shadow=False)
    b.text(x + 196.5, y + 688, "✓ พร้อมโหลดชุดคำเริ่มต้น 55 คำลงคลังของคุณ", 11.6, p.emerald_dark, 800, anchor="middle")

    p.tactile_cta(x + 16, y + 720, 361, 52, "เริ่มเรียนวันแรกกับ Lexi  →", r=22)


def draw_v6_05_unified_home(p: PhoneV55) -> None:
    """V6.3 Ergonomic Daily Home (360×800 Ready): ONE Uncontested Hero CTA Above-the-Fold (Merged Golden Time!),
    Compact Word-of-Day Peek (Zero Competing Buttons), Clean 2×2 Bento, and 4-State Sync Pill."""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()

    # Header: Greeting + Sync Pill + Goal Ring
    draw_lexi_v5(b, x + 46, y + 80, scale=0.64, mood="happy", accessory="glasses")
    b.text(x + 82, y + 70, "สวัสดี, ณฐพงษ์", 20, p.ink, 900)
    b.text(x + 82, y + 91, "Lv.4 · 53 แต้ม · ⭐ 3", 11, p.muted, 600)
    b.rect(x + 206, y + 76, 86, 20, p.emerald_tint, 10)
    b.text(x + 249, y + 90, "● ซิงก์แล้ว", 10.2, p.emerald_dark, 800, anchor="middle")

    draw_tick_ring(b, x + 338, y + 80, 30, 24, 17, p.brand, "#DCE1EE", tick_len=6.5, stroke_w=2.8)
    b.text(x + 338, y + 83, "14/20", 11.8, p.ink, 900, anchor="middle", latin_display=True)
    b.text(x + 338, y + 96, "เป้าวัน", 10.2, p.muted, 700, anchor="middle")

    # Compact 5-Day Streak Strip
    p.card(x + 16, y + 116, 361, 40, 20, fill=p.surface, shadow=False)
    draw_icon(b, "flame", x + 36, y + 136, 15, p.amber, "#FDE68A")
    b.text(x + 50, y + 140.5, "สตรีค 5 วัน", 11.4, "#92400E", 900)
    sx = x + 136
    for dl, st in [("จ", "done"), ("อ", "done"), ("พ", "done"), ("พฤ", "done"), ("ศ", "today"), ("ส", "off"), ("อา", "off")]:
        cbg = p.amber if st == "today" else (p.amber_tint if st == "done" else p.container)
        cfg = "#FFFFFF" if st == "today" else ("#92400E" if st == "done" else p.muted)
        b.circle(sx, y + 136, 12.5, cbg)
        b.text(sx, y + 140, dl, 10.5, cfg, 800 if st != "off" else 600, anchor="middle")
        sx += 32

    # SINGLE UNCONTESTED HERO CTA CARD (Merged Golden Time + Primary Review Action — 100% Above-the-Fold on 360×800!)
    b.rect(x + 16, y + 170, 361, 166, "url(#v5_indigo_deep)", 26, filter_id="v55_hero_glow")
    b.rect(x + 32, y + 186, 186, 26, "rgba(251,191,36,0.22)", 13)
    draw_icon(b, "clock", x + 48, y + 199, 13, "#FDE68A", "#F59E0B")
    b.text(x + 132, y + 203, "ช่วงเวลาทอง · เหลือ 18 น.", 10.8, "#FDE68A", 800, anchor="middle")
    b.text(x + 32, y + 236, "ทบทวน 7 คำที่ถึงรอบวันนี้", 19, "#FFFFFF", 900)
    b.text(x + 32, y + 258, "ทวนก่อนลืม ใช้เวลา ~3 นาที  ·  รับ +20 แต้ม", 11.2, "#C7D2FE", 600)
    # Single Dominant Primary CTA Inside Hero!
    b.rect(x + 32, y + 275, 329, 46, "#047857", 18)
    b.rect(x + 32, y + 272, 329, 46, "url(#v55_emerald_bevel)", 18)
    b.text(x + 196.5, y + 300, "เริ่มทบทวนด่วน ~3 นาที (7 คำ)  →", 13.4, "#FFFFFF", 900, anchor="middle")

    # Compact Word-of-Day Peek Card (Non-competing quick glance + inline audio!)
    p.card(x + 16, y + 352, 361, 104, 22, specular=True)
    b.rect(x + 30, y + 366, 98, 22, p.brand_tint, 11)
    b.text(x + 79, y + 381, "คำแนะนำวันนี้", 10.4, p.brand, 800, anchor="middle")
    b.text(x + 30, y + 414, "airport", 24, p.ink, 900, latin_display=True)
    b.text(x + 124, y + 414, "สนามบิน · /ˈeə.pɔːt/", 12, p.muted, 600)
    b.text(x + 30, y + 439, "“ We arrive at the airport at 8 AM. ”", 11.2, p.ink, 500, latin_display=True)
    b.circle(x + 344, y + 404, 22, p.brand_tint)
    draw_icon(b, "speaker", x + 344, y + 404, 17, p.brand, "#818CF8")

    # 2×2 BENTO: Memory Progress (WCAG Verified Bars) + Exam Arcade Hub
    p.card(x + 16, y + 470, 174, 176, 24, specular=True)
    b.text(x + 30, y + 496, "ระดับความจำ", 13.2, p.ink, 900)
    b.text(x + 30, y + 514, "จำแม่น 68% · แตะดูกราฟ", 10.4, p.muted, 600)
    bx = x + 31
    for lbl, bh, col in [("1", 20, "#64748B"), ("2", 30, "#E11D48"), ("3", 44, "#B45309"),
                         ("4", 66, "#4F46E5"), ("5", 54, "#059669")]:
        b.rect(bx, y + 604 - bh, 22, bh, col, 7)
        b.text(bx + 11, y + 621, lbl, 10.5, p.muted, 700, anchor="middle", latin_display=True)
        bx += 30

    p.card(x + 203, y + 470, 174, 176, 24, fill=p.brand_tint, stroke="#D4DAFC")
    b.circle(x + 236, y + 502, 18, p.brand)
    draw_icon(b, "target", x + 236, y + 502, 16, "#FFFFFF", "#C7D2FE")
    b.text(x + 219, y + 544, "คลังแบบฝึกหัด", 14.4, "#1E1B4B", 900)
    b.text(x + 219, y + 564, "6 โหมด · สอบวัดผล", 10.8, "#4338CA", 600)
    b.text(x + 219, y + 582, "ซ่อมคำผิด 5 คำ", 10.8, p.rose_dark, 800)
    b.rect(x + 219, y + 596, 142, 36, "url(#v55_indigo_bevel)", 18)
    b.text(x + 290, y + 619, "เลือกโหมดฝึก →", 11.4, "#FFFFFF", 800, anchor="middle")

    # Quick Secondary Strip (Quests + 4-Way Import) with generous breathing space above Bottom Nav!
    p.card(x + 16, y + 662, 174, 66, 20)
    b.circle(x + 44, y + 695, 17, p.amber_tint)
    draw_icon(b, "trophy", x + 44, y + 695, 16, "#92400E", "#FDE68A")
    b.text(x + 68, y + 691, "ภารกิจ 2/3", 12.4, p.ink, 800)
    b.text(x + 68, y + 710, "รับเพิ่ม +25 แต้ม", 10.6, p.muted, 600)

    p.card(x + 203, y + 662, 174, 66, 20)
    b.circle(x + 231, y + 695, 17, p.emerald_tint)
    draw_icon(b, "book", x + 231, y + 695, 15, p.emerald_dark, "#6EE7B7")
    b.text(x + 255, y + 691, "เพิ่มคำ 4 วิธี", 12.4, p.ink, 800)
    b.text(x + 255, y + 710, "CSV · คลัง A1", 10.6, p.muted, 600)

    p.draw_bottom_nav(active_tab=0)


def draw_v6_06_home_empty_state(p: PhoneV55) -> None:
    """GAP #1 CLOSED (Part B): Clean, Friendly Day-1 Zero-State Home (When user has 0 words yet!)."""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()

    draw_lexi_v5(b, x + 46, y + 80, scale=0.64, mood="happy")
    b.text(x + 82, y + 72, "สวัสดี, ณฐพงษ์", 20.5, p.ink, 900)
    b.text(x + 82, y + 94, "Lv.1 ผู้เริ่มต้น  ·  0 แต้ม  ·  วันแรก!", 11.2, p.muted, 600)

    draw_tick_ring(b, x + 338, y + 80, 30, 24, 0, p.brand, "#DCE1EE", tick_len=6.5, stroke_w=2.8)
    b.text(x + 338, y + 83, "0/20", 11.8, p.ink, 900, anchor="middle", latin_display=True)
    b.text(x + 338, y + 96, "วันนี้", 10.5, p.muted, 700, anchor="middle")

    # Hero Zero-State Onboarding Card (Uncluttered & Encouraging!)
    p.card(x + 16, y + 132, 361, 354, 28, specular=True)
    b.circle(x + 196.5, y + 212, 52, p.brand_tint)
    draw_lexi_v5(b, x + 196.5, y + 212, scale=1.18, mood="cheering")
    b.rect(x + 114, y + 276, 165, 26, p.amber_tint, 13)
    b.text(x + 196.5, y + 293, "เริ่มต้นก้าวแรกของคุณ!", 11.2, p.amber_dark, 800, anchor="middle")

    b.text(x + 196.5, y + 330, "ยังไม่มีคำศัพท์ในคลังวันนี้", 18.5, p.ink, 900, anchor="middle")
    b.text(x + 196.5, y + 356, "โหลดชุดคำพื้นฐาน A1 ใน 1 แตะ หรือเพิ่มคำที่คุณอยากจำ", 11.6, p.muted, 500, anchor="middle")
    b.text(x + 196.5, y + 375, "เพื่อเริ่มเก็บสตรีควันที่ 1 ไปกับน้อง Lexi", 11.6, p.muted, 500, anchor="middle")

    p.tactile_cta(x + 36, y + 398, 321, 50, "โหลดชุดคำพื้นฐาน A1 ทันที (30 คำ)", r=20)
    b.text(x + 196.5, y + 472, "หรือ + เพิ่มคำศัพท์เองทีละคำ / วาง CSV", 12, p.brand, 800, anchor="middle")

    # Simple 3-Step First-Day Starter Checklist (Low Cognitive Load!)
    b.text(x + 20, y + 516, "ภารกิจเริ่มต้นวันแรก (รับโบนัส +30 แต้ม)", 12.8, p.ink, 900)
    sy = y + 530
    for num, ttl, sub, done in [
        ("1", "สมัครสมาชิกและตั้งเป้าหมายรายวัน", "สำเร็จแล้ว! รับ +10 แต้ม", True),
        ("2", "เพิ่มคำศัพท์ชุดแรกอย่างน้อย 5 คำ", "เลือกชุด A1 หรือพิมพ์เองก็ได้", False),
        ("3", "ลองเล่นแฟลชการ์ดหรือควิซ 1 รอบ", "เริ่มสะสมสตรีควันที่ 1 ทันที", False),
    ]:
        p.card(x + 16, sy, 361, 66, 20, fill=p.emerald_tint if done else p.surface,
               stroke=p.emerald if done else p.border)
        b.circle(x + 46, sy + 33, 16, p.emerald if done else p.brand_tint)
        if done:
            draw_icon(b, "check", x + 46, sy + 33, 14, "#FFFFFF", "#FFFFFF")
        else:
            b.text(x + 46, sy + 38, num, 13, p.brand, 900, anchor="middle", latin_display=True)
        b.text(x + 74, sy + 28, ttl, 12.2, p.emerald_dark if done else p.ink, 800)
        b.text(x + 74, sy + 47, sub, 10.6, p.muted, 500)
        sy += 74

    p.draw_bottom_nav(active_tab=0)


def draw_v6_07_categories_and_modal(p: PhoneV55) -> None:
    """GAP #3 CLOSED (Part A): Categories Behind + Clean Add/Edit Category Bottom Sheet Overlay!"""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    b.text(x + 20, y + 76, "คลังหมวดหมู่คำศัพท์", 22, p.ink, 900)
    b.rect(x + 278, y + 52, 99, 38, "url(#v55_indigo_bevel)", 19)
    b.text(x + 327.5, y + 76, "+ เพิ่มหมวด", 11.6, "#FFFFFF", 800, anchor="middle")

    # Background visible top category card (dimmed subtly behind sheet!)
    p.card(x + 16, y + 106, 361, 126, 22, specular=True)
    b.rect(x + 30, y + 122, 46, 46, p.brand_tint, 14)
    draw_icon(b, "plane", x + 53, y + 145, 20, p.brand, "#818CF8")
    b.text(x + 88, y + 140, "การท่องเที่ยว (Travel)", 14, p.ink, 900)
    b.text(x + 88, y + 160, "สนามบิน โรงแรม · พื้นฐาน A1", 11, p.muted, 500)
    draw_tick_ring(b, x + 344, y + 144, 18, 24, 18, p.brand, "#E2E7F2", tick_len=4.5, stroke_w=2.0)
    b.text(x + 344, y + 148, "75%", 10.5, p.ink, 800, anchor="middle", latin_display=True)
    b.rect(x + 88, y + 174, 84, 26, p.rose_tint, 13)
    b.text(x + 130, y + 191, "ทวนด่วน 4", 10.5, p.rose_dark, 800, anchor="middle")
    b.rect(x + 178, y + 174, 84, 26, p.brand_tint, 13)
    b.text(x + 220, y + 191, "ฟัง-สะกด", 10.5, p.brand, 800, anchor="middle")

    # Subtle scrim over background
    b.clip_open("v6_s07_scrim", x + 1, y + 1, p.w - 2, p.h - 2, 39)
    b.rect(x, y + 240, p.w, 612, "#0F172A", opacity=0.22)
    b.clip_close()

    # CONCRETE MODAL SHEET: สร้าง / แก้ไขหมวดหมู่คำศัพท์
    b.rect(x + 12, y + 258, 369, 578, "#FFFFFF", 30, stroke=p.border, stroke_w=1.2, filter_id="v5_nav")
    b.rect(x + 172, y + 270, 49, 5, "#CBD5E1", 2.5)
    b.text(x + 32, y + 306, "สร้างหมวดหมู่คำศัพท์ใหม่", 18, p.ink, 900)
    b.circle(x + 350, y + 298, 16, p.container)
    b.text(x + 350, y + 303, "✕", 12, p.muted, 800, anchor="middle")
    b.text(x + 32, y + 328, "จัดกลุ่มคำศัพท์ที่อยากจำตามเรื่องหรือวิชาเรียน", 11.4, p.muted, 500)

    b.text(x + 32, y + 362, "ชื่อหมวดหมู่", 12, p.ink, 800)
    b.rect(x + 30, y + 372, 333, 48, "#FFFFFF", 16, stroke=p.brand, stroke_w=1.6)
    b.text(x + 46, y + 401, "ศัพท์เตรียมสอบ TOEIC", 13.4, p.ink, 700)

    b.text(x + 32, y + 444, "คำอธิบายสั้นๆ (ไม่บังคับ)", 12, p.ink, 800)
    b.rect(x + 30, y + 454, 333, 46, p.container, 16)
    b.text(x + 46, y + 482, "คำศัพท์ธุรกิจและการทำงานพื้นฐาน", 12.2, p.muted, 500)

    b.text(x + 32, y + 524, "เลือกไอคอนประจำหมวด", 12, p.ink, 800)
    ix = x + 30
    for ico, sel in [("book", True), ("plane", False), ("food", False), ("paw", False), ("code", False), ("target", False)]:
        b.rect(ix, y + 536, 48, 48, p.brand_tint if sel else p.container, 14,
               stroke=p.brand if sel else "none", stroke_w=1.6)
        draw_icon(b, ico, ix + 24, y + 560, 20, p.brand if sel else p.muted, "#818CF8" if sel else "#CBD5E1")
        ix += 57

    b.text(x + 32, y + 610, "เลือกสีประจำหมวด", 12, p.ink, 800)
    cx = x + 48
    for col, sel in [(p.brand, True), (p.emerald, False), (p.amber, False), (p.rose, False), ("#7C3AED", False), ("#0EA5E9", False)]:
        if sel:
            b.circle(cx, y + 638, 19, "none", stroke=col, stroke_w=2.2)
        b.circle(cx, y + 638, 14, col)
        cx += 58

    p.tactile_cta(x + 30, y + 684, 333, 50, "บันทึกหมวดหมู่และเพิ่มคำศัพท์  →", r=20)
    p.card(x + 30, y + 750, 333, 46, 18, fill=p.surface, shadow=False)
    b.text(x + 196.5, y + 778, "ยกเลิก", 12.6, p.muted, 700, anchor="middle")


def draw_v6_08_vocab_list_bulk(p: PhoneV55) -> None:
    """V6.3 Keyboard-Safe Vocab List: Search Bar moved cleanly to Top (ZERO collision with Bulk Bar or Soft Keyboard!)."""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("การท่องเที่ยว (12 คำ)", "เสร็จสิ้น", p.brand_tint, p.brand)

    # Top Search Input (Never collides with bottom Bulk Action Bar or soft keyboard!)
    p.card(x + 16, y + 104, 361, 44, 22, fill=p.surface, shadow=False)
    draw_icon(b, "search", x + 40, y + 126, 15, p.muted, "#94A3B8")
    b.text(x + 58, y + 131, "ค้นหาคำศัพท์ EN / TH...", 11.8, p.muted, 500)
    b.rect(x + 286, y + 111, 82, 30, "url(#v55_indigo_bevel)", 15)
    b.text(x + 327, y + 130.5, "+ เพิ่มคำ", 10.8, "#FFFFFF", 800, anchor="middle")

    # 1-Tap Filter Chips
    fx = x + 16
    for flbl, act in [("ทั้งหมด 12", True), ("ถึงรอบทวน 3", False), ("คำใหม่ 2", False), ("จำแม่น 5", False)]:
        fw = len(flbl) * 7.2 + 20
        b.rect(fx, y + 160, fw, 30, p.ink if act else p.surface, 15, stroke="none" if act else p.border)
        b.text(fx + fw / 2, y + 179.5, flbl, 10.6, "#FFFFFF" if act else p.muted, 700, anchor="middle")
        fx += fw + 6

    wy = y + 202
    for en, ipa, th, pos, lv, due, is_due, sel in [
        ("airport", "/ˈeə.pɔːt/", "สนามบิน", "คำนาม", 4, "ทวนอีก 6 วัน", False, False),
        ("platform", "/ˈplæt.fɔːm/", "ชานชาลา", "คำนาม", 3, "ทวนอีก 2 วัน", False, True),
        ("ticket", "/ˈtɪk.ɪt/", "ตั๋วโดยสาร", "คำนาม", 5, "จำได้แม่นยำ", False, False),
        ("travel", "/ˈtræv.əl/", "เดินทาง", "คำกริยา", 2, "ถึงรอบทบทวนวันนี้", True, True),
    ]:
        pfg = p.emerald_dark if pos == "คำกริยา" else p.brand
        pbg = p.emerald_tint if pos == "คำกริยา" else p.brand_tint
        p.card(x + 16, wy, 361, 112, 20, fill=p.brand_tint if sel else p.surface,
               stroke=p.brand if sel else p.border, stroke_w=1.6 if sel else 1.0)
        b.rect(x + 28, wy + 45, 20, 20, p.brand if sel else "#FFFFFF", 6, stroke=p.brand if sel else "#CBD5E1")
        if sel:
            draw_icon(b, "check", x + 38, wy + 55, 12, "#FFFFFF", "#FFFFFF")
        b.text(x + 60, wy + 34, en, 17, p.ink, 900, latin_display=True)
        b.rect(x + 148, wy + 17, 56, 22, pbg, 11)
        b.text(x + 176, wy + 32, pos, 10.5, pfg, 800, anchor="middle")
        for di in range(5):
            b.rect(x + 212 + di * 10, wy + 24, 6.5, 9, pfg if di < lv else p.container, 2)
        b.text(x + 60, wy + 61, f"{th}  ·  {ipa}", 12, p.ink, 600)
        b.text(x + 60, wy + 88, f"● {due}", 10.8, p.rose_dark if is_due else p.muted, 700)
        b.circle(x + 344, wy + 56, 20, "#FFFFFF" if sel else p.brand_tint)
        draw_icon(b, "speaker", x + 344, wy + 56, 16, p.brand, "#818CF8")
        wy += 120

    # Dedicated Bottom Bulk Action Bar (Appears ONLY during multi-select; Soft-Delete + 6s Undo!)
    p.card(x + 16, y + 710, 361, 86, 24, fill="#1E1B4B", stroke="none")
    b.text(x + 34, y + 738, "เลือกไว้ 2 คำ", 13.2, "#FFFFFF", 900)
    b.text(x + 34, y + 760, "ลบแล้วกดเลิกทำได้ใน 6 วิ", 10.4, "#C7D2FE", 500)
    b.rect(x + 188, y + 732, 86, 40, "rgba(255,255,255,0.16)", 18)
    b.text(x + 231, y + 757, "ฝึก 2 คำนี้", 11, "#FFFFFF", 800, anchor="middle")
    b.rect(x + 282, y + 732, 82, 40, p.rose, 18)
    b.text(x + 323, y + 757, "ลบที่เลือก", 11, "#FFFFFF", 800, anchor="middle")


def draw_v6_11_exam_hub(p: PhoneV55) -> None:
    """V6 Exam Hub: 6 Modes + Weakness Clinic + Speed Exam + 4-Skill Mastery Combo Opt-In!"""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("คลังแบบฝึกและทดสอบ", "6 โหมด", p.brand_tint, p.brand)

    p.card(x + 16, y + 106, 174, 132, 24, fill=p.rose_tint, stroke="#FECDD3")
    b.circle(x + 48, y + 136, 18, p.rose)
    draw_icon(b, "flame", x + 48, y + 136, 16, "#FFFFFF", "#FEF08A")
    b.text(x + 30, y + 178, "คลินิกซ่อมคำผิด", 14, p.rose_dark, 900)
    b.text(x + 30, y + 198, "คัดเฉพาะ 5 คำที่ผิดบ่อย", 11, "#9F1239", 600)
    b.text(x + 30, y + 221, "เข้าซ่อมคำ →", 11.2, p.rose_dark, 800)

    b.rect(x + 203, y + 106, 174, 132, "url(#v5_indigo_deep)", 24, filter_id="v55_hero_glow")
    b.circle(x + 235, y + 134, 17, "rgba(255,255,255,0.16)")
    draw_icon(b, "clock", x + 235, y + 134, 15, "#FFFFFF", "#A5B4FC")
    b.rect(x + 266, y + 122, 98, 22, "rgba(251,191,36,0.22)", 11)
    b.text(x + 315, y + 136.5, "Pre / Post", 10.2, "#FDE68A", 800, anchor="middle", latin_display=True)
    b.text(x + 217, y + 174, "สอบวัดผลวิจัย", 13.8, "#FFFFFF", 900)
    b.text(x + 217, y + 194, "Pre-test พร้อมสอบ", 10.6, "#A7F3D0", 700)
    b.text(x + 217, y + 214, "Post-test ล็อก 168 ชม.", 10.2, "#C7D2FE", 600)

    b.text(x + 20, y + 264, "เลือกโหมดแบบฝึกหัด (รู้เวลาและแต้มก่อนเริ่ม)", 12.6, p.ink, 900)

    modes = [
        ("แฟลชการ์ดปัด", "ปัดทบทวนเร็ว", "~1 น. · +10", "cards", p.brand_tint, p.brand, "#818CF8"),
        ("ควิซ 4 ตัวเลือก", "เลือกความหมาย", "~2 น. · +15", "target", p.emerald_tint, p.emerald_dark, "#34D399"),
        ("จับคู่ 3 หัวใจ", "จับคู่ EN-TH", "~1 น. · +20", "swap", p.rose_tint, p.rose_dark, "#FDA4AF"),
        ("ฟังและสะกดคำ", "ฟังแล้วสะกด", "~2 น. · +25", "speaker", "#F3E8FF", "#6D28D9", "#C4B5FD"),
        ("ฝึกพูดออกเสียง", "เช็กสำเนียงสด", "~2 น. · +20", "mic", p.amber_tint, p.amber_dark, "#FCD34D"),
        ("เรียงประโยค A1", "ใช้ในประโยคจริง", "~3 น. · +25", "book", p.container, p.ink, "#94A3B8"),
    ]
    for idx, (ttl, sub, meta, ico, ibg, ifg, isec) in enumerate(modes):
        mr, mc = divmod(idx, 2)
        mx = x + 16 + mc * 187
        my = y + 278 + mr * 124
        p.card(mx, my, 174, 112, 22, specular=True)
        b.rect(mx + 14, my + 12, 40, 40, ibg, 13)
        draw_icon(b, ico, mx + 34, my + 32, 18, ifg, isec)
        b.rect(mx + 86, my + 14, 74, 24, p.container, 12)
        b.text(mx + 123, my + 30, meta, 10.2, p.ink, 700, anchor="middle")
        b.text(mx + 14, my + 78, ttl, 13.2, p.ink, 900)
        b.text(mx + 14, my + 97, sub, 10.6, p.muted, 600)

    # GAP #5 Opt-in 4-Skill Mastery Combo Card (Preserves 2024's best idea without forcing!)
    p.card(x + 16, y + 656, 361, 56, 20, fill=p.emerald_tint, stroke=p.emerald)
    draw_icon(b, "sparkle", x + 42, y + 684, 17, p.emerald_dark, "#6EE7B7")
    b.text(x + 64, y + 679, "โหมดฝึกครบ 4 ทักษะ (จำ→พูด→สะกด→ประโยค)", 11.4, p.emerald_dark, 900)
    b.text(x + 64, y + 698, "เลือกเล่นเฉพาะคำยากได้อิสระ · โบนัส +40 แต้ม", 10.5, "#065F46", 600)

    p.tactile_cta(x + 16, y + 726, 361, 50, "สุ่มแบบฝึกผสมอัตโนมัติ (~3 นาที)  →", r=22)


def draw_v6_12_speak_practice(p: PhoneV55) -> None:
    """GAP #2 CLOSED: Dedicated Standalone Speak Practice Screen + Quiet-Room / Mic-Denied Fallback!"""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("ฝึกพูดและออกเสียง", "ข้อ 2/10", p.amber_tint, p.amber_dark)

    draw_wave_line(b, x + 24, y + 110, 345, 160, col=p.brand, track_col="#DCE1EE")

    # Word Prompt Card (Unified Daylight!)
    p.card(x + 16, y + 130, 361, 170, 26, specular=True)
    b.rect(x + 162, y + 146, 69, 24, p.brand_tint, 12)
    b.text(x + 196.5, y + 162, "คำนาม", 10.8, p.brand, 800, anchor="middle")
    b.text(x + 196.5, y + 214, "air · port", 38, p.ink, 900, anchor="middle", latin_display=True)
    b.text(x + 196.5, y + 240, "/ˈeə.pɔːt/  ·  สนามบิน", 13.4, p.muted, 600, anchor="middle")
    for bx_s, bw_s, lbl in [(x + 56, 134, "ฟังต้นแบบ 1.0x"), (x + 202, 134, "ฟังช้า 0.8x")]:
        b.rect(bx_s, y + 254, bw_s, 34, p.brand_tint, 17)
        draw_icon(b, "speaker", bx_s + 22, y + 271, 13.5, p.brand, "#818CF8")
        b.text(bx_s + 76, y + 275.5, lbl, 11, p.brand, 800, anchor="middle")

    # Nested Acoustic Voice Capture Box (Consistent with Screen 15 Dictation!)
    b.rect(x + 16, y + 314, 361, 214, "url(#v5_acoustic)", 26, filter_id="v55_hero_glow")
    b.text(x + 196.5, y + 344, "กดปุ่มไมโครโฟนแล้วออกเสียงตาม", 12.2, "#C7D2FE", 700, anchor="middle")

    # Pulsing Live Microphone Orb + Live Voice Bars
    b.circle(x + 196.5, y + 416, 52, "#6366F1", opacity=0.18)
    b.circle(x + 196.5, y + 416, 40, "url(#v55_indigo_bevel)")
    draw_icon(b, "mic", x + 196.5, y + 416, 26, "#FFFFFF", "#A5B4FC")
    for si, sh in enumerate([10, 26, 18, 32, 14]):
        b.rect(x + 58 + si * 14, y + 416 - sh / 2, 5, sh, "#34D399", 2.5)
        b.rect(x + 270 + si * 14, y + 416 - sh / 2, 5, sh, "#818CF8", 2.5)

    # Honest Word-Level Match Chips (100% aligned with standard Speech-to-Text — zero fake phoneme %!)
    b.rect(x + 36, y + 480, 118, 30, "rgba(16,185,129,0.24)", 15)
    b.text(x + 95, y + 499.5, "✓ ตรงคำเป้าหมาย", 10.8, "#A7F3D0", 800, anchor="middle")
    b.rect(x + 162, y + 480, 195, 30, "rgba(255,255,255,0.12)", 15)
    b.text(x + 259.5, y + 499.5, "เสียงที่รับได้: “ airport ”", 10.8, "#E0E7FF", 700, anchor="middle")

    # Result Recognition Card
    p.card(x + 16, y + 544, 361, 74, 20, fill=p.emerald_tint, stroke=p.emerald)
    draw_lexi_v5(b, x + 54, y + 581, scale=0.58, mood="cheering", accessory="glasses")
    b.text(x + 90, y + 575, "เยี่ยมมาก! ออกเสียงตรงคำว่า “ airport ”", 12.4, p.emerald_dark, 900)
    b.text(x + 90, y + 596, "ระดับคำตรงกัน (Word Match) · รับ +20 แต้ม!", 10.6, "#065F46", 600)

    p.tactile_cta(x + 16, y + 636, 361, 50, "ไปต่อคำถัดไป  →", "url(#v55_emerald_bevel)", "#047857", r=22)

    # Explicit Quiet-Room, Offline Speech Pack & Permanently-Denied Mic Permission Fallback!
    p.card(x + 16, y + 704, 361, 58, 20, fill=p.surface, shadow=False)
    b.text(x + 196.5, y + 727, "อยู่ห้องเงียบ · ออฟไลน์ไม่มีแพ็กเสียง · หรือไมค์ถูกปิดสิทธิ์?", 10.6, p.ink, 800, anchor="middle")
    b.text(x + 196.5, y + 747, "เปิดตั้งค่าไมค์ของเครื่อง  ·  หรือสลับไปโหมดสะกดคำ →", 10.6, p.brand, 700, anchor="middle")


def draw_v6_13_flashcard(p: PhoneV55) -> None:
    """V6.3 Flashcard: Clear Single-Step Advance! Swipe Left=ลืม / Right=พอได้ OR tap any 4-level pill -> auto next card (no redundant button!)."""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("แฟลชการ์ดทบทวน · 3/10", "คอมโบ x1.5", p.amber_tint, "#92400E")

    b.rect(x + 20, y + 106, 353, 7, p.container, 3.5)
    b.rect(x + 20, y + 106, 152, 7, "url(#v5_indigo)", 3.5)

    # Explicit Swipe-to-FSRS Mapping Chips!
    b.rect(x + 18, y + 128, 152, 30, p.rose_tint, 15)
    b.text(x + 94, y + 147.5, "← ปัดซ้าย = ลืม", 10.8, p.rose_dark, 800, anchor="middle")
    b.rect(x + 223, y + 128, 152, 30, p.emerald_tint, 15)
    b.text(x + 299, y + 147.5, "ปัดขวา = พอได้ →", 10.8, p.emerald_dark, 800, anchor="middle")

    # 3-Card Physical Deck Depth
    b.rect(x + 56, y + 198, 281, 364, "#DCE1EE", 28, transform=f"rotate(-5.5 {x+196.5} {y+380})")
    b.rect(x + 46, y + 192, 301, 370, "#E8ECF6", 28, transform=f"rotate(-2.8 {x+196.5} {y+380})")
    b.group_open(transform=f"rotate(2 {x+196.5} {y+380})")
    p.card(x + 30, y + 186, 333, 392, 28, stroke=p.emerald, stroke_w=2.4, specular=True)
    b.rect(x + 48, y + 208, 62, 26, p.brand_tint, 13)
    b.text(x + 79, y + 225, "คำนาม", 10.8, p.brand, 800, anchor="middle")
    b.rect(x + 200, y + 208, 142, 26, p.emerald_tint, 13)
    b.text(x + 271, y + 225, "✓ พอได้ +15 แต้ม", 10.8, p.emerald_dark, 900, anchor="middle")
    b.text(x + 196.5, y + 318, "Map", 48, p.ink, 900, anchor="middle", latin_display=True)
    b.text(x + 196.5, y + 348, "/mæp/", 14.5, p.muted, 600, anchor="middle", latin_display=True)
    b.path(f"M{x+74} {y+376} L{x+319} {y+376}", stroke=p.border, stroke_w=1.4)
    b.text(x + 196.5, y + 416, "แผนที่", 26, p.emerald_dark, 900, anchor="middle")
    b.text(x + 196.5, y + 448, "“ I use a map to travel. ”", 13.2, p.ink, 700, anchor="middle", latin_display=True)
    b.rect(x + 114, y + 488, 165, 44, p.brand_tint, 22)
    draw_icon(b, "speaker", x + 142, y + 510, 16, p.brand, "#818CF8")
    b.text(x + 208, y + 515, "ฟังเสียงออกเสียง", 12, p.brand, 800, anchor="middle")
    b.group_close()

    b.circle(x + 356, y + 180, 16, p.amber_tint, stroke=p.amber, stroke_w=1.4)
    draw_icon(b, "sparkle", x + 356, y + 180, 15, "#92400E", "#FDE68A")

    # Single-Step 4-Level Recall Controls (Tap ANY pill or swipe -> immediately advances!)
    b.text(x + 196.5, y + 634, "แตะระดับความจำ หรือปัดการ์ดเพื่อไปคำถัดไปทันที", 11.4, p.ink, 700, anchor="middle")
    b.rect(x + 16, y + 654, 74, 68, p.rose_tint, 18)
    b.text(x + 53, y + 684, "ลืม", 13, p.rose_dark, 900, anchor="middle")
    b.text(x + 53, y + 706, "10 นาที", 10.6, p.muted, 600, anchor="middle")

    b.rect(x + 95, y + 654, 74, 68, p.amber_tint, 18)
    b.text(x + 132, y + 684, "ยาก", 13, "#92400E", 900, anchor="middle")
    b.text(x + 132, y + 706, "1 วัน", 10.6, p.muted, 600, anchor="middle")

    b.rect(x + 174, y + 653, 124, 72, "#047857", 24)
    b.rect(x + 174, y + 650, 124, 72, "url(#v55_emerald_bevel)", 24, filter_id="v5_card")
    b.text(x + 236, y + 683, "พอได้ ✓", 14, "#FFFFFF", 900, anchor="middle")
    b.text(x + 236, y + 706, "ทวนอีก 4 วัน", 10.8, "#D1FAE5", 700, anchor="middle")

    b.rect(x + 303, y + 654, 74, 68, p.brand_tint, 18)
    b.text(x + 340, y + 684, "ง่าย", 13, p.brand, 900, anchor="middle")
    b.text(x + 340, y + 706, "10 วัน", 10.6, p.muted, 600, anchor="middle")

    b.text(x + 196.5, y + 762, "เหลืออีก 7 คำในรอบนี้ · กดปุ่มย้อนกลับเพื่อพักได้ทุกเมื่อ", 10.8, p.muted, 600, anchor="middle")


def draw_v6_14_meaning_quiz(p: PhoneV55) -> None:
    """V6.4 Meaning Quiz: Clean 'ข้อถัดไป (2/10) →' CTA (no misleading jump to dictation!) + Lexi Cheer Sheet."""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("แบบทดสอบความหมาย · 1/10", "x1.5 🔥", p.amber_tint, "#92400E")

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
    b.text(x + 214, y + 656, "+15 แต้ม", 12.6, "#92400E", 800)
    b.rect(x + 34, y + 676, 324, 34, p.container, 12)
    b.text(x + 48, y + 698, "ตัวอย่าง: I use a map to travel.", 11.6, p.ink, 700, latin_display=True)
    p.tactile_cta(x + 34, y + 720, 325, 48, "ข้อถัดไป (2/10)  →", "url(#v55_emerald_bevel)", "#047857", r=20)


def draw_v6_15_audio_dictation(p: PhoneV55) -> None:
    """V6.3 Responsive Audio Dictation: Demonstrates 7-letter Auto-Scale Keycap Row ('airport') + LCS Alignment Diff + Keyboard-Safe Footer!"""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("ฝึกฟังและสะกดคำ", "ข้อ 3/10", p.brand_tint, p.brand)

    draw_wave_line(b, x + 24, y + 112, 345, 210, col=p.brand, track_col="#DCE1EE")

    b.rect(x + 16, y + 132, 361, 160, "url(#v5_acoustic)", 26, filter_id="v55_hero_glow")
    b.text(x + 34, y + 158, "ฟังเสียงแล้วสะกดให้ถูกต้อง", 12, "#C7D2FE", 700)
    b.rect(x + 280, y + 141, 82, 26, "rgba(52,211,153,0.20)", 13)
    b.text(x + 321, y + 158, "ช้า 0.8x", 10.6, "#A7F3D0", 800, anchor="middle")

    b.circle(x + 196.5, y + 214, 34, "url(#v55_indigo_bevel)")
    b.circle(x + 196.5, y + 214, 44, "#6366F1", opacity=0.22)
    draw_icon(b, "speaker", x + 196.5, y + 214, 24, "#FFFFFF", "#A5B4FC")
    for si, sh in enumerate([12, 24, 16, 28, 14]):
        b.rect(x + 64 + si * 14, y + 214 - sh / 2, 5, sh, "#818CF8", 2.5)
        b.rect(x + 264 + si * 14, y + 214 - sh / 2, 5, sh, "#34D399", 2.5)
    b.text(x + 196.5, y + 276, "แตะปุ่มกลางเพื่อฟังซ้ำได้ไม่จำกัด", 11, "#94A3B8", 600, anchor="middle")

    # Responsive Auto-Scale Keycap Grid (7-letter word 'airport' — auto-shrinks/wraps for 12-15 letter words on 360px!)
    p.card(x + 16, y + 308, 361, 206, 26, specular=True)
    b.text(x + 196.5, y + 336, "คำใบ้ความหมาย: “ สนามบิน ” (7 ตัวอักษร)", 12.4, p.ink, 800, anchor="middle")
    letters = [("a", "ok"), ("i", "ok"), ("r", "ok"), ("p", "ok"), ("o", "ok"), ("r", "ok"), ("t", "cur")]
    sx = x + 32
    for ch, st in letters:
        lip_col = p.emerald if st == "ok" else p.brand
        bg_col = p.emerald_tint if st == "ok" else p.brand_tint
        fg_col = p.emerald_dark if st == "ok" else p.brand
        b.rect(sx, y + 360, 41, 56, lip_col, 13)
        b.rect(sx, y + 357, 41, 56, bg_col, 13, stroke=lip_col, stroke_w=1.8)
        b.text(sx + 20.5, y + 394, ch, 23, fg_col, 900, anchor="middle", latin_display=True)
        sx += 48

    # Alignment-Diff Status Strip (LCS/Levenshtein Alignment — handles omitted/extra letters cleanly!)
    b.rect(x + 32, y + 436, 329, 34, p.emerald_tint, 14)
    b.text(x + 196.5, y + 457.5, "✓ ตรวจเทียบอักษรตรงกัน 7/7 ตัว (รองรับตัดบรรทัดคำยาว)", 10.6, p.emerald_dark, 800, anchor="middle")
    b.text(x + 196.5, y + 496, "คีย์บอร์ดจะดันปุ่มตรวจขึ้นอัตโนมัติไม่บังช่องพิมพ์", 10.4, p.muted, 600, anchor="middle")

    p.card(x + 16, y + 530, 174, 50, 20)
    draw_icon(b, "mic", x + 48, y + 555, 17, p.brand, "#818CF8")
    b.text(x + 114, y + 560, "ฝึกพูดออกเสียง", 12, p.ink, 800, anchor="middle")

    p.card(x + 203, y + 530, 174, 50, 20, fill=p.amber_tint, stroke="#FDE68A")
    draw_icon(b, "bulb", x + 235, y + 555, 17, "#92400E", "#FCD34D")
    b.text(x + 300, y + 560, "ขอคำใบ้ 1 ตัว", 12, "#92400E", 800, anchor="middle")

    p.tactile_cta(x + 16, y + 602, 361, 50, "ตรวจคำตอบและไปต่อ  →", r=22)
    p.card(x + 16, y + 670, 361, 46, 20, fill=p.surface, shadow=False)
    b.text(x + 196.5, y + 698, "สลับเป็นโหมดพิมพ์ / ข้ามเสียงชั่วคราว", 12, p.muted, 700, anchor="middle")


def draw_v6_16_matching_pairs(p: PhoneV55) -> None:
    """V6.3 Instant-Match Pairs: Zero redundant Confirm button! Tapping 2nd card locks match immediately (fast timed flow!)."""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("จับคู่คำศัพท์", "00:24", p.container, p.ink)

    p.card(x + 16, y + 106, 361, 46, 23)
    for hi in range(3):
        draw_heart(b, x + 44 + hi * 24, y + 129, 18, p.rose if hi < 2 else "#DCE1EE")
    b.text(x + 128, y + 134, "เหลือ 2 / 3 หัวใจ", 11.6, p.ink, 700)
    b.rect(x + 286, y + 116, 78, 26, p.amber_tint, 13)
    b.text(x + 325, y + 133, "x1.5 🔥", 11, "#92400E", 800, anchor="middle")

    b.text(x + 196.5, y + 178, "แตะคำซ้ายและคำขวาเพื่อจับคู่ทันที (ไม่ต้องกดปุ่มยืนยัน)", 11.2, p.muted, 600, anchor="middle")

    left_words = [("airport", "matched"), ("ticket", "selected"), ("luggage", "idle"), ("platform", "idle"), ("travel", "idle")]
    right_words = [("กระเป๋าเดินทาง", "idle"), ("สนามบิน", "matched"), ("เดินทาง", "idle"), ("ตั๋วโดยสาร", "idle"), ("ชานชาลา", "idle")]
    ty = y + 198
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
                b.rect(col_x, ty + 3, 174, 76, p.brand, 20)
            p.card(col_x, ty, 174, 76, 20, fill=bg, stroke=bd, stroke_w=2.0 if st != "idle" else 1.0)
            b.text(col_x + 87, ty + 44, txt, 14.5 if is_lat else 13.8, fg, 800 if st != "idle" else 700,
                   anchor="middle", latin_display=is_lat)
            if st == "matched":
                b.text(col_x + 156, ty + 24, "✓", 12, p.emerald_dark, 900, anchor="middle")
        ty += 88

    # Clean Instant-Match Telemetry Bar (Zero 3rd-tap friction!)
    p.card(x + 16, y + 662, 361, 76, 22, fill=p.brand_tint, stroke="#D4DAFC")
    b.text(x + 196.5, y + 690, "เลือก “ ticket ” อยู่ · แตะความหมายฝั่งขวาเพื่อจับคู่ทันที", 11.4, p.brand, 900, anchor="middle")
    b.rect(x + 48, y + 706, 297, 8, "#FFFFFF", 4)
    b.rect(x + 48, y + 706, 120, 8, "url(#v5_emerald)", 4)
    b.text(x + 196.5, y + 730, "จับคู่สำเร็จแล้ว 2 / 5 คู่ · ตอบไวรับโบนัสคอมโบ", 10.5, "#4338CA", 700, anchor="middle")


def draw_v6_18_celebration_score(p: PhoneV55) -> None:
    """GAP #5 CLOSED: Celebration Card + 1-Tap Instant Wrong-Word Repair CTA!"""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("สรุปผลแบบฝึกหัด", "สถิติใหม่!", p.amber_tint, p.amber_dark)

    b.rect(x + 22, y + 104, 349, 496, "url(#v5_indigo_deep)", 30, filter_id="v55_hero_glow")
    for cx_c, cy_c, r_c, col_c in [
        (x + 64, y + 140, 4, "#FBBF24"), (x + 324, y + 146, 5, "#34D399"),
        (x + 92, y + 204, 3.5, "#F472B6"), (x + 308, y + 216, 4, "#60A5FA"),
    ]:
        b.circle(cx_c, cy_c, r_c, col_c, opacity=0.88)

    b.rect(x + 108, y + 120, 177, 26, "rgba(251,191,36,0.22)", 13)
    b.text(x + 196.5, y + 137, "ทำลายสถิติเวลาเดิมแล้ว!", 11, "#FDE68A", 800, anchor="middle")

    draw_lexi_v5(b, x + 196.5, y + 194, scale=1.0, mood="proud", accessory="scholar_cap")
    b.text(x + 196.5, y + 256, "เร็วขึ้น 4 วินาที!", 18.5, "#FFFFFF", 900, anchor="middle")

    b.rect(x + 56, y + 270, 281, 28, "rgba(255,255,255,0.12)", 14)
    b.text(x + 196.5, y + 288.5, "สถิติเดิม 00:45  →  สถิติใหม่ 00:41", 11.2, "#A7F3D0", 800, anchor="middle")

    draw_tick_ring(b, x + 196.5, y + 362, 50, 24, 19, "#34D399", "rgba(255,255,255,0.16)", tick_len=9.5, stroke_w=3.5)
    b.text(x + 196.5, y + 367, "8/10", 26, "#FFFFFF", 900, anchor="middle", latin_display=True)
    b.text(x + 196.5, y + 387, "แม่นยำ 80%", 10.6, "#A7F3D0", 700, anchor="middle")

    for bx_p, val, sub, vc in [(x + 42, "+120 แต้ม", "คอมโบ x1.5", "#FDE68A"),
                               (x + 147, "5 วัน", "สตรีคต่อเนื่อง", "#FDA4AF"),
                               (x + 252, "+3 คำ", "จำแม่นขึ้น", "#A7F3D0")]:
        b.rect(bx_p, y + 436, 98, 54, "rgba(255,255,255,0.10)", 16)
        b.text(bx_p + 49, y + 460, val, 13.4, vc, 900, anchor="middle")
        b.text(bx_p + 49, y + 480, sub, 10.5, "#CBD5E1", 600, anchor="middle")

    b.rect(x + 42, y + 506, 309, 38, "rgba(16,185,129,0.20)", 15)
    b.text(x + 196.5, y + 530, "✓ บันทึกสถิติและปรับตารางทบทวนอัตโนมัติแล้ว", 11, "#A7F3D0", 800, anchor="middle")
    b.text(x + 196.5, y + 576, "@natapong  ·  LexiQuest", 10.5, "#94A3B8", 600, anchor="middle", latin_display=True)

    # GAP #5 CLOSED: Instant Wrong-Word Fix Button Right Below Card!
    p.card(x + 20, y + 616, 353, 52, 20, fill=p.rose_tint, stroke="#FDA4AF")
    draw_icon(b, "flame", x + 46, y + 642, 16, p.rose_dark, "#FDE68A")
    b.text(x + 66, y + 647, "ซ่อม 2 คำที่ตอบผิดทันที (luggage, platform)", 11.6, p.rose_dark, 900)

    p.tactile_cta(x + 20, y + 682, 353, 48, "แชร์การ์ดความสำเร็จ (9:16)  ↗", r=22)
    p.card(x + 20, y + 746, 353, 44, 20, fill=p.surface, shadow=False)
    b.text(x + 196.5, y + 773, "ดูสถิติความจำและปฏิทิน 28 วัน  →", 12.2, p.brand, 800, anchor="middle")


def draw_v6_19_analytics(p: PhoneV55) -> None:
    """V6 Analytics + Offline Sync Status Banner + Coaching Tip."""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("สถิติการเรียนรู้", "ซิงก์แล้ว ✓", p.emerald_tint, p.emerald_dark)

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
    for l1, l2, cnt, bh, fill in [("ขั้น 1", "ใหม่", "10", 36, "#64748B"), ("ขั้น 2", "เริ่ม", "6", 26, "#E11D48"),
                                  ("ขั้น 3", "คุ้น", "10", 48, "#B45309"), ("ขั้น 4", "ดี", "12", 68, "#4F46E5"), ("ขั้น 5", "แม่น", "10", 56, "#059669")]:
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

    p.card(x + 16, y + 730, 361, 66, 20, fill=p.brand_tint, stroke="#D4DAFC")
    draw_icon(b, "bulb", x + 42, y + 763, 18, p.brand, "#818CF8")
    b.text(x + 64, y + 757, "คำแนะนำวันนี้: ทวนหมวดการท่องเที่ยวอีก 3 คำ", 11.8, "#1E1B4B", 900)
    b.text(x + 64, y + 777, "จะดันอัตราคำที่จำแม่นของคุณทะลุ 75% ทันที!", 10.8, "#4338CA", 600)


def draw_v6_21_reward_shop(p: PhoneV55) -> None:
    """V6.4 Reward Shop: All 5 Filter Chips incl. 'เกียรติยศ' + Online-Only Atomic Ledger Cue!"""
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

    # All 5 Clean Filter Pills (Includes 'เกียรติยศ'!)
    cx = x + 16
    for lbl, cw, sel in [("ทั้งหมด", 62, True), ("ธีม", 48, False), ("ชุด Lexi", 72, False), ("ตัวช่วย", 68, False), ("เกียรติยศ", 87, False)]:
        b.rect(cx, y + 186, cw, 34, p.brand if sel else p.surface, 17, stroke="none" if sel else p.border)
        b.text(cx + cw / 2, y + 207.5, lbl, 10.6, "#FFFFFF" if sel else p.ink, 700, anchor="middle")
        cx += cw + 6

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
    draw_icon(b, "sparkle", x + 229, y + 283, 15, "#92400E", "#FCD34D")
    b.text(x + 251, y + 281, "แต้มคูณ 2 (15 น.)", 12, p.ink, 800)
    b.text(x + 251, y + 298, "เร่งแต้มช่วงฝึกเข้ม", 10.6, p.muted, 500)
    b.rect(x + 215, y + 309, 150, 26, p.amber_tint, 13)
    b.text(x + 290, y + 326.5, "แลก 20 แต้ม", 10.8, "#92400E", 800, anchor="middle")

    b.text(x + 20, y + 366, "ตู้เสื้อผ้าน้อง Lexi & เกียรติยศ", 12.6, p.ink, 900)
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

    b.text(x + 20, y + 498, "ธีมร้านค้า (เปลี่ยนทั้งแอป · Warm Paper ฟรีที่ตั้งค่า)", 12.2, p.ink, 900)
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


def draw_v6_22_theme_preview(p: PhoneV55) -> None:
    """V6.4 Theme Studio Preview: Clarifies 3 Paid Shop Themes (Aurora/Sakura/Matcha) vs Free Daylight & Warm Paper in Settings!"""
    b, x, y = p.b, p.x, p.y
    b.clip_open("v64_s22", x + 1, y + 1, p.w - 2, p.h - 2, 39)
    b.rect(x, y, p.w, p.h, "url(#v5_theme_midnight)")
    b.circle(x + 332, y + 168, 128, "#34D399", opacity=0.16)
    b.circle(x + 62, y + 610, 152, "#6366F1", opacity=0.20)
    for sx_p, sy_p, sr in [(x+54, y+138, 2.5), (x+340, y+126, 3), (x+92, y+286, 2), (x+322, y+310, 2.5), (x+62, y+490, 2.5)]:
        b.circle(sx_p, sy_p, sr, "#FDE68A", opacity=0.75)
    b.clip_close()
    p.draw_status_bar(dark_text=False)
    p.sub_header("ตัวอย่างธีมจากร้านค้า", "40 แต้ม", "rgba(255,255,255,0.16)", "#FFFFFF", dark=True)

    # 3 Paid Shop Theme Swatch Switcher Bar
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

    b.rect(x + 20, y + 444, 353, 186, "rgba(15,23,42,0.72)", 24, stroke="rgba(255,255,255,0.18)")
    draw_lexi_v5(b, x + 64, y + 494, scale=0.66, mood="proud", accessory="scholar_cap")
    b.text(x + 102, y + 482, "สิ่งที่ปลดล็อกเมื่อแลกธีมร้านค้า", 13.6, "#FFFFFF", 900)
    b.text(x + 102, y + 503, "ส่วน Daylight / Warm Paper / Focus ใช้ฟรีในตั้งค่า", 10.2, "#A7F3D0", 600)
    for idx, benefit in enumerate([
        "✓ เปลี่ยนโทนสีพื้นหลังและปุ่มทั่วทั้ง 24 หน้าจอ",
        "✓ ปลดล็อกเอฟเฟกต์ดาวตกตอนพลิกการ์ดและคอมโบ",
        "✓ รับกรอบการ์ดแชร์ผลสอบลาย Aurora พิเศษ",
    ]):
        b.text(x + 38, y + 540 + idx * 27, benefit, 11.2, "#E2E8F0", 600)

    p.tactile_cta(x + 20, y + 650, 353, 50, "แลกและใช้งานธีมทั้งแอป (40 แต้ม)", "url(#v55_emerald_bevel)", "#047857", r=22)
    b.rect(x + 20, y + 718, 353, 48, "rgba(255,255,255,0.14)", 22)
    b.text(x + 196.5, y + 747, "กลับไปใช้ธีมมาตรฐาน (Lumina Daylight)", 12.2, "#FFFFFF", 700, anchor="middle")


def draw_v6_23_profile_settings(p: PhoneV55) -> None:
    """V6.4 Profile Settings: Explicit 3-State Mode Selector (Daylight / Warm Paper / Deep Focus) + PDPA Delete!"""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()

    p.card(x + 16, y + 48, 361, 168, 26, specular=True)
    b.circle(x + 196.5, y + 95, 34, p.brand_tint, stroke="#D4DAFC", stroke_w=1.2)
    draw_lexi_v5(b, x + 196.5, y + 95, scale=0.74, mood="happy", accessory="glasses")
    b.text(x + 196.5, y + 148, "ณฐพงษ์ มณีรัตน์  (อายุ 21 ปี)", 15, p.ink, 900, anchor="middle")
    b.text(x + 196.5, y + 169, "natapong@kmutnb.ac.th · ซิงก์ออนไลน์แล้ว", 10.8, p.emerald_dark, 700, anchor="middle")
    b.rect(x + 42, y + 182, 309, 24, p.container, 12)
    b.text(x + 196.5, y + 198, "Lv.4 นักสำรวจคำ · สตรีค 5 วัน · โล่ 1 ชิ้น", 10.6, p.ink, 700, anchor="middle")

    for val, lbl, col, bg, sx, sy in [
        ("53 แต้ม", "แต้มใช้แลกรางวัล", p.brand, p.brand_tint, x + 16, y + 228),
        ("3 ดาว", "ดาวความแม่นยำ 10/10", "#92400E", p.amber_tint, x + 203, y + 228),
        ("128", "คะแนนสะสมทั้งหมด", p.emerald_dark, p.emerald_tint, x + 16, y + 306),
        ("68%", "อัตราคำที่จำแม่น", p.rose_dark, p.rose_tint, x + 203, y + 306),
    ]:
        b.rect(sx, sy, 174, 66, bg, 20)
        b.text(sx + 16, sy + 30, val, 18.5, col, 900)
        b.text(sx + 16, sy + 51, lbl, 10.6, p.ink, 600)

    b.text(x + 20, y + 396, "การตั้งค่า แจ้งเตือน และบรรยากาศการเรียน", 12.4, p.ink, 800)
    ry = y + 408
    for ico, ic, rt, rs in [
        ("edit", p.brand, "แก้ไขโปรไฟล์ เป้าหมาย & แจ้งเตือน", "เป้า 20 คำ/วัน · เตือน 20:00 น. (งดกวนกลางคืน)"),
        ("trophy", "#92400E", "ภารกิจและเหรียญเกียรติยศ", "ภารกิจวันนี้ 2/3 · เหรียญ 2/4"),
        ("chart", p.emerald_dark, "สถิติการเรียน & สรุปผลส่วนตัว (CSV)", "กราฟ 28 วัน · ส่งออกสรุปส่วนตัว"),
    ]:
        p.card(x + 16, ry, 361, 52, 18)
        b.rect(x + 28, ry + 10, 32, 32, p.container, 10)
        draw_icon(b, ico, x + 44, ry + 26, 15.5, ic, "#CBD5E1")
        b.text(x + 70, ry + 23, rt, 11.8, p.ink, 800)
        b.text(x + 70, ry + 40, rs, 10.3, p.muted, 500)
        b.text(x + 354, ry + 32, "›", 18, p.muted, 700, anchor="middle")
        ry += 58

    # 3-State Visual Mode Selector Card: Daylight / Warm Paper (Free) / Deep Focus!
    p.card(x + 16, y + 584, 361, 90, 20, fill=p.surface, specular=True)
    b.text(x + 30, y + 608, "โหมดบรรยากาศการเรียน (ใช้ฟรี 3 รูปแบบ)", 11.8, p.ink, 800)
    b.rect(x + 28, y + 620, 337, 42, p.container, 16)
    mx = x + 32
    for mlbl, act, mbg, mfg in [
        ("Daylight", False, "transparent", p.muted),
        ("Warm Paper", True, "#FAF6EE", "#292524"),
        ("Deep Focus", False, "transparent", p.muted),
    ]:
        if act:
            b.rect(mx, y + 624, 110, 34, mbg, 13, stroke="#D6CCBA", stroke_w=1.2)
        b.text(mx + 55, y + 645.5, mlbl, 10.8, mfg, 800 if act else 600, anchor="middle", latin_display=True)
        mx += 110

    # Logout + PDPA Account Deletion / Consent Withdrawal Action!
    b.rect(x + 16, y + 690, 174, 46, p.container, 20)
    b.text(x + 103, y + 718, "ออกจากระบบ", 12.2, p.ink, 800, anchor="middle")
    b.rect(x + 203, y + 690, 174, 46, p.rose_tint, 20, stroke="#FDA4AF")
    b.text(x + 290, y + 718, "ลบบัญชี / ถอนสิทธิ์", 11.8, p.rose_dark, 800, anchor="middle")

    p.draw_bottom_nav(active_tab=3)


def draw_v6_24_profile_reminder_modal(p: PhoneV55) -> None:
    """GAP #3 & #6 CLOSED: Edit Profile, Daily Goal, TTS Speed & Golden Time Quiet-Hours Reminder Sheet!"""
    b, x, y = p.b, p.x, p.y
    p.draw_status_bar()
    p.sub_header("แก้ไขโปรไฟล์และการแจ้งเตือน")

    # Profile Fields Card
    p.card(x + 16, y + 106, 361, 184, 24, specular=True)
    b.text(x + 32, y + 134, "ข้อมูลส่วนตัวผู้เรียน", 13, p.ink, 900)
    b.text(x + 32, y + 162, "ชื่อ-นามสกุล", 11.4, p.muted, 700)
    b.rect(x + 30, y + 170, 333, 44, "#FFFFFF", 14, stroke=p.brand, stroke_w=1.5)
    b.text(x + 44, y + 197, "ณฐพงษ์ มณีรัตน์", 13, p.ink, 700)

    b.text(x + 32, y + 236, "อายุ (ปี)", 11.4, p.muted, 700)
    b.rect(x + 30, y + 244, 108, 36, p.container, 12)
    b.text(x + 84, y + 267, "21 ปี", 12.6, p.ink, 800, anchor="middle")

    b.text(x + 154, y + 236, "เสียงอ่านมาตรฐาน", 11.4, p.muted, 700)
    b.rect(x + 152, y + 244, 211, 36, p.brand_tint, 12)
    b.text(x + 257.5, y + 267, "US English · ความเร็ว 1.0x", 11.4, p.brand, 800, anchor="middle")

    # Daily Goal Card
    p.card(x + 16, y + 304, 361, 114, 24)
    b.text(x + 32, y + 332, "เป้าหมายคำศัพท์รายวัน", 13, p.ink, 900)
    gx = x + 30
    for glbl, gsub, sel in [("10 คำ", "สบายๆ", False), ("20 คำ", "แนะนำ", True), ("30 คำ", "เข้มข้น", False)]:
        b.rect(gx, y + 348, 106, 54, "url(#v55_indigo_bevel)" if sel else p.container, 16)
        b.text(gx + 53, y + 373, glbl, 13.6, "#FFFFFF" if sel else p.ink, 900, anchor="middle")
        b.text(gx + 53, y + 392, gsub, 10.5, "#E0E7FF" if sel else p.muted, 600, anchor="middle")
        gx += 113

    # GAP #6: Golden Time Notification & Quiet Hours Card!
    p.card(x + 16, y + 432, 361, 214, 24, specular=True)
    b.text(x + 32, y + 460, "การแจ้งเตือนช่วงเวลาทอง & งดรบกวน", 13, p.ink, 900)
    b.text(x + 32, y + 480, "เตือนเมื่อมีคำศัพท์ใกล้ลืมเฉพาะช่วงเวลาที่คุณสะดวก", 10.8, p.muted, 500)

    b.rect(x + 30, y + 496, 333, 46, p.amber_tint, 15)
    draw_icon(b, "clock", x + 54, y + 519, 16, p.amber_dark, "#FCD34D")
    b.text(x + 76, y + 524, "เวลาแจ้งเตือนหลักประจำวัน", 12, "#78350F", 800)
    b.rect(x + 276, y + 505, 76, 28, "#FFFFFF", 14)
    b.text(x + 314, y + 523.5, "20:00 น.", 11.4, p.amber_dark, 900, anchor="middle")

    b.rect(x + 30, y + 554, 333, 46, p.container, 15)
    b.text(x + 44, y + 576, "งดแจ้งเตือนเวลากลางคืน", 12, p.ink, 800)
    b.text(x + 44, y + 593, "เงียบอัตโนมัติ 22:00 – 07:00 น.", 10.5, p.muted, 600)
    b.rect(x + 306, y + 565, 44, 24, p.emerald, 12)
    b.circle(x + 338, y + 577, 9.5, "#FFFFFF")

    b.text(x + 32, y + 628, "✓ เก็บข้อมูลออฟไลน์ได้ 100% และซิงก์อัตโนมัติเมื่อมีเน็ต", 10.8, p.emerald_dark, 700)

    p.tactile_cta(x + 16, y + 664, 361, 50, "บันทึกการตั้งค่าทั้งหมด  ✓", "url(#v55_emerald_bevel)", "#047857", r=22)
    p.card(x + 16, y + 728, 361, 44, 20, fill=p.surface, shadow=False)
    b.text(x + 196.5, y + 755, "กลับไปหน้าโปรไฟล์", 12.2, p.muted, 700, anchor="middle")
    b.text(x + 196.5, y + 798, "ลบบัญชีถาวรและถอนความยินยอมข้อมูลวิจัย (PDPA)", 10.8, p.rose_dark, 700, anchor="middle")


def slice_frames_and_boards(master_png: Path, out_dir: Path, names: list[str]) -> None:
    frames_dir = out_dir / "frames_24_v6"
    if frames_dir.exists():
        shutil.rmtree(frames_dir)
    frames_dir.mkdir(parents=True)
    board_groups = [
        ("board24_v6_1_auth_actionlink_onboarding.png", 0),
        ("board24_v6_2_home_empty_catmodal_bulk.png", 1),
        ("board24_v6_3_detail_import_hub_speak.png", 2),
        ("board24_v6_4_flashcard_quiz_dict_match.png", 3),
        ("board24_v6_5_sentence_pb_analytics_quests.png", 4),
        ("board24_v6_6_shop_3theme_profile_reminder.png", 5),
    ]
    with Image.open(master_png) as board:
        for idx, name in enumerate(names):
            r, c = divmod(idx, 4)
            board.crop((XS[c], YS_V6[r], XS[c] + 393, YS_V6[r] + 852)).save(frames_dir / f"{name}.png", optimize=True)
        for bname, r in board_groups:
            board.crop((24, YS_V6[r] - 78, 1916, YS_V6[r] + 894)).save(out_dir / bname, optimize=True)


def build_interactive_html(out_dir: Path, screens_meta: list[tuple[str, str, str]]) -> Path:
    fw, fh = 393, 852
    nav_tabs = [
        ("หน้าหลัก", "05_unified_home", 20, 772, 88, 60),
        ("คลังคำ", "07_categories_and_modal", 108, 772, 88, 60),
        ("ร้านค้า", "21_reward_shop", 196, 772, 88, 60),
        ("โปรไฟล์", "23_profile_settings", 284, 772, 89, 60),
    ]
    hotspots: dict[str, list[tuple[str, str, int, int, int, int]]] = {
        "01_login": [
            ("ลืมรหัสผ่าน?", "03_auth_recovery", 240, 522, 120, 28),
            ("เข้าสู่ระบบ", "05_unified_home", 38, 558, 317, 50),
            ("สร้างบัญชีใหม่", "02_register", 20, 680, 353, 50),
            ("ตรวจสอบยืนยันอีเมล", "03_auth_recovery", 50, 756, 293, 28),
        ],
        "02_register": [
            ("ย้อนกลับ", "@back", 16, 46, 48, 46),
            ("สมัครและรับลิงก์", "03_auth_recovery", 20, 590, 353, 52),
            ("กลับเข้าสู่ระบบ", "01_login", 20, 662, 353, 48),
        ],
        "03_auth_recovery": [
            ("ย้อนกลับ", "@back", 16, 46, 48, 46),
            ("ตรวจสอบและตั้งค่าวันแรก", "04_onboarding_setup", 20, 548, 353, 52),
            ("กลับเข้าสู่ระบบ", "01_login", 80, 738, 233, 30),
        ],
        "04_onboarding_setup": [
            ("ข้ามไปก่อน (ดูวันแรก 0 คำ)", "06_home_empty_state", 290, 48, 92, 30),
            ("เริ่มเรียนวันแรก", "05_unified_home", 16, 720, 361, 52),
        ],
        "05_unified_home": [
            ("สถิติการเรียนรู้", "19_analytics", 16, 384, 174, 158),
            ("คลังแบบฝึกหัด", "11_exam_hub", 203, 384, 174, 158),
            ("ภารกิจ", "20_quests_badges", 16, 554, 174, 58),
            ("เพิ่มคำ 4 วิธี", "10_4way_import", 203, 554, 174, 58),
            ("เริ่มทบทวน 5 นาที", "13_flashcard", 16, 624, 361, 50),
            ("ช่วงเวลาทอง", "11_exam_hub", 16, 688, 361, 66),
            *nav_tabs,
        ],
        "06_home_empty_state": [
            ("โหลดชุดคำพื้นฐาน A1", "05_unified_home", 36, 398, 321, 50),
            ("เพิ่มคำเอง", "10_4way_import", 50, 456, 293, 28),
            *nav_tabs,
        ],
        "07_categories_and_modal": [
            ("เปิดหมวด Travel", "08_vocab_list", 16, 106, 361, 126),
            ("บันทึกหมวดใหม่", "08_vocab_list", 30, 684, 333, 52),
            ("ยกเลิก", "05_unified_home", 30, 750, 333, 46),
        ],
        "08_vocab_list": [
            ("ย้อนกลับ", "07_categories_and_modal", 16, 46, 48, 46),
            ("เพิ่มคำ 4 วิธี", "10_4way_import", 16, 104, 361, 44),
            ("รายละเอียด airport", "09_word_detail", 16, 202, 290, 104),
            ("ฝึก 2 คำที่เลือก", "11_exam_hub", 188, 681, 86, 36),
        ],
        "09_word_detail": [("ย้อนกลับ", "08_vocab_list", 16, 46, 48, 46), ("ฝึกคำนี้ทันที", "11_exam_hub", 16, 730, 361, 52)],
        "10_4way_import": [("ย้อนกลับ", "08_vocab_list", 16, 46, 48, 46), ("บันทึก 3 คำ", "08_vocab_list", 16, 560, 361, 50)],
        "11_exam_hub": [
            ("ย้อนกลับ", "05_unified_home", 16, 46, 48, 46),
            ("สอบจับเวลา", "18_celebration_score", 203, 106, 174, 132),
            ("แฟลชการ์ด", "13_flashcard", 16, 278, 174, 112),
            ("ควิซ 4 ตัวเลือก", "14_meaning_quiz", 203, 278, 174, 112),
            ("จับคู่ 3 หัวใจ", "16_matching_pairs", 16, 402, 174, 112),
            ("ฟังและสะกด", "15_audio_dictation", 203, 402, 174, 112),
            ("ฝึกพูดออกเสียง", "12_speak_practice", 16, 526, 174, 112),
            ("เรียงประโยค", "17_sentence_builder", 203, 526, 174, 112),
            ("4-Skill Mastery Combo", "14_meaning_quiz", 16, 656, 361, 56),
            ("สุ่มแบบฝึกผสม", "13_flashcard", 16, 726, 361, 52),
        ],
        "12_speak_practice": [
            ("ย้อนกลับ", "11_exam_hub", 16, 46, 48, 46),
            ("ไปต่อ", "15_audio_dictation", 16, 636, 361, 52),
            ("สลับไปโหมดสะกดคำ", "15_audio_dictation", 16, 706, 361, 52),
        ],
        "13_flashcard": [("ย้อนกลับ", "11_exam_hub", 16, 46, 48, 46), ("ไปควิซ", "14_meaning_quiz", 16, 714, 361, 52)],
        "14_meaning_quiz": [("ย้อนกลับ", "11_exam_hub", 16, 46, 48, 46), ("ไปฝึกพูด", "12_speak_practice", 34, 720, 325, 50)],
        "15_audio_dictation": [
            ("ย้อนกลับ", "11_exam_hub", 16, 46, 48, 46),
            ("ฝึกพูดออกเสียง", "12_speak_practice", 16, 538, 174, 50),
            ("ไปจับคู่", "16_matching_pairs", 16, 608, 361, 52),
        ],
        "16_matching_pairs": [("ย้อนกลับ", "11_exam_hub", 16, 46, 48, 46), ("ไปเรียงประโยค", "17_sentence_builder", 16, 704, 361, 52)],
        "17_sentence_builder": [("ย้อนกลับ", "16_matching_pairs", 16, 46, 48, 46), ("ดูสรุปผล", "18_celebration_score", 16, 606, 361, 52)],
        "18_celebration_score": [
            ("ย้อนกลับ", "05_unified_home", 16, 46, 48, 46),
            ("ซ่อม 2 คำผิดทันที", "13_flashcard", 20, 616, 353, 52),
            ("ดูสถิติ 28 วัน", "19_analytics", 20, 746, 353, 44),
        ],
        "19_analytics": [("ย้อนกลับ", "05_unified_home", 16, 46, 48, 46)],
        "20_quests_badges": [("ย้อนกลับ", "05_unified_home", 16, 46, 48, 46), ("ไปจับคู่", "16_matching_pairs", 266, 358, 96, 42)],
        "21_reward_shop": [("ทดลองธีม 3 แบบ", "22_theme_preview", 16, 510, 361, 240), *nav_tabs],
        "22_theme_preview": [
            ("ย้อนกลับ", "21_reward_shop", 16, 46, 48, 46),
            ("ใช้งานธีมนี้", "21_reward_shop", 20, 652, 353, 52),
            ("กลับธีมมาตรฐาน", "21_reward_shop", 20, 720, 353, 48),
        ],
        "23_profile_settings": [
            ("แก้ไขโปรไฟล์/แจ้งเตือน", "24_profile_reminder_modal", 16, 428, 361, 56),
            ("ภารกิจ", "20_quests_badges", 16, 490, 361, 56),
            ("สถิติ", "19_analytics", 16, 552, 361, 56),
            ("ออกจากระบบ", "01_login", 16, 690, 361, 48),
            *nav_tabs,
        ],
        "24_profile_reminder_modal": [
            ("ย้อนกลับ", "23_profile_settings", 16, 46, 48, 46),
            ("บันทึกการตั้งค่า", "23_profile_settings", 16, 668, 361, 52),
            ("กลับโปรไฟล์", "23_profile_settings", 16, 736, 361, 46),
        ],
    }

    frames_dir = out_dir / "frames_24_v6"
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
    proto_html = out_dir / "LexiQuest-Thesis-24-v6-Prototype.html"
    proto_html.write_text(
        f"""<!doctype html>
<html lang="th"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>LexiQuest-Thesis V6 · Definitive 24-Screen Prototype</title>
<style>
*{{box-sizing:border-box;font-family:'Noto Sans Thai',system-ui,sans-serif}}
body{{margin:0;background:linear-gradient(160deg,#ECEFFA 0%,#F6F7FB 55%,#EEF1F8 100%);color:#111827;min-height:100vh;display:flex;flex-direction:column;align-items:center;padding:18px;gap:14px}}
header{{max-width:1120px;width:100%;background:#fff;border-radius:22px;padding:12px 16px;display:flex;flex-wrap:wrap;gap:6px;align-items:center;box-shadow:0 8px 24px rgba(17,24,39,0.07);border:1px solid #E2E7F2}}
header strong{{margin-right:8px;color:#4F46E5}}
header button{{border:none;background:#EEF1F8;color:#111827;border-radius:12px;padding:5px 9px;font-size:11.2px;cursor:pointer;font-weight:700}}
header button:hover{{background:#4F46E5;color:#fff}}
#motion-bar{{max-width:760px;width:100%;background:#FFFFFF;border:1px solid #D4DAFC;border-radius:16px;padding:10px 16px;font-size:12.5px;color:#312E81;text-align:center;font-weight:700;box-shadow:0 4px 12px rgba(79,70,229,0.08)}}
main{{width:393px;max-width:100%;background:#F6F7FB;border-radius:40px;overflow:hidden;box-shadow:0 24px 60px rgba(17,24,39,0.18);border:6px solid #B8C1D6;position:relative}}
section{{position:relative;aspect-ratio:393/852;animation:v6fade .26s cubic-bezier(0.05,0.7,0.1,1)}}
@keyframes v6fade{{from{{opacity:.4;transform:translateY(8px)}}to{{opacity:1;transform:none}}}}
img{{width:100%;height:100%;display:block}}
a{{position:absolute;border-radius:14px;transition:background .15s}}
a:hover{{background:rgba(79,70,229,0.12);outline:1.5px dashed rgba(79,70,229,0.55)}}
</style></head>
<body>
<header><strong>LexiQuest V6 · Definitive Release Blueprint (24 Screens · All 6 Gaps Closed):</strong>{pills}</header>
<div id="motion-bar">✦ Motion Choreography</div>
<main>{''.join(sections)}</main>
<script>
const stack = ['01_login'];
function render(id) {{
  const el = document.getElementById(id) || document.getElementById('01_login');
  document.querySelectorAll('section').forEach(s => s.hidden = true);
  el.hidden = false;
  document.title = el.dataset.title + ' · LexiQuest V6';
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
    board = EditorialBoard(width=BOARD_W, height=BOARD_H_V6)
    init_v5_5_defs(board)

    board.text(73, 56, "LEXIQUEST THESIS 2569 · VERSION 6.4 — FINAL PRE-PHASE-1 LOCK (24 SCREENS · 100% VERIFIED)", 21.5, "#111827", 900, latin_display=True)
    board.text(
        73, 84,
        "เวอร์ชัน 6.4 (ฉบับสมบูรณ์พร้อมโค้ด Flutter · ไดรฟ์ D): ปิดครบทุกช่องโหว่ — Firebase Email Action Links จริง · Onboarding + Empty State วันแรก · Modal หมวดหมู่ & ลบแบบกลุ่ม · หน้าฝึกพูดเต็มจอ + Fallback · ซ่อมคำผิดทันที · แจ้งเตือนงดกวนกลางคืน",
        11.8, "#475569", 500,
    )

    for ry, rlabel in [
        (106, "ROW 1: AUTH + PDPA/AGE (02), FIREBASE EMAIL ACTION LINKS 60s (03) & FIRST-TIME QUICK ONBOARDING (04)"),
        (1066, "ROW 2: LIVING DAILY HOME + SYNC PILL (05), DAY-1 EMPTY STATE (06), CATEGORY MODAL (07) & BULK VOCAB LIST (08)"),
        (2026, "ROW 3: WORD DETAIL (09), 4-WAY IMPORT (10), 6-MODE HUB + 4-SKILL COMBO (11) & STANDALONE SPEAK STT + FALLBACK (12)"),
        (2986, "ROW 4: KINETIC 3D FLASHCARD (13), LEXI-REACTION QUIZ (14), KEYCAP AUDIO DICTATION (15) & MATCHING PAIRS 3 HEARTS (16)"),
        (3946, "ROW 5: OFFLINE SENTENCE BUILDER (17), CELEBRATION + INSTANT WRONG-WORD FIX (18), ANALYTICS + SYNC (19) & QUESTS (20)"),
        (4906, "ROW 6: 4-TIER SHOP + LEXI WARDROBE (21), 3-THEME SWATCH PREVIEW (22), PROFILE SETTINGS (23) & REMINDER / QUIET HOURS SHEET (24)"),
    ]:
        board.text(73, ry, rlabel, 11.8, "#3E36C9", 800)

    screens = [
        ("01_login", "เข้าสู่ระบบ", "SCREEN 01", "เข้าสู่ระบบ", "Lexi Float", "Entry: SlideUp 280ms · Idle: Studio Ring + Lexi Float · Tap: Tactile 3D Press", draw_01_login, False),
        ("02_register", "สร้างบัญชีใหม่", "SCREEN 02", "สมัคร + PDPA", "SharedAxis X", "Entry: SharedAxis(X) · Tap: Age/PDPA Consent Check · Submit: Send Email Link", draw_v6_02_register, False),
        ("03_auth_recovery", "ลิงก์ยืนยัน/กู้รหัส", "SCREEN 03", "Email Action Link", "user.reload()", "Entry: ScaleIn · Idle: 01:00 Cooldown · Tap: user.reload() / Open Mail/Web", draw_v6_03_firebase_magic_link, False),
        ("04_onboarding_setup", "ตั้งค่าวันแรก", "SCREEN 04", "Onboarding 1 หน้า", "Step Stagger", "Entry: FadeScale · Tap: Goal Pill Spring + Starter Pack Check Cascade", draw_v6_04_onboarding_setup, False),
        ("05_unified_home", "หน้าหลักวันนี้", "SCREEN 05", "หน้าหลัก + Sync", "3D Deck+Streak", "Entry: Streak Pop + Ring Sweep · Tap: 3D Deck Flip · Swipe: Memory Stack", draw_v6_05_unified_home, False),
        ("06_home_empty_state", "หน้าหลักวันแรก", "SCREEN 06", "Day-1 Empty", "Lexi Invite", "Entry: Gentle Fade · Idle: Lexi Wave Invite · Tap: 1-Tap A1 Pack Load", draw_v6_06_home_empty_state, False),
        ("07_categories_and_modal", "หมวดหมู่ + Modal", "SCREEN 07", "เพิ่มหมวด Sheet", "Sheet Spring", "Entry: Scrim Fade + Modal Spring SlideUp · Tap: Icon & Color Chip Morph", draw_v6_07_categories_and_modal, False),
        ("08_vocab_list", "รายการคำ (เลือกกลุ่ม)", "SCREEN 08", "ฟิลเตอร์ + กลุ่ม", "Bulk Bar Pop", "Entry: OpenContainer · LongPress: Multi-Select Check + Bulk Bar SlideUp", draw_v6_08_vocab_list_bulk, False),
        ("09_word_detail", "รายละเอียดคำ", "SCREEN 09", "รายละเอียดคำ", "Star+Speed", "Entry: Hero Expand · Tap: Pin Star Pop + 0.8x/1.0x Speed + 20-Bar Sweep", draw_07_word_detail, False),
        ("10_4way_import", "เพิ่มคำ 4 วิธี", "SCREEN 10", "นำเข้า 4 วิธี", "Tab Cascade", "Entry: SlideUp Spring · Tap: Tab Morph · Preview Rows Cascade In", draw_08_4way_import, False),
        ("11_exam_hub", "คลังแบบฝึก + 4-Skill", "SCREEN 11", "6 โหมด+Combo", "Bento Tilt", "Entry: SharedAxis(Z) · Idle: Flame Flicker · Tap: Mode Tilt / 4-Skill Banner", draw_v6_11_exam_hub, False),
        ("12_speak_practice", "ฝึกพูดออกเสียง", "SCREEN 12", "Word Match STT", "Mic Pulse", "Entry: FadeScale · Tap Mic: Live Voice Bars + Word Match · Mic/Quiet Fallback", draw_v6_12_speak_practice, False),
        ("13_flashcard", "แฟลชการ์ด", "SCREEN 13", "Single-Step FSRS", "Kinetic Swipe", "Entry: 3-Card Deal · Swipe Left=ลืม / Right=พอได้ OR Tap Pill → Auto Next", draw_v6_13_flashcard, False),
        ("14_meaning_quiz", "แบบทดสอบ", "SCREEN 14", "ควิซ + Lexi", "Lexi Peek", "Entry: FadeScale · Tap: Choice Lock · Sheet: Spring Up + ข้อถัดไป (2/10)", draw_v6_14_meaning_quiz, False),
        ("15_audio_dictation", "ฟังและสะกดคำ", "SCREEN 15", "Auto-Wrap Diff", "Wave+Diff", "Entry: FadeIn · Responsive Keycap Auto-Scale (12-15 chars) + LCS Diff", draw_v6_15_audio_dictation, False),
        ("16_matching_pairs", "จับคู่คำศัพท์", "SCREEN 16", "Instant Match", "Pair Lock", "Entry: L/R SlideIn · Tap 2nd Card → Instant Lock/Shake (Zero Extra Tap)", draw_v6_16_matching_pairs, False),
        ("17_sentence_builder", "เรียงประโยค", "SCREEN 17", "เรียงประโยค", "Chip Arc", "Entry: SharedAxis(X) · Tap: Tactile Keycap Arcs Bank → Slot Spring", draw_14_sentence_builder, False),
        ("18_celebration_score", "สรุปผล + ซ่อมคำ", "SCREEN 18", "PB + ซ่อมคำผิด", "PB Confetti", "Entry: Card Flip + Confetti · Tap: Instant 2-Word Repair or Share 9:16", draw_v6_18_celebration_score, False),
        ("19_analytics", "สถิติ + Sync", "SCREEN 19", "สถิติ + โค้ช", "Matrix+Tip", "Entry: KPI CountUp + Bar Rise · Idle: 28-Day Ripple · Coaching Banner Pop", draw_v6_19_analytics, False),
        ("20_quests_badges", "ภารกิจ/เหรียญ", "SCREEN 20", "ภารกิจ/เหรียญ", "Coin+Sheen", "Entry: XP Fill · Idle: Medal Sheen · Claim: Morph + Coin Float", draw_17_quests_badges, False),
        ("21_reward_shop", "ร้านค้า + เกียรติยศ", "SCREEN 21", "ร้านค้า 5 หมวด", "Wardrobe+Hero", "Entry: FadeThrough · 5 Filters incl. เกียรติยศ · Online Atomic Purchase", draw_v6_21_reward_shop, False),
        ("22_theme_preview", "พรีวิว 3 ธีม", "SCREEN 22", "ตัวอย่าง 3 ธีม", "Live Swatch", "Entry: Hero Expand · Swatch: Aurora/Sakura/Matcha (Warm Paper Free in 23)", draw_v6_22_theme_preview, True),
        ("23_profile_settings", "โปรไฟล์/ตั้งค่า", "SCREEN 23", "3-Mode + PDPA", "Theme Shift", "Entry: FadeThrough · 3-State Daylight/Warm Paper/Deep Focus + PDPA Delete", draw_v6_23_profile_settings, False),
        ("24_profile_reminder_modal", "แก้โปรไฟล์/แจ้งเตือน", "SCREEN 24", "Quiet Hours", "Time Picker", "Entry: SlideUp · Tap: Goal Pill + Time Picker + Quiet Hours Toggle", draw_v6_24_profile_reminder_modal, False),
    ]

    for idx, (sid, _, code, ttag, mtag, mfoot, fn, is_prev) in enumerate(screens):
        r, c = divmod(idx, 4)
        phone = PhoneV55(board, XS[c], YS_V6[r], sid, code, ttag, mtag, mfoot, is_theme_preview=is_prev)
        fn(phone)

    svg_path = OUT / "definitive-thesis-24-v6.svg"
    png_path = OUT / "definitive-thesis-24-v6.png"
    fc_path = OUT / "LexiQuest-Thesis-24-v6.figcraft"

    svg_text = board.to_svg()
    svg_path.write_text(svg_text, encoding="utf-8")

    res = subprocess.run([CLI, "convert", str(svg_path), str(fc_path)], capture_output=True, encoding="utf-8")
    if res.returncode != 0:
        with tempfile.TemporaryDirectory(prefix="lqv6-svg-fc-") as td:
            clean_svg = Path(td) / "clean.svg"
            clean_svg.write_text(normalize_svg_for_figcraft(svg_text), encoding="utf-8")
            res2 = subprocess.run([CLI, "convert", str(clean_svg), str(fc_path)], capture_output=True, encoding="utf-8")
            if res2.returncode != 0:
                raise RuntimeError(f"figcraft-cli convert failed:\n1) {res.stderr}\n2) {res2.stderr}")
    info = subprocess.run([CLI, "info", str(fc_path)], capture_output=True, encoding="utf-8").stdout

    render_svg_to_png_playwright(svg_path, png_path, board.width, board.height)
    slice_frames_and_boards(png_path, OUT, [s[0] for s in screens])
    proto_html = build_interactive_html(OUT, [(s[0], s[1], s[5]) for s in screens])

    print("=== V6 DEFINITIVE 24-SCREEN RELEASE BLUEPRINT SUCCESS ===")
    print(info.strip()[:1200])
    print(f"Master PNG: {png_path} ({png_path.stat().st_size:,} bytes)")
    print(f"Native FigCraft: {fc_path} ({fc_path.stat().st_size:,} bytes)")
    print(f"Interactive Prototype: {proto_html} ({proto_html.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
