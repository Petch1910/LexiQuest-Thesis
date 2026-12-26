"""Automated verification tests for LexiQuest-Thesis V3 (iOS 26 Spatial Liquid Glass) Blueprint."""
from pathlib import Path
import shutil
import subprocess

from PIL import Image

DESIGN_DIR = Path(__file__).resolve().parent
CLI = shutil.which("figcraft-cli") or r"C:\Program Files\ArtCraft\FigCraft\figcraft-cli.exe"

EXPECTED_V3_SCREENS = [
    "01_login", "02_register", "03_verify_email", "04_spatial_home_path",
    "05_categories", "06_vocab_list", "07_word_detail_morph", "08_add_edit_import",
    "09_practice_setup", "10_flashcard_swipe", "11_quiz_wallpaper", "12_speak_practice",
    "13_word_scramble_diff", "14_sentence_builder", "15_celebration_popup", "16_expanded_dashboard",
    "17_quests_badges", "18_shop_freeze_popup", "19_wallpaper_preview", "20_profile_comfort_settings",
]


def test_v3_master_svg_and_png_dimensions():
    svg_file = DESIGN_DIR / "definitive-thesis-20-v3.svg"
    png_file = DESIGN_DIR / "definitive-thesis-20-v3.png"
    assert svg_file.exists() and svg_file.stat().st_size > 150_000
    assert png_file.exists() and png_file.stat().st_size > 700_000
    with Image.open(png_file) as im:
        assert im.size == (1940, 4780)


def test_v3_native_figcraft_file_valid():
    fc_file = DESIGN_DIR / "LexiQuest-Thesis-20-v3.figcraft"
    assert fc_file.exists() and fc_file.stat().st_size > 80_000
    res = subprocess.run([CLI, "info", str(fc_file)], capture_output=True, encoding="utf-8")
    assert res.returncode == 0, res.stderr
    assert "definitive-thesis-20-v3" in res.stdout


def test_v3_all_20_frames_and_5_boards_exist():
    frames_dir = DESIGN_DIR / "frames_20_v3"
    pngs = sorted(p.stem for p in frames_dir.glob("*.png"))
    assert pngs == EXPECTED_V3_SCREENS
    for board_name in [
        "board20_v3_1_spatial_home.png",
        "board20_v3_2_vocab_morph_sheet.png",
        "board20_v3_3_island_toast_practice.png",
        "board20_v3_4_celebration_dashboard.png",
        "board20_v3_5_popups_settings.png",
    ]:
        bp = DESIGN_DIR / board_name
        assert bp.exists() and bp.stat().st_size > 80_000


def test_v3_interactive_html_links_all_screens():
    html_file = DESIGN_DIR / "LexiQuest-Thesis-20-v3-Prototype.html"
    assert html_file.exists() and html_file.stat().st_size > 800_000
    content = html_file.read_text(encoding="utf-8")
    for screen_id in EXPECTED_V3_SCREENS:
        assert f'id="{screen_id}"' in content
