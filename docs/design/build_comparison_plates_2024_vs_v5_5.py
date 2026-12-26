#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generates 6 high-resolution Side-by-Side Visual Comparison Plates:
  Real 2024 LexiQuest App Screenshots (extracted from docs/thesis_2567.docx Chapter 4)
  vs.
  Version 5.5 ("Lumina Unified Signature · Craft & Delight") Rendered Screens.

Outputs strictly to D:\\LexiQuest-Thesis\\docs\\design\\compare_2024_vs_v5_5\\
"""
from __future__ import annotations

import base64
import html
import shutil
from pathlib import Path
from playwright.sync_api import sync_playwright

DESIGN_DIR = Path(__file__).resolve().parent
ROOT = DESIGN_DIR.parents[1]
RAW_2024 = DESIGN_DIR / "screenshots_2024_raw"
CURATED_2024 = DESIGN_DIR / "screenshots_2024"
V55_DIR = DESIGN_DIR / "frames_20_v5_5"
OUT_DIR = DESIGN_DIR / "compare_2024_vs_v5_5"
FONT_PATH = ROOT / "assets" / "fonts" / "NotoSansThai-Variable.ttf"


PLATES = [
    {
        "filename": "compare_01_auth_module.png",
        "module_tag": "MODULE 1 · AUTHENTICATION & RECOVERY",
        "title": "ระบบเข้าสู่ระบบ สมัครสมาชิก ยืนยันตัวตน & กู้รหัสผ่าน",
        "subtitle": "เทียบหน้าจอจริงปี 2024 (ภาพที่ 4-1 ถึง 4-3) กับ V5.5 (Screen 01–03)",
        "left_items": [
            ("image48.png", "2024 · หน้าเข้าสู่ระบบ (4-1)", "ไม่มีลืมรหัสผ่าน · ปนภาษาอังกฤษ"),
            ("image49.png", "2024 · ลงทะเบียน (4-2)", "แยกกรอก 2 หน้าต่อกัน"),
            ("image51.png", "2024 · ยืนยันอีเมล (4-3)", "ชื่อ OTP แต่ไม่มีช่องกรอกรหัส"),
        ],
        "right_items": [
            ("01_login.png", "V5.5 · เข้าสู่ระบบ (01)", "เพิ่มลืมรหัสผ่าน? + ปุ่มตา + ไทยล้วน"),
            ("02_register.png", "V5.5 · สมัครหน้าเดียว (02)", "ลดแรงเสียดทาน สมัครจบใน 1 หน้า"),
            ("03_auth_recovery.png", "V5.5 · OTP 6 หลัก & กู้รหัส (03)", "รองรับทั้ง OTP 6 หลัก + นับถอยหลัง 60 วิ"),
        ],
        "verdict_2024": "ทำง่าย ตรงไปตรงมา แต่ไม่มีลืมรหัสผ่าน ภาษาปนกัน และฮาร์ดโค้ด defaultPassword123",
        "verdict_v55": "ภาษาไทยธรรมชาติ 100% ครบเส้นทางลืมรหัสผ่าน + OTP 6 หลัก + เลย์เอาต์ศูนย์กลางสะอาดตา",
    },
    {
        "filename": "compare_02_home_and_hub_module.png",
        "module_tag": "MODULE 2 · DAILY HOME & PRACTICE HUB",
        "title": "หน้าหลักประจำวัน (Home) & ศูนย์เลือกโหมดแบบฝึกหัด",
        "subtitle": "เทียบหน้าจอจริงปี 2024 (ภาพที่ 4-5, 4-11) กับ V5.5 (Screen 04, 09)",
        "left_items": [
            ("image53.png", "2024 · หน้าหลัก (4-5)", "แถบ progress 0.4 คงที่ · การ์ดกดไม่ได้"),
            ("image66.png", "2024 · เลือกรูปแบบ (4-11)", "เลือกได้แค่ 2 ปุ่ม (ในแอป vs เพิ่มเอง)"),
        ],
        "right_items": [
            ("04_unified_home.png", "V5.5 · หน้าหลักวันนี้ (04)", "สตรีค 5 วัน · การ์ด 3 มิติ · ช่วงเวลาทอง"),
            ("09_exam_hub.png", "V5.5 · คลังแบบฝึก 6 โหมด (09)", "6 โหมด + คลินิกซ่อมคำผิด + สอบจับเวลา"),
        ],
        "verdict_2024": "หน้าจอโล่งเข้าใจง่าย แต่ไม่มีแรงจูงใจให้เข้าทุกวัน และกดเลือกหมวดบนหน้า Home ไม่ติด",
        "verdict_v55": "เริ่มฝึกได้ทันทีใน 1 แตะ เห็นสตรีค/เป้าหมาย/เวลาต่อโหมดชัด แต่ต้องมี Empty State สำหรับวันแรก",
    },
    {
        "filename": "compare_03_vocab_crud_module.png",
        "module_tag": "MODULE 3 · VOCABULARY LIBRARY & CRUD",
        "title": "คลังหมวดหมู่ รายการคำศัพท์ รายละเอียดคำ & การเพิ่มคำ (CRUD)",
        "subtitle": "เทียบหน้าจอจริงปี 2024 (ภาพที่ 4-6, 4-8, 4-9, 4-10) กับ V5.5 (Screen 05–08)",
        "left_items": [
            ("image54.png", "2024 · หมวดหมู่ (4-6)", "การ์ดสีเข้ม ไม่มี % ความจำ"),
            ("image64.png", "2024 · รายการคำ (4-8)", "ไม่มีฟิลเตอร์ ไม่มีเสียง มีแค่ปุ่มลบ"),
            ("image59.png", "2024 · เพิ่มคำ (4-9)", "พิมพ์ทีละคำ ไม่มีชุด A1"),
            ("image63.png", "2024 · สุ่มเพิ่มคำ (4-10)", "เพิ่มทีละชุดแต่ไม่ตรวจคำซ้ำ"),
        ],
        "right_items": [
            ("05_categories.png", "V5.5 · หมวดหมู่ + วงแหวน % (05)", "วงแหวน % ความจำ + ปุ่มลัดทวนด่วน"),
            ("06_vocab_list.png", "V5.5 · รายการ + ฟิลเตอร์ (06)", "กรอง 1 แตะ + กดฟังเสียงได้ทันที"),
            ("07_word_detail.png", "V5.5 · รายละเอียดคำ (07)", "IPA · US/UK/0.8x · ปักหมุด ★ · Longdo"),
            ("08_4way_import.png", "V5.5 · นำเข้า 4 วิธี (08)", "พิมพ์ · CSV/JSON · ดึง 1-50 · ชุด A1"),
        ],
        "verdict_2024": "CRUD พื้นฐานครบตามขอบเขตเล่ม แต่ขาดตัวช่วยจำ (IPA/เสียง/ประโยค) และเพิ่มคำหลายคำช้า",
        "verdict_v55": "ลดแรงเสียดทานสร้างคลังคำส่วนตัวด้วยนำเข้า 4 วิธี + ฟิลเตอร์คำใกล้ลืม + รายละเอียดคำครบเครื่อง",
    },
    {
        "filename": "compare_04_practice_exam_module.png",
        "module_tag": "MODULE 4 · PRACTICE & EXAM MODES",
        "title": "โหมดแบบฝึกหัด & ทดสอบ (Quiz · ฟัง-พูด-สะกด · จับคู่ · เรียงประโยค)",
        "subtitle": "เทียบหน้าจอจริงปี 2024 (ภาพที่ 4-14 ถึง 4-17) กับ V5.5 (Screen 10–14)",
        "left_items": [
            ("image69.png", "2024 · ควิซความหมาย (4-14)", "ปุ่มสีทึบ ไม่มีคำอธิบายบริบท"),
            ("image70.png", "2024 · ฝึกพูด (4-15)", "บังคับเข้าทุกข้อหลังตอบถูก"),
            ("image71.png", "2024 · เรียงตัวอักษร (4-16)", "พื้นม่วงเข้ม ลากตัวอักษร"),
            ("image72.png", "2024 · เรียงประโยค (4-17)", "ผูก ngrok API (ตายเมื่อปิดเครื่อง)"),
        ],
        "right_items": [
            ("10_flashcard.png", "V5.5 · แฟลชการ์ด 3 มิติ (10)", "ปัดซ้าย-ขวา + ประเมิน 4 ระดับ FSRS"),
            ("11_meaning_quiz.png", "V5.5 · ควิซ + Lexi (11)", "เฉลยบริบท + น้อง Lexi เชียร์"),
            ("12_audio_dictation.png", "V5.5 · ฟัง-สะกด Keycap (12)", "คลื่นเสียง + ช้า 0.8x + แป้น 3D"),
            ("13_matching_pairs.png", "V5.5 · จับคู่ 3 หัวใจ (13)", "จับคู่ EN-TH + คอมโบ x1.5"),
            ("14_sentence_builder.png", "V5.5 · เรียงประโยค A1 (14)", "แยกสี POS + ออฟไลน์ 100%"),
        ],
        "verdict_2024": "ไอเดียฝึกครบ 4 ทักษะดีมาก แต่บังคับเล่นติดกันจนล้าและหน้าเรียงประโยคพังเพราะ ngrok",
        "verdict_v55": "แยก 6 โหมดให้เลือกสลับเล่น + ทำงานออฟไลน์ 100% แต่ควรเสริมหน้า Speak STT แยกเฉพาะด้วย",
    },
    {
        "filename": "compare_05_results_analytics_quests_module.png",
        "module_tag": "MODULE 5 · RESULTS, ANALYTICS & MOTIVATION",
        "title": "สรุปผลการฝึก สถิติความจำระยะยาว & ภารกิจ/เหรียญรางวัล",
        "subtitle": "เทียบหน้าจอจริงปี 2024 (ภาพที่ 4-18 หน้าเดียว) กับ V5.5 (Screen 15–17)",
        "left_items": [
            ("image73.png", "2024 · บันทึกผลการฝึก (4-18)", "มีแค่ตัวเลข 4 บรรทัด · ไม่มีกราฟ · ไม่มีภารกิจ · แต้มเบิ้ลตอน rebuild"),
        ],
        "right_items": [
            ("15_celebration_score.png", "V5.5 · การ์ดฉลอง PB (15)", "เทียบสถิติเดิม→ใหม่ + แชร์ 9:16"),
            ("16_analytics.png", "V5.5 · สถิติ 28 วัน + โค้ช (16)", "กราฟ 5 ขั้น + ปฏิทิน 28 วัน + โค้ชชิ่ง"),
            ("17_quests_badges.png", "V5.5 · ภารกิจ & เหรียญ (17)", "ภารกิจรายวัน + เหรียญเกียรติยศ"),
        ],
        "verdict_2024": "จบไวไม่ซับซ้อน แต่ไม่เห็นความก้าวหน้า ไม่มีกราฟ (ทั้งที่ลง fl_chart ไว้) และไม่มีเป้าหมายรายวัน",
        "verdict_v55": "ตอบรับข้อเสนอแนะบท 5.3 ของเล่มโดยตรง มีกราฟ 28 วัน + การ์ดแชร์ + ภารกิจชัดเจน",
    },
    {
        "filename": "compare_06_shop_theme_settings_module.png",
        "module_tag": "MODULE 6 · REWARD SHOP, THEME & SETTINGS",
        "title": "ร้านค้ารางวัล ตัวอย่างธีมทั้งแอป & การตั้งค่าโปรไฟล์",
        "subtitle": "เทียบหน้าจอจริงปี 2024 (ภาพที่ 4-19, 4-21, 4-20) กับ V5.5 (Screen 18–20)",
        "left_items": [
            ("image74.png", "2024 · ร้านค้า (4-19)", "ขายเฉพาะวอลเปเปอร์ · หักแต้มสะสม"),
            ("image77.png", "2024 · วอลเปเปอร์หน้าควิซ (4-21)", "เปลี่ยนได้แค่พื้นหลังหน้า Quiz"),
            ("image75.png", "2024 · ตั้งค่า (4-20)", "แก้ชื่อไม่ได้ · ไอคอนไม่เซฟลง DB"),
        ],
        "right_items": [
            ("18_reward_shop.png", "V5.5 · ร้านค้า 4 ระดับ (18)", "ตัวช่วย · ชุด Lexi · ธีมทั้งแอป · ดาว ⭐"),
            ("19_theme_preview.png", "V5.5 · พรีวิว 3 ธีมสด (19)", "สลับลอง Aurora/Sakura/Matcha ก่อนซื้อ"),
            ("20_profile_settings.png", "V5.5 · โปรไฟล์ & โฟกัส (20)", "แก้ข้อมูลได้ + โหมดกระดาษอุ่น & โฟกัส"),
        ],
        "verdict_2024": "ร้านค้ามีของน้อย แรงจูงใจซื้อต่ำ หักแต้มสะสมโดยตรง และหน้าตั้งค่าแก้ไขข้อมูลจริงไม่ได้",
        "verdict_v55": "แรงจูงใจครบ ARCS×SDT 4 ระดับ แยกแต้มใช้แลกออกจากคะแนนวิจัย และมีโหมดถนอมสายตา/โฟกัส",
    },
]


def b64_img(path: Path) -> str:
    return "data:image/png;base64," + base64.b64encode(path.read_bytes()).decode("ascii")


def render_plate(page, plate: dict, font_b64: str) -> Path:
    n_left = len(plate["left_items"])
    n_right = len(plate["right_items"])
    # Dynamically size phone heights so all frames fit crisply on 1920x1020 canvas
    left_w = 215 if n_left <= 3 else 172
    right_w = 225 if n_right <= 3 else (182 if n_right == 4 else 156)

    def make_cards(items, src_dir, card_w, side_cls):
        blocks = []
        for fname, lbl, note in items:
            src = b64_img(src_dir / fname)
            blocks.append(f"""
            <div class="shot {side_cls}" style="width:{card_w}px">
              <div class="shot-frame"><img src="{src}" alt="{html.escape(lbl)}"></div>
              <div class="shot-lbl">{html.escape(lbl)}</div>
              <div class="shot-note">{html.escape(note)}</div>
            </div>""")
        return "".join(blocks)

    left_html = make_cards(plate["left_items"], CURATED_2024, left_w, "shot-old")
    right_html = make_cards(plate["right_items"], V55_DIR, right_w, "shot-new")

    doc = f"""<!doctype html>
<html lang="th"><head><meta charset="utf-8">
<style>
@font-face {{
  font-family: 'NotoSansThai';
  src: url('data:font/ttf;base64,{font_b64}') format('truetype');
  font-weight: 100 900;
}}
* {{ box-sizing: border-box; margin: 0; padding: 0; font-family: 'NotoSansThai', system-ui, sans-serif; }}
body {{
  width: 1920px; height: 1020px;
  background: linear-gradient(145deg, #EEF1FA 0%, #F7F8FC 55%, #ECEFFA 100%);
  color: #111827; padding: 34px 40px 28px;
  display: flex; flex-direction: column; justify-content: space-between;
}}
.top {{ display: flex; justify-content: space-between; align-items: flex-end; }}
.tag {{
  display: inline-block; background: #1E1B4B; color: #FFFFFF;
  font-size: 13px; font-weight: 800; letter-spacing: 0.8px;
  padding: 5px 14px; border-radius: 999px; margin-bottom: 8px;
}}
h1 {{ font-size: 30px; font-weight: 900; color: #111827; line-height: 1.2; }}
.sub {{ font-size: 15px; color: #64748B; font-weight: 600; margin-top: 4px; }}
.legend {{ display: flex; gap: 12px; }}
.pill-old {{ background: #FEE2E2; color: #991B1B; padding: 8px 16px; border-radius: 999px; font-weight: 800; font-size: 14px; }}
.pill-new {{ background: #EEF2FF; color: #3730A3; padding: 8px 16px; border-radius: 999px; font-weight: 800; font-size: 14px; border: 1.5px solid #C7D2FE; }}

.stage {{
  display: flex; align-items: stretch; gap: 22px; flex: 1; margin: 20px 0 18px;
}}
.panel {{
  border-radius: 28px; padding: 20px 20px 16px;
  display: flex; flex-direction: column; justify-content: space-between;
}}
.panel-old {{
  background: #FFFFFF; border: 2px solid #FECACA;
  flex: {max(2, n_left)}; box-shadow: 0 10px 28px rgba(153,27,27,0.06);
}}
.panel-new {{
  background: #FFFFFF; border: 2px solid #C7D2FE;
  flex: {max(2, n_right)}; box-shadow: 0 12px 32px rgba(79,70,229,0.10);
}}
.panel-head {{
  display: flex; align-items: center; justify-content: space-between; margin-bottom: 14px;
}}
.ph-title {{ font-size: 17px; font-weight: 900; }}
.panel-old .ph-title {{ color: #991B1B; }}
.panel-new .ph-title {{ color: #3730A3; }}
.ph-count {{ font-size: 12.5px; font-weight: 700; padding: 4px 12px; border-radius: 999px; }}
.panel-old .ph-count {{ background: #FEF2F2; color: #B91C1C; }}
.panel-new .ph-count {{ background: #EEF2FF; color: #4338CA; }}

.shots {{
  display: flex; justify-content: center; align-items: flex-start; gap: 16px; flex: 1;
}}
.shot {{ display: flex; flex-direction: column; align-items: center; text-align: center; }}
.shot-frame {{
  width: 100%; border-radius: 22px; overflow: hidden;
  box-shadow: 0 10px 24px rgba(17,24,39,0.14);
  border: 3px solid #CBD5E1; background: #F8FAFC;
}}
.shot-new .shot-frame {{ border-color: #818CF8; box-shadow: 0 12px 26px rgba(79,70,229,0.18); }}
.shot-frame img {{ width: 100%; height: auto; display: block; max-height: 495px; object-fit: contain; }}
.shot-lbl {{ font-size: 13.5px; font-weight: 800; color: #111827; margin-top: 10px; }}
.shot-note {{ font-size: 11.8px; font-weight: 600; color: #64748B; margin-top: 3px; line-height: 1.35; }}

.vs-col {{
  display: flex; flex-direction: column; align-items: center; justify-content: center; width: 64px; flex-shrink: 0;
}}
.vs-badge {{
  width: 56px; height: 56px; border-radius: 50%;
  background: linear-gradient(135deg, #4F46E5, #1E1B4B);
  color: #FFFFFF; font-size: 18px; font-weight: 900;
  display: flex; align-items: center; justify-content: center;
  box-shadow: 0 8px 20px rgba(79,70,229,0.28);
}}
.vs-line {{ width: 2px; flex: 1; background: linear-gradient(180deg, transparent, #CBD5E1, transparent); margin: 8px 0; }}

.verdict {{
  margin-top: 12px; padding: 10px 14px; border-radius: 14px;
  font-size: 13px; font-weight: 700; line-height: 1.4;
}}
.panel-old .verdict {{ background: #FEF2F2; color: #7F1D1D; }}
.panel-new .verdict {{ background: #ECFDF5; color: #065F46; }}
</style></head>
<body>
  <div class="top">
    <div>
      <div class="tag">{html.escape(plate['module_tag'])}</div>
      <h1>{html.escape(plate['title'])}</h1>
      <div class="sub">{html.escape(plate['subtitle'])}</div>
    </div>
    <div class="legend">
      <div class="pill-old">ซ้าย: แอปจริงปี 2024 (จากเล่ม 2567)</div>
      <div class="pill-new">ขวา: ต้นแบบ V5.5 (Lumina Craft &amp; Delight)</div>
    </div>
  </div>
  <div class="stage">
    <div class="panel panel-old">
      <div class="panel-head">
        <div class="ph-title">เวอร์ชันปี 2024 (เดิม)</div>
        <div class="ph-count">{n_left} หน้าจอจริง</div>
      </div>
      <div class="shots">{left_html}</div>
      <div class="verdict">สรุปปี 2024: {html.escape(plate['verdict_2024'])}</div>
    </div>
    <div class="vs-col">
      <div class="vs-line"></div>
      <div class="vs-badge">VS</div>
      <div class="vs-line"></div>
    </div>
    <div class="panel panel-new">
      <div class="panel-head">
        <div class="ph-title">เวอร์ชัน V5.5 (อัปเกรด 2569)</div>
        <div class="ph-count">{n_right} หน้าจอออกแบบใหม่</div>
      </div>
      <div class="shots">{right_html}</div>
      <div class="verdict">สรุป V5.5: {html.escape(plate['verdict_v55'])}</div>
    </div>
  </div>
</body></html>"""

    out_png = OUT_DIR / plate["filename"]
    page.set_content(doc, wait_until="load")
    page.screenshot(path=str(out_png), full_page=False)
    return out_png


def main() -> None:
    CURATED_2024.mkdir(parents=True, exist_ok=True)
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    # Copy only curated Chapter 4 screenshots (image48..image77) cleanly, remove raw dump
    needed_2024 = {fname for p in PLATES for fname, _, _ in p["left_items"]}
    for fname in sorted(needed_2024):
        src = RAW_2024 / fname
        if src.exists():
            shutil.copy2(src, CURATED_2024 / fname)
    if RAW_2024.exists():
        shutil.rmtree(RAW_2024)

    font_b64 = base64.b64encode(FONT_PATH.read_bytes()).decode("ascii")
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1920, "height": 1020}, device_scale_factor=1)
        for plate in PLATES:
            out_png = render_plate(page, plate, font_b64)
            print(f"Rendered {out_png.name}: {out_png.stat().st_size:,} bytes")
        browser.close()


if __name__ == "__main__":
    main()
