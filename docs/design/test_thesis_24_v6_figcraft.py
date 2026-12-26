"""Automated QA & Zero-Defect Verification Tests for LexiQuest-Thesis V6 (Definitive 24-Screen Blueprint)."""
from pathlib import Path
import re
import shutil
import subprocess
import xml.etree.ElementTree as ET

from PIL import Image

DESIGN_DIR = Path(__file__).resolve().parent
CLI = shutil.which("figcraft-cli") or r"C:\Program Files\ArtCraft\FigCraft\figcraft-cli.exe"

EXPECTED_V6_SCREENS = [
    "01_login", "02_register", "03_auth_recovery", "04_onboarding_setup",
    "05_unified_home", "06_home_empty_state", "07_categories_and_modal", "08_vocab_list",
    "09_word_detail", "10_4way_import", "11_exam_hub", "12_speak_practice",
    "13_flashcard", "14_meaning_quiz", "15_audio_dictation", "16_matching_pairs",
    "17_sentence_builder", "18_celebration_score", "19_analytics", "20_quests_badges",
    "21_reward_shop", "22_theme_preview", "23_profile_settings", "24_profile_reminder_modal",
]

XS = [73, 540, 1007, 1474]
YS_V6 = [150, 1110, 2070, 3030, 3990, 4950]

BANNED_PHONE_JARGON = re.compile(
    r"(M3E|One UI|Now Bar|Magic Capsule|Nothing Analytics|UC-\d+|NATIVE ANDROID|"
    r"Monet|WCAG|Atomic Card|Quizlet|ELSA|Pre/Post|CRUD|Parse|ButtonGroup|"
    r"2 ขั้นตอน|HONOR|Ergonomics|OriginOS|Fairphone|FSRS Stability|คะแนนสะสมวิจัย)",
    re.IGNORECASE,
)


def _iter_phone_texts(svg_path: Path):
    root = ET.fromstring(svg_path.read_text(encoding="utf-8"))
    for elem in root.iter():
        if not elem.tag.endswith("text"):
            continue
        txt = "".join(elem.itertext()).strip()
        if not txt:
            continue
        try:
            tx = float(elem.attrib.get("x", "-999"))
            ty = float(elem.attrib.get("y", "-999"))
            fs = float(elem.attrib.get("font-size", "12"))
        except ValueError:
            continue
        for r, py in enumerate(YS_V6):
            for c, px in enumerate(XS):
                if px <= tx <= px + 393 and py <= ty <= py + 852:
                    yield r * 4 + c, txt, fs
                    break


def test_v6_master_svg_and_png_dimensions():
    svg_file = DESIGN_DIR / "definitive-thesis-24-v6.svg"
    png_file = DESIGN_DIR / "definitive-thesis-24-v6.png"
    assert svg_file.exists() and svg_file.stat().st_size > 180_000
    assert png_file.exists() and png_file.stat().st_size > 900_000
    with Image.open(png_file) as im:
        assert im.size == (1940, 5900)


def test_v6_native_figcraft_file_valid():
    fc_file = DESIGN_DIR / "LexiQuest-Thesis-24-v6.figcraft"
    assert fc_file.exists() and fc_file.stat().st_size > 100_000
    res = subprocess.run([CLI, "info", str(fc_file)], capture_output=True, encoding="utf-8")
    assert res.returncode == 0, res.stderr
    assert "definitive-thesis-24-v6" in res.stdout


def test_v6_all_24_frames_and_6_boards_exist():
    frames_dir = DESIGN_DIR / "frames_24_v6"
    pngs = sorted(p.stem for p in frames_dir.glob("*.png"))
    assert pngs == EXPECTED_V6_SCREENS
    for board_name in [
        "board24_v6_1_auth_actionlink_onboarding.png",
        "board24_v6_2_home_empty_catmodal_bulk.png",
        "board24_v6_3_detail_import_hub_speak.png",
        "board24_v6_4_flashcard_quiz_dict_match.png",
        "board24_v6_5_sentence_pb_analytics_quests.png",
        "board24_v6_6_shop_3theme_profile_reminder.png",
    ]:
        bp = DESIGN_DIR / board_name
        assert bp.exists() and bp.stat().st_size > 80_000
        asset_bp = DESIGN_DIR / "assets" / board_name
        assert asset_bp.exists() and asset_bp.read_bytes() == bp.read_bytes(), f"assets/{board_name} out of sync"

    md_text = (DESIGN_DIR / "figcraft_frontend_showcase_v6.md").read_text(encoding="utf-8")
    assert "file:///" not in md_text and "C:/Users" not in md_text and ".gemini/antigravity" not in md_text
    assert "board24_v6_1_auth_actionlink_onboarding.png" in md_text
    assert "Phase 1:" in md_text and "Phase 4:" in md_text


def test_v6_interactive_html_links_all_24_screens():
    html_file = DESIGN_DIR / "LexiQuest-Thesis-24-v6-Prototype.html"
    assert html_file.exists() and html_file.stat().st_size > 900_000
    content = html_file.read_text(encoding="utf-8")
    for screen_id in EXPECTED_V6_SCREENS:
        assert f'id="{screen_id}"' in content


def test_v6_qa_zero_jargon_and_all_6_gap_closures():
    """Verify Zero Dev-Jargon + All 6 Systemic Gap Closures inside V6 phone viewports."""
    svg_file = DESIGN_DIR / "definitive-thesis-24-v6.svg"
    leaks: list[str] = []
    tiny_fonts: list[str] = []
    checks = {
        "gap_forgot": False,
        "gap4_magic_link_60s": False,
        "gap1_onboarding": False,
        "gap_dynamic_due_time": False,
        "gap1_empty_state": False,
        "gap3_cat_modal": False,
        "gap3_bulk_bar": False,
        "gap5_4skill_combo": False,
        "gap2_word_level_stt": False,
        "gap2_speak_fallback": False,
        "gap5_wrong_word_fix": False,
        "gap_preview_3themes": False,
        "gap6_quiet_hours": False,
        "gap_pdpa_register": False,
        "gap_pdpa_delete": False,
        "gap_flashcard_single_step": False,
        "gap_instant_match": False,
        "gap_pre_post_card": False,
        "gap_quiz_next_q": False,
        "gap_pb_4sec_exact": False,
        "gap_shop_prestige_filter": False,
        "gap_settings_3mode": False,
    }

    for s_idx, txt, fs in _iter_phone_texts(svg_file):
        if BANNED_PHONE_JARGON.search(txt):
            leaks.append(f"Screen {s_idx+1:02d}: {txt}")
        if fs < 10.0:
            tiny_fonts.append(f"Screen {s_idx+1:02d} ({fs}px): {txt}")
        if s_idx == 0 and "ลืมรหัสผ่าน?" in txt:
            checks["gap_forgot"] = True
        if s_idx == 1 and "≥20 ปีบริบูรณ์" in txt:
            checks["gap_pdpa_register"] = True
        if s_idx == 2 and "01:00" in txt:
            checks["gap4_magic_link_60s"] = True
        if s_idx == 3 and "ตั้งเป้าหมายสั้นๆ 3 อย่าง" in txt:
            checks["gap1_onboarding"] = True
        if s_idx == 4 and "เริ่มทบทวนด่วน ~3 นาที (7 คำ)" in txt:
            checks["gap_dynamic_due_time"] = True
        if s_idx == 5 and "ยังไม่มีคำศัพท์ในคลังวันนี้" in txt:
            checks["gap1_empty_state"] = True
        if s_idx == 6 and "สร้างหมวดหมู่คำศัพท์ใหม่" in txt:
            checks["gap3_cat_modal"] = True
        if s_idx == 7 and "เลือกไว้ 2 คำ" in txt:
            checks["gap3_bulk_bar"] = True
        if s_idx == 10 and "โหมดฝึกครบ 4 ทักษะ" in txt:
            checks["gap5_4skill_combo"] = True
        if s_idx == 10 and "Post-test ล็อก 168 ชม." in txt:
            checks["gap_pre_post_card"] = True
        if s_idx == 11 and "ตรงคำเป้าหมาย" in txt:
            checks["gap2_word_level_stt"] = True
        if s_idx == 11 and "ออฟไลน์ไม่มีแพ็กเสียง" in txt:
            checks["gap2_speak_fallback"] = True
        if s_idx == 12 and "← ปัดซ้าย = ลืม" in txt:
            checks["gap_flashcard_single_step"] = True
        if s_idx == 13 and "ข้อถัดไป (2/10)" in txt:
            checks["gap_quiz_next_q"] = True
        if s_idx == 15 and "ไม่ต้องกดปุ่มยืนยัน" in txt:
            checks["gap_instant_match"] = True
        if s_idx == 17 and "เร็วขึ้น 4 วินาที!" in txt:
            checks["gap_pb_4sec_exact"] = True
        if s_idx == 17 and "ซ่อม 2 คำที่ตอบผิดทันที" in txt:
            checks["gap5_wrong_word_fix"] = True
        if s_idx == 20 and txt == "เกียรติยศ":
            checks["gap_shop_prestige_filter"] = True
        if s_idx == 21 and "Matcha" in txt:
            checks["gap_preview_3themes"] = True
        if s_idx == 22 and "Warm Paper" in txt:
            checks["gap_settings_3mode"] = True
        if s_idx == 22 and "ลบบัญชี / ถอนสิทธิ์" in txt:
            checks["gap_pdpa_delete"] = True
        if s_idx == 23 and "งดแจ้งเตือนเวลากลางคืน" in txt:
            checks["gap6_quiet_hours"] = True

    assert not leaks, "Dev/OS jargon leaked inside V6 phone UI:\n" + "\n".join(leaks)
    assert not tiny_fonts, "Sub-10px unreadable text found in V6:\n" + "\n".join(tiny_fonts)
    for k, ok in checks.items():
        assert ok, f"Missing V6 gap-closure verification: {k}"


def _rel_luminance(hex_col: str) -> float:
    h = hex_col.lstrip("#")
    rgb = [int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def _contrast_ratio(c1: str, c2: str) -> float:
    l1, l2 = _rel_luminance(c1), _rel_luminance(c2)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def test_v6_wcag_21_color_token_matrix_all_6_themes():
    """Mathematical WCAG 2.1 verification for EVERY color pair across ALL 6 themes (Phase 1 + Phase 4)."""
    themes = {
        "Lumina Daylight": {
            "canvas": "#F6F7FB", "surface": "#FFFFFF", "ink": "#111827", "muted": "#475569",
            "cta_bg": "#4F46E5", "cta_fg": "#FFFFFF",
            "ok_fg": "#047857", "ok_bg": "#ECFDF5",
            "err_fg": "#BE123C", "err_bg": "#FFF1F2",
            "warn_fg": "#92400E", "warn_bg": "#FEF3C7",
            "bars": ["#64748B", "#E11D48", "#B45309", "#4F46E5", "#059669"],
        },
        "Deep Focus": {
            "canvas": "#F4F5F7", "surface": "#FFFFFF", "ink": "#111827", "muted": "#374151",
            "cta_bg": "#1F2937", "cta_fg": "#FFFFFF",
            "ok_fg": "#047857", "ok_bg": "#ECFDF5",
            "err_fg": "#BE123C", "err_bg": "#FFF1F2",
            "warn_fg": "#92400E", "warn_bg": "#FEF3C7",
            "bars": ["#6B7280", "#4B5563", "#4338CA", "#3730A3", "#047857"],
        },
        "Warm Paper": {
            "canvas": "#FAF6EE", "surface": "#FFFDF8", "ink": "#292524", "muted": "#57534E",
            "cta_bg": "#4338CA", "cta_fg": "#FFFFFF",
            "ok_fg": "#065F46", "ok_bg": "#ECFDF5",
            "err_fg": "#9F1239", "err_bg": "#FFF1F2",
            "warn_fg": "#92400E", "warn_bg": "#FEF3C7",
            "bars": ["#78716C", "#BE123C", "#B45309", "#4338CA", "#047857"],
        },
        "Midnight Aurora": {
            "canvas": "#0F172A", "surface": "#1E293B", "ink": "#F8FAFC", "muted": "#CBD5E1",
            "cta_bg": "#818CF8", "cta_fg": "#0F172A",
            "ok_fg": "#6EE7B7", "ok_bg": "#064E3B",
            "err_fg": "#FDA4AF", "err_bg": "#4C0519",
            "warn_fg": "#FDE68A", "warn_bg": "#451A03",
            "bars": ["#94A3B8", "#FB7185", "#FBBF24", "#818CF8", "#34D399"],
        },
        "Sakura Study": {
            "canvas": "#FDF2F8", "surface": "#FFFFFF", "ink": "#1F2937", "muted": "#4B5563",
            "cta_bg": "#BE185D", "cta_fg": "#FFFFFF",
            "ok_fg": "#047857", "ok_bg": "#ECFDF5",
            "err_fg": "#BE123C", "err_bg": "#FFF1F2",
            "warn_fg": "#92400E", "warn_bg": "#FEF3C7",
            "bars": ["#64748B", "#BE123C", "#B45309", "#9D174D", "#047857"],
        },
        "Matcha Zen": {
            "canvas": "#F0FDF4", "surface": "#FFFFFF", "ink": "#14532D", "muted": "#374151",
            "cta_bg": "#047857", "cta_fg": "#FFFFFF",
            "ok_fg": "#065F46", "ok_bg": "#DCFCE7",
            "err_fg": "#BE123C", "err_bg": "#FFF1F2",
            "warn_fg": "#92400E", "warn_bg": "#FEF3C7",
            "bars": ["#64748B", "#BE123C", "#B45309", "#15803D", "#047857"],
        },
    }

    for name, t in themes.items():
        # Ink AAA >= 7.0 on both Canvas & Surface; Muted AA >= 4.5 on both Canvas & Surface
        for bg_key in ("canvas", "surface"):
            r_ink = _contrast_ratio(t["ink"], t[bg_key])
            r_mut = _contrast_ratio(t["muted"], t[bg_key])
            assert r_ink >= 7.0, f"{name} ink vs {bg_key} = {r_ink:.2f}:1 (<7.0 AAA)"
            assert r_mut >= 4.5, f"{name} muted vs {bg_key} = {r_mut:.2f}:1 (<4.5 AA)"
            for idx, bar_col in enumerate(t["bars"], 1):
                r_bar = _contrast_ratio(bar_col, t[bg_key])
                assert r_bar >= 3.0, f"{name} L{idx} {bar_col} vs {bg_key} = {r_bar:.2f}:1 (<3.0 UI)"

        for pair, fg_k, bg_k in [("CTA", "cta_fg", "cta_bg"), ("Correct", "ok_fg", "ok_bg"),
                                 ("Error", "err_fg", "err_bg"), ("Warning", "warn_fg", "warn_bg")]:
            ratio = _contrast_ratio(t[fg_k], t[bg_k])
            assert ratio >= 4.5, f"{name} {pair} ({t[fg_k]} on {t[bg_k]}) = {ratio:.2f}:1 (<4.5 AA)"
