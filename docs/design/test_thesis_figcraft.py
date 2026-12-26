"""Automated verification tests for LexiQuest-Thesis Definitive 16-Screen Blueprint."""
from pathlib import Path
import shutil
import subprocess

from PIL import Image

DESIGN_DIR = Path(__file__).resolve().parent
CLI = shutil.which("figcraft-cli") or r"C:\Program Files\ArtCraft\FigCraft\figcraft-cli.exe"

EXPECTED_SCREENS = [
    "01_login", "02_register", "03_verify_email", "04_home_hub",
    "05_categories", "06_vocab_list", "07_add_edit_word", "08_datamuse_batch",
    "09_practice_setup", "10_quiz_meaning_wallpaper", "11_speak_practice", "12_word_scramble",
    "13_sentence_builder", "14_score_history", "15_motivational_shop", "16_profile_settings",
]


def test_master_svg_and_png_dimensions():
    svg_file = DESIGN_DIR / "definitive-thesis-16-screens.svg"
    png_file = DESIGN_DIR / "definitive-thesis-16-screens.png"

    assert svg_file.exists() and svg_file.stat().st_size > 100_000
    assert png_file.exists() and png_file.stat().st_size > 500_000

    with Image.open(png_file) as im:
        assert im.size == (1940, 3860)


def test_native_figcraft_file_valid():
    fc_file = DESIGN_DIR / "LexiQuest-Thesis.figcraft"
    assert fc_file.exists() and fc_file.stat().st_size > 50_000

    res = subprocess.run([CLI, "info", str(fc_file)], capture_output=True, encoding="utf-8")
    assert res.returncode == 0, res.stderr
    assert "definitive-thesis-16-screens" in res.stdout


def test_all_16_frames_and_4_boards_exist():
    frames_dir = DESIGN_DIR / "frames"
    pngs = sorted(p.stem for p in frames_dir.glob("*.png"))
    assert pngs == EXPECTED_SCREENS

    for board_name in [
        "board_1_auth_onboarding.png",
        "board_2_hub_and_vocab_crud.png",
        "board_3_practice_4_skills.png",
        "board_4_shop_and_settings.png",
    ]:
        bp = DESIGN_DIR / board_name
        assert bp.exists() and bp.stat().st_size > 50_000


def test_interactive_html_links_all_16_screens():
    html_file = DESIGN_DIR / "LexiQuest-Thesis-Prototype.html"
    assert html_file.exists() and html_file.stat().st_size > 500_000
    content = html_file.read_text(encoding="utf-8")
    for screen_id in EXPECTED_SCREENS:
        assert f'id="{screen_id}"' in content
