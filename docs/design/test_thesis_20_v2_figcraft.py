"""Automated verification tests for LexiQuest-Thesis V2 (Editorial Lumina) 20-Screen Blueprint."""
from pathlib import Path
import shutil
import subprocess

from PIL import Image

DESIGN_DIR = Path(__file__).resolve().parent
CLI = shutil.which("figcraft-cli") or r"C:\Program Files\ArtCraft\FigCraft\figcraft-cli.exe"

EXPECTED_20_SCREENS = [
    "01_login", "02_register", "03_verify_email", "04_ios_widget_home",
    "05_categories", "06_vocab_list", "07_word_detail", "08_add_edit_import",
    "09_practice_setup", "10_flashcard_swipe", "11_quiz_wallpaper", "12_speak_practice",
    "13_word_scramble_diff", "14_sentence_builder", "15_score_share_card", "16_retention_analytics",
    "17_quests_badges", "18_motivational_shop", "19_wallpaper_preview", "20_profile_comfort_settings",
]


def test_v2_master_svg_and_png_dimensions():
    svg_file = DESIGN_DIR / "definitive-thesis-20-v2.svg"
    png_file = DESIGN_DIR / "definitive-thesis-20-v2.png"

    assert svg_file.exists() and svg_file.stat().st_size > 150_000
    assert png_file.exists() and png_file.stat().st_size > 700_000

    with Image.open(png_file) as im:
        assert im.size == (1940, 4780)


def test_v2_native_figcraft_file_valid():
    fc_file = DESIGN_DIR / "LexiQuest-Thesis-20-v2.figcraft"
    assert fc_file.exists() and fc_file.stat().st_size > 80_000

    res = subprocess.run([CLI, "info", str(fc_file)], capture_output=True, encoding="utf-8")
    assert res.returncode == 0, res.stderr
    assert "definitive-thesis-20-v2" in res.stdout


def test_v2_all_20_frames_and_5_boards_exist():
    frames_dir = DESIGN_DIR / "frames_20_v2"
    pngs = sorted(p.stem for p in frames_dir.glob("*.png"))
    assert pngs == EXPECTED_20_SCREENS

    for board_name in [
        "board20_v2_1_auth_widget_home.png",
        "board20_v2_2_vocab_word_detail.png",
        "board20_v2_3_flashcard_quiz_speak.png",
        "board20_v2_4_diff_sentence_analytics.png",
        "board20_v2_5_motivation_settings.png",
    ]:
        bp = DESIGN_DIR / board_name
        assert bp.exists() and bp.stat().st_size > 80_000


def test_v2_interactive_html_links_all_screens():
    html_file = DESIGN_DIR / "LexiQuest-Thesis-20-v2-Prototype.html"
    assert html_file.exists() and html_file.stat().st_size > 800_000
    content = html_file.read_text(encoding="utf-8")
    for screen_id in EXPECTED_20_SCREENS:
        assert f'id="{screen_id}"' in content
