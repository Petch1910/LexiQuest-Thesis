"""Automated QA & Zero-Defect Verification Tests for LexiQuest-Thesis V5.5 (Craft & Delight Edition)."""
from pathlib import Path
import re
import shutil
import subprocess
import xml.etree.ElementTree as ET

from PIL import Image

DESIGN_DIR = Path(__file__).resolve().parent
CLI = shutil.which("figcraft-cli") or r"C:\Program Files\ArtCraft\FigCraft\figcraft-cli.exe"

EXPECTED_V55_SCREENS = [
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


def test_v55_master_svg_and_png_dimensions():
    svg_file = DESIGN_DIR / "definitive-thesis-20-v5-5.svg"
    png_file = DESIGN_DIR / "definitive-thesis-20-v5-5.png"
    assert svg_file.exists() and svg_file.stat().st_size > 150_000
    assert png_file.exists() and png_file.stat().st_size > 700_000
    with Image.open(png_file) as im:
        assert im.size == (1940, 4940)


def test_v55_native_figcraft_file_valid():
    fc_file = DESIGN_DIR / "LexiQuest-Thesis-20-v5-5.figcraft"
    assert fc_file.exists() and fc_file.stat().st_size > 80_000
    res = subprocess.run([CLI, "info", str(fc_file)], capture_output=True, encoding="utf-8")
    assert res.returncode == 0, res.stderr
    assert "definitive-thesis-20-v5-5" in res.stdout


def test_v55_all_20_frames_and_5_boards_exist():
    frames_dir = DESIGN_DIR / "frames_20_v5_5"
    pngs = sorted(p.stem for p in frames_dir.glob("*.png"))
    assert pngs == EXPECTED_V55_SCREENS
    for board_name in [
        "board20_v5_5_1_auth_otp_home.png",
        "board20_v5_5_2_vocab_rings_import.png",
        "board20_v5_5_3_exam_lexiquiz_keycaps.png",
        "board20_v5_5_4_matching_pb_coaching.png",
        "board20_v5_5_5_wardrobe_3theme_profile.png",
    ]:
        bp = DESIGN_DIR / board_name
        assert bp.exists() and bp.stat().st_size > 80_000


def test_v55_interactive_html_links_all_screens():
    html_file = DESIGN_DIR / "LexiQuest-Thesis-20-v5-5-Prototype.html"
    assert html_file.exists() and html_file.stat().st_size > 800_000
    content = html_file.read_text(encoding="utf-8")
    for screen_id in EXPECTED_V55_SCREENS:
        assert f'id="{screen_id}"' in content


def test_v55_qa_zero_jargon_and_craft_gates():
    svg_file = DESIGN_DIR / "definitive-thesis-20-v5-5.svg"
    leaks: list[str] = []
    tiny_fonts: list[str] = []
    checks = {"forgot": False, "otp": False, "streak": False, "coaching": False, "preview": False, "swatch": False}

    for s_idx, txt, fs in _iter_phone_texts(svg_file):
        if BANNED_PHONE_JARGON.search(txt):
            leaks.append(f"Screen {s_idx+1:02d}: {txt}")
        if fs < 10.0:
            tiny_fonts.append(f"Screen {s_idx+1:02d} ({fs}px): {txt}")
        if s_idx == 0 and "ลืมรหัสผ่าน?" in txt:
            checks["forgot"] = True
        if s_idx == 2 and "รหัส 6 หลัก" in txt:
            checks["otp"] = True
        if s_idx == 3 and "สตรีค 5 วัน" in txt:
            checks["streak"] = True
        if s_idx == 15 and "คำแนะนำวันนี้" in txt:
            checks["coaching"] = True
        if s_idx == 18 and "ตัวอย่างธีมจากร้านค้า" in txt:
            checks["preview"] = True
        if s_idx == 18 and "Matcha" in txt:
            checks["swatch"] = True

    assert not leaks, "Dev/OS jargon leaked inside phone UI:\n" + "\n".join(leaks)
    assert not tiny_fonts, "Sub-10px unreadable text found:\n" + "\n".join(tiny_fonts)
    for k, ok in checks.items():
        assert ok, f"Missing expected V5.5 craft feature check: {k}"
