#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Print-Ready A4 PDF Exporter for LexiQuest-Thesis V6.4 Final Pre-Phase-1 Lock Specification.
- Mathematically verified WCAG 2.1 Color Token Matrix across ALL 6 themes (3 Free Modes + 3 Shop Themes)
- Authentic Firebase Email Action Links + user.reload() + Thai PDPA Sec. 20 (<20 Separate Guardian Consent) & Deletion
- Honest Offline Scope (5 modes 100% offline + Speak STT fallback), LCS/Levenshtein Diff, Soft-Delete 6s Undo,
  Append-Only ReviewLog Sync + Tombstone Wins (always fresh UUID docId on re-add),
  Pre-test Confirm Dialog + Fixed Day-7 (168h) Server-Timestamp Post-test + Strict Isolation
- All 6 Gallery Rows (24 screens) expanded vertically + explicit visible Drive D file paths.
"""
from __future__ import annotations

import base64
import html
from pathlib import Path
from playwright.sync_api import sync_playwright

DESIGN_DIR = Path(__file__).resolve().parent
ROOT = DESIGN_DIR.parents[1]
FONT_PATH = ROOT / "assets" / "fonts" / "NotoSansThai-Variable.ttf"
OUT_PDF = DESIGN_DIR / "LexiQuest-Thesis-V6-Complete-Spec.pdf"

ROWS = [
    ("แถวที่ 1 (Screens 01–04)", "Auth + Age/PDPA (<20 Guardian Block) (02), Firebase Email Action Links 60s + user.reload() (03) & Onboarding (04)", "board24_v6_1_auth_actionlink_onboarding.png"),
    ("แถวที่ 2 (Screens 05–08)", "1-Hero-CTA Home (~3 นาที · Sync Pill), Day-1 Empty State, Category Modal & Top-Search Bulk Vocab List (6s Undo)", "board24_v6_2_home_empty_catmodal_bulk.png"),
    ("แถวที่ 3 (Screens 09–12)", "Word Detail (20-Bar = 5×4 · 0.8x), 4-Way Import, 6-Mode Hub + Pre/Post-test (168 ชม.) & Word-Level Speak STT", "board24_v6_3_detail_import_hub_speak.png"),
    ("แถวที่ 4 (Screens 13–16)", "Single-Step FSRS Flashcard, Lexi Quiz (ข้อถัดไป), Auto-Scale Alignment-Diff Dictation & Instant-Match Pairs", "board24_v6_4_flashcard_quiz_dict_match.png"),
    ("แถวที่ 5 (Screens 17–20)", "Offline A1 Sentence Builder, Celebration (เร็วขึ้น 4 วินาที!) + Instant Fix, 28-Day Analytics & Quests", "board24_v6_5_sentence_pb_analytics_quests.png"),
    ("แถวที่ 6 (Screens 21–24)", "5-Filter Shop (รวมเกียรติยศ), 3-Shop-Theme Preview, Profile (3-Mode Free Selector + PDPA Delete) & Quiet-Hours", "board24_v6_6_shop_3theme_profile_reminder.png"),
]

SCREEN_INDEX = [
    ("01", "01_login", "เข้าสู่ระบบ", "Auth", "เข้าสู่ระบบ / ลืมรหัสผ่าน? → 03 / อีเมลยังไม่ยืนยัน → ลัดไปแท็บยืนยัน 03", "อีเมลผิด, รหัสผิด, ปุ่มลัดยืนยันอีเมล"),
    ("02", "02_register", "สร้างบัญชีใหม่", "Auth", "สมัครหน้าเดียว + อายุ + PDPA ไทย มาตรา 20 (≥20 ปี; หาก <20 แสดงส่วนยืนยันผู้ปกครองแยกต่างหาก)", "อีเมลซ้ำ, รหัส <6 ตัว, อายุ <20 ต้องกรอกผู้ปกครอง"),
    ("03", "03_auth_recovery", "ยืนยันอีเมล & กู้รหัส", "Auth", "Firebase Email Action Links + คูลดาวน์ 60 วินาที + user.reload()", "ลิงก์หมดอายุ, ข้ามเครื่อง, ไม่มีแอปเมล"),
    ("04", "04_onboarding_setup", "ตั้งค่าวันแรก (1 หน้า)", "Onboarding", "ติ๊กชุด A1 ≥1 → 05 · กดข้าม/ไม่ติ๊ก → 06 Empty State", "กดข้ามโดยไม่โหลดคำศัพท์"),
    ("05", "05_unified_home", "หน้าหลักวันนี้", "Core Loop", "1 Hero CTA เด่นสุดเหนือพับ (ช่วงเวลาทอง + ~3 นาที · 7 คำ), คำแนะนำวันนี้, 2×2 Bento", "Sync Pill 4 สถานะ, จอ 360×800 ไม่หลุดพับ"),
    ("06", "06_home_empty_state", "หน้าหลักวันแรก (0 คำ)", "Core Loop", "โหลดชุด A1 (30 คำ) ใน 1 แตะ → 05 หรือเพิ่มคำเอง → 10", "Day-1 0 คำ หรือหลังลบคำหมด"),
    ("07", "07_categories_and_modal", "คลังหมวดหมู่ + Modal", "Vocab", "วงแหวน % + ปุ่มลัด + Bottom Sheet สร้าง/แก้หมวดหมู่", "ชื่อหมวดซ้ำ/ว่าง, ยืนยันก่อนลบหมวด"),
    ("08", "08_vocab_list", "รายการคำ (เลือกกลุ่ม)", "Vocab", "ค้นหาด้านบน (ไม่ชน Bulk Bar/คีย์บอร์ด), ฟิลเตอร์, แถบเลือกหลายคำด้านล่าง", "Search Empty + Confirm & Soft-Delete 6 วินาที Undo"),
    ("09", "09_word_detail", "รายละเอียดคำศัพท์", "Vocab", "IPA, US/UK/0.8x (TTS fallback en), ★, เกจ 20 ช่อง (=5×4)", "Offline: ปิดปุ่ม Longdo พร้อมแจ้งเตือน"),
    ("10", "10_4way_import", "เพิ่มคำศัพท์ (4 วิธี)", "Vocab", "พิมพ์เอง · CSV/JSON · API 1–50 · ชุด A1 (กันคำซ้ำ)", "Offline ปิดแท็บ API · แจ้ง CSV/UTF-8 เสีย"),
    ("11", "11_exam_hub", "คลังแบบฝึกและทดสอบ", "Practice", "6 โหมด + คลินิก + Pre/Post-test (Server Time · แยกขาดไม่ปน FSRS) + 4-Skill", "คำในคลัง <4 คำแจ้งก่อนเริ่มปรนัย/จับคู่"),
    ("12", "12_speak_practice", "ฝึกพูดและออกเสียง", "Practice", "speech_to_text Word-Level Match (Levenshtein ≤1–2 + alternates)", "ออฟไลน์ไม่มี Speech Pack / Mic Denied → สะกดคำ"),
    ("13", "13_flashcard", "แฟลชการ์ด 3 มิติ", "Practice", "จังหวะเดียว: ปัดซ้าย=ลืม / ขวา=พอได้ หรือแตะ 4 ปุ่ม FSRS ไปคำถัดไปทันที", "ลดแอนิเมชันเมื่อเปิด Deep Focus"),
    ("14", "14_meaning_quiz", "แบบทดสอบความหมาย", "Practice", "4 ตัวเลือก + เฉลยบริบท + น้อง Lexi เชียร์ + คอมโบ x1.5 + ปุ่ม ข้อถัดไป (2/10) →", "กันแต้มเบิ้ลผ่าน ReviewSessionCoordinator"),
    ("15", "15_audio_dictation", "ฝึกฟังและสะกดคำ", "Practice", "คลื่นเสียง + 0.8x + Keycap ย่อ/ตัดบรรทัด (12–15 ตัวบน 360px) + LCS Diff", "โหมดพิมพ์ · ปุ่มตรวจลอยเหนือคีย์บอร์ด"),
    ("16", "16_matching_pairs", "จับคู่คำศัพท์ 3 หัวใจ", "Practice", "จับคู่ทันทีเมื่อแตะใบที่ 2 (Instant Match) + หัวใจ 3 ดวง (ขั้นต่ำ 4 คำ)", "หัวใจหมดจบด่านและส่งคำผิดเข้าคลินิก"),
    ("17", "17_sentence_builder", "เรียงประโยคใช้งานจริง", "Practice", "แตะชิปคำสี POS จากคลัง A1 ออฟไลน์ 100% (ไม่มี ngrok)", "ล้างประโยคเรียงใหม่ได้ตลอด"),
    ("18", "18_celebration_score", "สรุปผล & ซ่อมคำผิด", "Feedback", "การ์ด PB (00:45→00:41 · เร็วขึ้น 4 วินาที!), แชร์ 9:16 + ปุ่มซ่อม 2 คำผิดทันที", "เต็ม 10/10 เปลี่ยนเป็นป้ายรับดาว ⭐ +1"),
    ("19", "19_analytics", "สถิติ 28 วัน + โค้ช", "Analytics", "KPI 3 ค่า, กราฟ 5 ขั้น (×4=หน้า 09), 7 วัน, 28 วัน, โค้ชชิ่ง", "วันแรกแสดง Empty Chart ชวนฝึก"),
    ("20", "20_quests_badges", "ภารกิจและเหรียญ", "Motivation", "แถบ Lv/XP, 3 ภารกิจรายวัน, 4 เหรียญเกียรติยศ", "Idempotent Claim กันกดรับแต้มซ้ำ"),
    ("21", "21_reward_shop", "ร้านค้ารางวัล 4 ระดับ", "Motivation", "5 ฟิลเตอร์ (ทั้งหมด · ธีม · ชุด Lexi · ตัวช่วย · เกียรติยศ ⭐) · Online-Only Atomic", "ออฟไลน์บล็อกการแลก (กัน Double-Spend)"),
    ("22", "22_theme_preview", "ตัวอย่างธีมจากร้านค้า", "Motivation", "สวิตช์ลองสด 3 ธีมร้านค้า (Aurora/Sakura/Matcha) · ส่วน Daylight/Warm Paper/Focus ใช้ฟรีในหน้า 23", "ปุ่มกลับ Lumina Daylight ตลอดเวลา"),
    ("23", "23_profile_settings", "โปรไฟล์และการตั้งค่า", "Settings", "เลือกโหมดฟรี 3 สถานะ (Daylight/Warm Paper/Deep Focus) · CSV ส่วนตัว · ลบบัญชี/ถอนสิทธิ์", "เตือนก่อน Logout หากมีคิวรอซิงก์"),
    ("24", "24_profile_reminder_modal", "แก้โปรไฟล์ & แจ้งเตือน", "Settings", "แก้ชื่อ/อายุ/เสียงอ่าน/เป้า + เตือน 20:00 + งดกวน 22:00–07:00 + ลบบัญชี", "ขอสิทธิ์ Notification Android 13+"),
]

FILES = [
    ("Printable Complete A4 PDF (V6.4 Final Pre-Phase-1 Lock)", r"D:\LexiQuest-Thesis\docs\design\LexiQuest-Thesis-V6-Complete-Spec.pdf"),
    ("Portable Markdown Spec V6.4 (100% Relative Paths)", r"D:\LexiQuest-Thesis\docs\design\figcraft_frontend_showcase_v6.md"),
    ("Portable Gallery Assets Directory V6.4 (6 Rows)", r"D:\LexiQuest-Thesis\docs\design\assets\board24_v6_*.png"),
    ("Interactive Clickable HTML Prototype V6.4 (24 Screens)", r"D:\LexiQuest-Thesis\docs\design\LexiQuest-Thesis-24-v6-Prototype.html"),
    ("Native FigCraft Blueprint V6.4 (2,540 vector nodes)", r"D:\LexiQuest-Thesis\docs\design\LexiQuest-Thesis-24-v6.figcraft"),
    ("Master High-Res PNG V6.4 (1940×5900)", r"D:\LexiQuest-Thesis\docs\design\definitive-thesis-24-v6.png"),
    ("Master Vector SVG V6.4", r"D:\LexiQuest-Thesis\docs\design\definitive-thesis-24-v6.svg"),
    ("V6.4 Blueprint Generator Script", r"D:\LexiQuest-Thesis\docs\design\build_definitive_thesis_24_v6.py"),
    ("Automated Zero-Defect + WCAG 2.1 QA Tests V6.4 (36/36 Passed)", r"D:\LexiQuest-Thesis\docs\design\test_thesis_24_v6_figcraft.py"),
    ("PDF Exporter Script V6.4", r"D:\LexiQuest-Thesis\docs\design\export_v6_pdf.py"),
]


def b64_file(path: Path) -> str:
    return base64.b64encode(path.read_bytes()).decode("ascii")


def main() -> None:
    font_b64 = b64_file(FONT_PATH)
    index_rows = "".join(
        f"<tr><td class='c'>{n}</td><td class='mono'>{html.escape(sid)}</td><td><strong>{html.escape(th)}</strong></td>"
        f"<td>{html.escape(mod)}</td><td>{html.escape(act)}</td><td>{html.escape(edge)}</td></tr>"
        for n, sid, th, mod, act, edge in SCREEN_INDEX
    )
    gallery_blocks = []
    for i, (rtitle, rsub, fname) in enumerate(ROWS):
        img_src = "data:image/png;base64," + b64_file(DESIGN_DIR / fname)
        brk = " page-break" if i in (2, 4) else ""
        gallery_blocks.append(f"""
        <div class="gallery-row{brk}">
          <div class="row-head"><strong>{html.escape(rtitle)}</strong> — <span>{html.escape(rsub)}</span></div>
          <img src="{img_src}" alt="{html.escape(rtitle)}">
        </div>""")

    file_rows = "".join(
        f"<tr><td><strong>{html.escape(lbl)}</strong></td><td class='mono path-cell'>{html.escape(pth)}</td></tr>"
        for lbl, pth in FILES
    )

    html_doc = f"""<!doctype html>
<html lang="th"><head><meta charset="utf-8">
<style>
@font-face {{
  font-family: 'NotoSansThai';
  src: url('data:font/ttf;base64,{font_b64}') format('truetype');
  font-weight: 100 900;
}}
@page {{ size: A4 portrait; margin: 12mm 11mm; }}
* {{ box-sizing: border-box; font-family: 'NotoSansThai', system-ui, sans-serif; }}
body {{ margin: 0; color: #111827; font-size: 9.2pt; line-height: 1.45; background: #FFFFFF; }}
.cover {{
  background: linear-gradient(135deg, #EEF2FF 0%, #F8FAFC 65%, #ECFDF5 100%);
  border: 1.5px solid #C7D2FE; border-radius: 14px; padding: 14px 16px; margin-bottom: 12px;
}}
.badge {{ display: inline-block; background: #1E1B4B; color: #fff; font-size: 7.8pt; font-weight: 800; padding: 3px 10px; border-radius: 999px; letter-spacing: 0.5px; }}
h1 {{ font-size: 15.8pt; font-weight: 900; margin: 6px 0 4px; color: #1E1B4B; }}
.lead {{ font-size: 9pt; color: #334155; margin: 0; }}
h2 {{ font-size: 11.5pt; font-weight: 900; color: #312E81; border-bottom: 2px solid #E0E7FF; padding-bottom: 3px; margin: 12px 0 7px; page-break-after: avoid; }}
table {{ width: 100%; border-collapse: collapse; margin-bottom: 9px; font-size: 7.8pt; }}
th {{ background: #EEF2FF; color: #1E1B4B; font-weight: 800; text-align: left; padding: 4.5px 5.5px; border: 1px solid #C7D2FE; }}
td {{ padding: 4px 5.5px; border: 1px solid #E2E8F0; vertical-align: top; }}
tr:nth-child(even) td {{ background: #F8FAFC; }}
.c {{ text-align: center; font-weight: 800; }}
.mono {{ font-family: 'Consolas', 'Courier New', monospace; font-size: 7.2pt; color: #1E3A8A; }}
.path-cell {{ word-break: break-all; background: #F1F5F9 !important; }}
.callout {{ background: #FFFBEB; border-left: 3.5px solid #F59E0B; padding: 7px 9px; border-radius: 6px; font-size: 8.3pt; margin: 6px 0 10px; }}
.page-break {{ page-break-before: always; }}
.gallery-row {{ margin-bottom: 11px; page-break-inside: avoid; }}
.row-head {{ background: #1E1B4B; color: #FFFFFF; padding: 5.5px 10px; border-radius: 8px 8px 0 0; font-size: 8.6pt; }}
.row-head span {{ color: #C7D2FE; font-weight: 500; }}
.gallery-row img {{ width: 100%; height: auto; display: block; border: 1px solid #CBD5E1; border-top: none; border-radius: 0 0 8px 8px; }}
.grid-2 {{ display: grid; grid-template-columns: 1fr 1fr; gap: 9px; margin-bottom: 9px; }}
.box {{ border: 1px solid #E2E8F0; border-radius: 8px; padding: 7px 9px; background: #F8FAFC; font-size: 8.1pt; }}
.box ul {{ margin: 4px 0 0; padding-left: 15px; }}
.box li {{ margin-bottom: 2.5px; }}
</style></head>
<body>
  <div class="cover">
    <span class="badge">LEXIQUEST-THESIS 2569 · VERSION 6.4 FINAL PRE-PHASE-1 LOCK</span>
    <h1>สเปกและต้นแบบฉบับสมบูรณ์ Version 6.4 (24 หน้าจอ · UX 360×800 · Thai PDPA 20+ · WCAG 2.1)</h1>
    <p class="lead">โฟลเดอร์หลักบนไดรฟ์ D (<code>D:\\LexiQuest-Thesis</code>) · ผ่าน Unit Test <code>36/36</code> ครบทุกแถว: 1 Hero CTA เหนือพับจอ 360×800, การ์ด Pre/Post-test 168 ชม., 5 หมวดร้านค้ารวมเกียรติยศ, 3 โหมดฟรีในตั้งค่า, Thai PDPA &lt;20 แยกส่วนผู้ปกครอง และ Tombstone Wins + Fresh UUID on Re-Add</p>
  </div>

  <h2>1. ดัชนีหน้าจอครบทั้ง 24 หน้า (Complete 24-Screen Index &amp; Edge States)</h2>
  <table>
    <thead><tr><th style="width:24px">#</th><th style="width:124px">Screen ID</th><th style="width:105px">ชื่อหน้าจอ</th><th style="width:58px">โมดูล</th><th>การกระทำหลัก &amp; เงื่อนไขเชื่อมโยง</th><th style="width:158px">Edge States ที่รองรับ</th></tr></thead>
    <tbody>{index_rows}</tbody>
  </table>

  <h2>2. อัลกอริทึม, กติกาซิงก์, ระเบียบวิธีวิจัย &amp; ขอบเขตออฟไลน์</h2>
  <div class="grid-2">
    <div class="box">
      <strong>กลไกหลักและระเบียบวิธีวิจัย (Locked Protocols)</strong>
      <ul>
        <li><strong>Firebase Email Action Links (03):</strong> ใช้ <code>sendEmailVerification</code> / <code>sendPasswordResetEmail</code> คูลดาวน์ 60 วิ + เรียก <code>user.reload()</code> ตอนกดตรวจสถานะ</li>
        <li><strong>Thai PDPA มาตรา 20 (02, 23, 24):</strong> เกณฑ์บรรลุนิติภาวะไทย <strong>≥20 ปีบริบูรณ์</strong> — ในโค้ด Phase 1 สำหรับผู้เยาว์<strong>ทุกคนที่อายุ &lt;20 ปี</strong> ระบบจะแสดงส่วน<strong>ยืนยันตัวตน/ความยินยอมผู้ปกครองแยกต่างหาก</strong> (ไม่ให้ติ๊กเองลำพังสำหรับ <code>telemetry/{{uid}}</code>) พร้อมปุ่มลบบัญชี/ถอนสิทธิ์</li>
        <li><strong>Pre-test / Post-test Integrity (11):</strong> Pre-test มี Confirm Dialog · Post-test ปลดล็อก Day 7 อิง <strong>Firestore Server Timestamp</strong> (กันเลื่อนนาฬิกาเครื่อง) · <strong>ไม่เอาผล Pre/Post ไปอัปเดต FSRS หรือส่งเข้าคลินิกซ่อมคำผิด</strong></li>
        <li><strong>Shop Double-Spend Guard (21):</strong> แลกรางวัลเป็น <strong>Online-Only Atomic Transaction</strong> (<code>runTransaction</code> + Server Ledger) ออฟไลน์บล็อกการแลกกันซ้ำข้ามเครื่อง</li>
      </ul>
    </div>
    <div class="box">
      <strong>อัลกอริทึม, การซิงก์ และขอบเขตออฟไลน์ (Engineering-Aware)</strong>
      <ul>
        <li><strong>Honest Offline Scope:</strong> <strong>5 โหมดฝึกออฟไลน์ 100%</strong> · <code>12_speak_practice</code> ต้องมีเน็ตหากไม่มี Offline Speech Pack (เสนอสลับสะกดคำอัตโนมัติ) · <code>flutter_tts</code> fallback <code>en</code></li>
        <li><strong>Speak Match (12) &amp; Dictation (15):</strong> Word Match (<code>Levenshtein ≤ 1–2</code> + <code>alternates</code>) · Dictation ใช้ <strong>LCS/Levenshtein Alignment Diff</strong> + Auto-Wrap 12–15 ตัวบนจอ 360px</li>
        <li><strong>Bulk Delete 6 วินาที Undo (08):</strong> Soft-Delete (<code>deletedAt</code>) หน่วงส่ง Firestore <strong>6 วินาที</strong> · กู้ประวัติ FSRS คืนได้ครบ</li>
        <li><strong>Multi-Device Tie-Breaker &amp; Re-Add Guard:</strong> <code>review_logs</code> Append-Only + FSRS Replay · ลบชนทวนออฟไลน์ใช้ <strong>Tombstone Wins</strong> (<code>deletedAt != null</code> ชนะเสมอสำหรับ <code>docId</code> เดิม) · <strong>กรณีลบแล้วเพิ่มคำเดิมใหม่:</strong> สร้าง <strong>UUID <code>docId</code> ใหม่เสมอ</strong> (ไม่ต้องแบกฟิลด์ <code>revision</code> เพิ่ม)</li>
      </ul>
    </div>
  </div>

  <h2>3. ตาราง Color Token Matrix ครบทั้ง 6 ธีม (WCAG 2.1 Verified ทางคณิตศาสตร์ 100%)</h2>
  <div class="callout"><strong>การคุมสเกล Phase 1 (Zero Bloat):</strong> Phase 1 สร้างเฉพาะ <strong>Lumina Daylight + Deep Focus</strong> · Phase 4 เพิ่ม <strong>Warm Paper (ฟรีในหน้าตั้งค่า 23)</strong> + <strong>3 ธีมร้านค้า</strong> (Midnight Aurora, Sakura Study, Matcha Zen) ทุกคู่ผ่าน Unit Test WCAG 2.1 (<code>Ink ≥ 7.0:1</code>, <code>Muted/CTA/Status ≥ 4.5:1</code>, <code>L1–L5 ≥ 3.0:1</code>)</div>
  <table>
    <thead><tr><th>Token</th><th>P1 (ฟรี): Daylight</th><th>P1 (ฟรี): Deep Focus</th><th>P4 (ฟรี): Warm Paper</th><th>P4 (ร้านค้า): Aurora</th><th>P4 (ร้านค้า): Sakura</th><th>P4 (ร้านค้า): Matcha</th></tr></thead>
    <tbody>
      <tr><td><strong>Canvas / Surface</strong></td><td class="mono">#F6F7FB/#FFFFFF</td><td class="mono">#F4F5F7/#FFFFFF</td><td class="mono">#FAF6EE/#FFFDF8</td><td class="mono">#0F172A/#1E293B</td><td class="mono">#FDF2F8/#FFFFFF</td><td class="mono">#F0FDF4/#FFFFFF</td></tr>
      <tr><td><strong>Ink / Muted</strong></td><td class="mono">#111827/#475569</td><td class="mono">#111827/#374151</td><td class="mono">#292524/#57534E</td><td class="mono">#F8FAFC/#CBD5E1</td><td class="mono">#1F2937/#4B5563</td><td class="mono">#14532D/#374151</td></tr>
      <tr><td><strong>CTA (Bg / Text)</strong></td><td class="mono">#4F46E5/#FFFFFF</td><td class="mono">#1F2937/#FFFFFF</td><td class="mono">#4338CA/#FFFFFF</td><td class="mono">#818CF8/#0F172A</td><td class="mono">#BE185D/#FFFFFF</td><td class="mono">#047857/#FFFFFF</td></tr>
      <tr><td><strong>Correct</strong></td><td class="mono">#047857/#ECFDF5</td><td class="mono">#047857/#ECFDF5</td><td class="mono">#065F46/#ECFDF5</td><td class="mono">#6EE7B7/#064E3B</td><td class="mono">#047857/#ECFDF5</td><td class="mono">#065F46/#DCFCE7</td></tr>
      <tr><td><strong>Error</strong></td><td class="mono">#BE123C/#FFF1F2</td><td class="mono">#BE123C/#FFF1F2</td><td class="mono">#9F1239/#FFF1F2</td><td class="mono">#FDA4AF/#4C0519</td><td class="mono">#BE123C/#FFF1F2</td><td class="mono">#BE123C/#FFF1F2</td></tr>
      <tr><td><strong>Warning</strong></td><td class="mono">#92400E/#FEF3C7</td><td class="mono">#92400E/#FEF3C7</td><td class="mono">#92400E/#FEF3C7</td><td class="mono">#FDE68A/#451A03</td><td class="mono">#92400E/#FEF3C7</td><td class="mono">#92400E/#FEF3C7</td></tr>
      <tr><td><strong>Memory Bar L1</strong></td><td class="mono">#64748B</td><td class="mono">#6B7280</td><td class="mono">#78716C</td><td class="mono">#94A3B8</td><td class="mono">#64748B</td><td class="mono">#64748B</td></tr>
      <tr><td><strong>Memory Bar L2</strong></td><td class="mono">#E11D48</td><td class="mono">#4B5563</td><td class="mono">#BE123C</td><td class="mono">#FB7185</td><td class="mono">#BE123C</td><td class="mono">#BE123C</td></tr>
      <tr><td><strong>Memory Bar L3</strong></td><td class="mono">#B45309</td><td class="mono">#4338CA</td><td class="mono">#B45309</td><td class="mono">#FBBF24</td><td class="mono">#B45309</td><td class="mono">#B45309</td></tr>
      <tr><td><strong>Memory Bar L4</strong></td><td class="mono">#4F46E5</td><td class="mono">#3730A3</td><td class="mono">#4338CA</td><td class="mono">#818CF8</td><td class="mono">#9D174D</td><td class="mono">#15803D</td></tr>
      <tr><td><strong>Memory Bar L5</strong></td><td class="mono">#059669</td><td class="mono">#047857</td><td class="mono">#047857</td><td class="mono">#34D399</td><td class="mono">#047857</td><td class="mono">#047857</td></tr>
    </tbody>
  </table>

  <h2>4. แผนพัฒนา Flutter 4 เฟสบนไดรฟ์ D (Scoped Verification Gates)</h2>
  <table>
    <thead><tr><th style="width:142px">เฟสการพัฒนา</th><th>ขอบเขตหน้าจอและระบบที่สร้าง</th><th style="width:205px">Verification Gate</th></tr></thead>
    <tbody>
      <tr><td><strong>Phase 1: Core &amp; Auth (01–04, 06)</strong></td><td>Clean Architecture 4 ชั้น, Lumina Daylight + Deep Focus, ตัด Supabase, แก้ Split-Brain, Login/Register+Age+PDPA (&lt;20 แยกส่วนผู้ปกครอง)/Email Action Links 60s (<code>user.reload</code>)/Onboarding Branch</td><td><code>flutter analyze</code> 0 error · Unit test Auth/PDPA/Branch/WCAG 2.1 ผ่าน</td></tr>
      <tr><td><strong>Phase 2: Vocab, FSRS &amp; Home (05, 07–10)</strong></td><td>Pure Dart FSRS 5-Level (<code>20-bar = 5×4</code>), 4-State Sync Pill, Dynamic Time CTA, Category Modal, Soft-Delete 6s Undo, Offline Longdo, 4-Way Import (UTF-8), Append-Only + Fresh-UUID Sync</td><td>Unit test FSRS + Deduplication + Soft-Delete Undo + Fresh-UUID Re-Add ผ่าน 100%</td></tr>
      <tr><td><strong>Phase 3: Exam Arcade &amp; STT (11–18)</strong></td><td><code>ReviewSessionCoordinator</code>, 5 โหมดออฟไลน์ 100% + Word-Level Speak STT (Levenshtein/alternates + Offline Pack Fallback), LCS Diff Dictation, Pre-test Confirm / Day-7 Server-Time Post-test (Isolated), ซ่อมคำผิดทันที</td><td>Widget tests ครบทุกโหมด · ไม่มี ngrok · แต้มไม่เบิ้ล · Pre/Post แยกขาด</td></tr>
      <tr><td><strong>Phase 4: Analytics, Shop &amp; PDPA (19–24)</strong></td><td><code>fl_chart</code> 28 วัน + โค้ชชิ่ง, Quests/Badges, 5-Filter Shop (Online-Only Atomic) + Lexi Wardrobe + 3 ธีมร้านค้า + Warm Paper ฟรี (3-State Settings), Quiet Hours 22:00–07:00, Personal CSV, ลบบัญชี/ถอนสิทธิ์ PDPA</td><td>E2E + Dual-Currency + Double-Spend Guard + PDPA Delete + WCAG 6 ธีมผ่าน</td></tr>
    </tbody>
  </table>

  <h2 class="page-break">5. แกลเลอรีต้นแบบหน้าจอ V6.4 ครบทั้ง 6 แถว (24 หน้าจอแบบขยายเต็มไม่โดนตัด)</h2>
  {''.join(gallery_blocks)}

  <div class="page-break"></div>
  <h2>6. รายการไฟล์ต้นฉบับ V6.4 ทั้งหมดบนไดรฟ์ D (Full Explicit File Paths)</h2>
  <table>
    <thead><tr><th style="width:235px">รายการเอกสาร / ต้นแบบ</th><th>พาธไฟล์ฉบับเต็มบนไดรฟ์ D</th></tr></thead>
    <tbody>{file_rows}</tbody>
  </table>
</body></html>"""

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.set_content(html_doc, wait_until="load")
        page.pdf(
            path=str(OUT_PDF),
            format="A4",
            print_background=True,
            margin={"top": "11mm", "bottom": "11mm", "left": "10mm", "right": "10mm"},
        )
        browser.close()
    print(f"Exported V6.4 complete A4 PDF: {OUT_PDF} ({OUT_PDF.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
