"""Automated QA & Zero-Defect Verification Tests for LexiQuest-Thesis V5 (Lumina Unified Signature)."""
from pathlib import Path
import re
import shutil
import subprocess
import xml.etree.ElementTree as ET

from PIL import Image

DESIGN_DIR = Path(__file__).resolve().parent
CLI = shutil.which("figcraft-cli") or r"C:\Program Files\ArtCraft\FigCraft\figcraft-cli.exe"

EXPECTED_V5_SCREENS = [
    "01_login", "02_register", "03_auth_recovery", "04_unified_home",
    "05_categories", "06_vocab_list", "07_word_detail", "08_4way_import",
    "09_exam_hub", "10_flashcard", "11_meaning_quiz", "12_audio_dictation",
    "13_matching_pairs", "14_sentence_builder", "15_celebration_score", "16_analytics",
    "17_quests_badges", "18_reward_shop", "19_theme_preview", "20_profile_settings",
]

XS = [73, 540, 1007, 1474]
YS_V5 = [150, 1110, 2070, 3030, 3990]

BANNED_PHONE_JARGON = re.compile(
    r"(M3E|One UI|Now Bar|Magic Capsule|Nothing Analytics|UC-\d+|NATIVE ANDROID|"
    r"Monet|WCAG|Atomic Card|Quizlet|ELSA|Pre/Post|CRUD|Parse|ButtonGroup|"
    r"2 ขั้นตอน|HONOR|Ergonomics|OriginOS|Fairphone|FSRS Stability|คะแนนสะสมวิจัย)",
    re.IGNORECASE,
)


def _iter_phone_texts(svg_path: Path):
    """Yield (screen_index, text_content, font_size) for every <text> strictly inside a phone bezel."""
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
        for r, py in enumerate(YS_V5):
            for c, px in enumerate(XS):
                if px <= tx <= px + 393 and py <= ty <= py + 852:
                    yield r * 4 + c, txt, fs
                    break


def test_v5_master_svg_and_png_dimensions():
    svg_file = DESIGN_DIR / "definitive-thesis-20-v5.svg"
    png_file = DESIGN_DIR / "definitive-thesis-20-v5.png"
    assert svg_file.exists() and svg_file.stat().st_size > 150_000
    assert png_file.exists() and png_file.stat().st_size > 700_000
    with Image.open(png_file) as im:
        assert im.size == (1940, 4940)


def test_v5_native_figcraft_file_valid():
    fc_file = DESIGN_DIR / "LexiQuest-Thesis-20-v5.figcraft"
    assert fc_file.exists() and fc_file.stat().st_size > 80_000
    res = subprocess.run([CLI, "info", str(fc_file)], capture_output=True, encoding="utf-8")
    assert res.returncode == 0, res.stderr
    assert "definitive-thesis-20-v5" in res.stdout


def test_v5_all_20_frames_and_5_boards_exist():
    frames_dir = DESIGN_DIR / "frames_20_v5"
    pngs = sorted(p.stem for p in frames_dir.glob("*.png"))
    assert pngs == EXPECTED_V5_SCREENS
    for board_name in [
        "board20_v5_1_auth_recovery_home.png",
        "board20_v5_2_vocab_4way_import.png",
        "board20_v5_3_exam_quiz_dictation.png",
        "board20_v5_4_matching_celebration_stats.png",
        "board20_v5_5_quests_shop_theme_profile.png",
    ]:
        bp = DESIGN_DIR / board_name
        assert bp.exists() and bp.stat().st_size > 80_000


def test_v5_interactive_html_links_all_screens():
    html_file = DESIGN_DIR / "LexiQuest-Thesis-20-v5-Prototype.html"
    assert html_file.exists() and html_file.stat().st_size > 800_000
    content = html_file.read_text(encoding="utf-8")
    for screen_id in EXPECTED_V5_SCREENS:
        assert f'id="{screen_id}"' in content


def test_v5_qa_zero_jargon_auth_cohesion_and_font_floor():
    """QA Zero-Defect Gate: Zero dev jargon inside phone viewports, Forgot Password present,
    Theme Preview framed on Screen 19, and >=10px font floor across all phone copy."""
    svg_file = DESIGN_DIR / "definitive-thesis-20-v5.svg"
    leaks: list[str] = []
    tiny_fonts: list[str] = []
    has_forgot_password = False
    has_theme_preview_label = False

    for s_idx, txt, fs in _iter_phone_texts(svg_file):
        if BANNED_PHONE_JARGON.search(txt):
            leaks.append(f"Screen {s_idx+1:02d}: {txt}")
        if fs < 10.0:
            tiny_fonts.append(f"Screen {s_idx+1:02d} ({fs}px): {txt}")
        if s_idx == 0 and "ลืมรหัสผ่าน?" in txt:
            has_forgot_password = True
        if s_idx == 18 and "ตัวอย่างธีมจากร้านค้า" in txt:
            has_theme_preview_label = True

    assert not leaks, f"Dev/OS jargon leaked inside phone UI:\n" + "\n".join(leaks)
    assert not tiny_fonts, f"Sub-10px unreadable text found:\n" + "\n".join(tiny_fonts)
    assert has_forgot_password, "Missing 'ลืมรหัสผ่าน?' on Screen 01 Login!"
    assert has_theme_preview_label, "Missing 'ตัวอย่างธีมจากร้านค้า' explicit framing on Screen 19!"
