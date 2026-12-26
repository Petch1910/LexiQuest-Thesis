"""Automated verification tests for LexiQuest-Thesis V4 (Flagship Android 2026) Blueprint."""
from pathlib import Path
import shutil
import subprocess

from PIL import Image

DESIGN_DIR = Path(__file__).resolve().parent
CLI = shutil.which("figcraft-cli") or r"C:\Program Files\ArtCraft\FigCraft\figcraft-cli.exe"

EXPECTED_V4_SCREENS = [
    "01_login", "02_register", "03_verify_email", "04_android_atomic_home",
    "05_categories", "06_vocab_list", "07_word_detail", "08_4way_word_import",
    "09_exam_arcade_hub", "10_flashcard_swipe", "11_quiz_wallpaper", "12_audio_dictation",
    "13_matching_pairs", "14_sentence_builder", "15_score_speed_exam", "16_nothing_analytics",
    "17_quests_m3e_badges", "18_motivational_shop", "19_wallpaper_preview", "20_oneui_comfort_settings",
]


def test_v4_master_svg_and_png_dimensions():
    svg_file = DESIGN_DIR / "definitive-thesis-20-v4.svg"
    png_file = DESIGN_DIR / "definitive-thesis-20-v4.png"
    assert svg_file.exists() and svg_file.stat().st_size > 150_000
    assert png_file.exists() and png_file.stat().st_size > 700_000
    with Image.open(png_file) as im:
        assert im.size == (1940, 4780)


def test_v4_native_figcraft_file_valid():
    fc_file = DESIGN_DIR / "LexiQuest-Thesis-20-v4.figcraft"
    assert fc_file.exists() and fc_file.stat().st_size > 80_000
    res = subprocess.run([CLI, "info", str(fc_file)], capture_output=True, encoding="utf-8")
    assert res.returncode == 0, res.stderr
    assert "definitive-thesis-20-v4" in res.stdout


def test_v4_all_20_frames_and_5_boards_exist():
    frames_dir = DESIGN_DIR / "frames_20_v4"
    pngs = sorted(p.stem for p in frames_dir.glob("*.png"))
    assert pngs == EXPECTED_V4_SCREENS
    for board_name in [
        "board20_v4_1_android_atomic_home.png",
        "board20_v4_2_oneui_vocab_4way_import.png",
        "board20_v4_3_exam_arcade_dictation.png",
        "board20_v4_4_matching_speed_nothing.png",
        "board20_v4_5_m3e_badges_oneui_settings.png",
    ]:
        bp = DESIGN_DIR / board_name
        assert bp.exists() and bp.stat().st_size > 80_000


def test_v4_interactive_html_links_all_screens():
    html_file = DESIGN_DIR / "LexiQuest-Thesis-20-v4-Prototype.html"
    assert html_file.exists() and html_file.stat().st_size > 800_000
    content = html_file.read_text(encoding="utf-8")
    for screen_id in EXPECTED_V4_SCREENS:
        assert f'id="{screen_id}"' in content
