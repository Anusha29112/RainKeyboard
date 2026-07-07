"""
===========================================================
utils.py

Utility functions used across Rain Keyboard application.

Author: Anusha
Version: 1.0
===========================================================
"""

from pathlib import Path
import logging
import random


logger = logging.getLogger(__name__)


# ---------------------------------------------------------
# Base Application Path
# ---------------------------------------------------------

def get_base_path() -> Path:
    """
    Returns the main application directory.

    Works both when running:
    - Python script
    - PyInstaller executable
    """

    try:
        import sys

        if getattr(sys, "frozen", False):
            return Path(sys.executable).parent

        return Path(__file__).parent

    except Exception as e:

        logger.error(
            f"Unable to determine base path: {e}"
        )

        return Path(".")


# ---------------------------------------------------------
# Folder Management
# ---------------------------------------------------------

def create_folder(path: Path):
    """
    Creates a folder if it does not exist.
    """

    try:

        path.mkdir(
            parents=True,
            exist_ok=True
        )

    except Exception as e:

        logger.error(
            f"Folder creation failed {path}: {e}"
        )


# ---------------------------------------------------------
# Theme Folder
# ---------------------------------------------------------

def get_theme_path(theme_name: str) -> Path:
    """
    Returns path of selected theme.

    Example:

    Rain
    |
    themes/
        rain/
    """

    theme_name = theme_name.lower()

    return (
        get_base_path()
        /
        "themes"
        /
        theme_name
    )


# ---------------------------------------------------------
# Sound File Finder
# ---------------------------------------------------------

def get_audio_files(folder: Path):
    """
    Returns all audio files from a folder.

    Supported:
    .wav
    .mp3
    .ogg
    """

    if not folder.exists():

        logger.warning(
            f"Audio folder missing: {folder}"
        )

        return []


    supported_formats = [
        ".wav",
        ".mp3",
        ".ogg"
    ]


    files = []


    for file in folder.iterdir():

        if file.suffix.lower() in supported_formats:

            files.append(file)


    return files



# ---------------------------------------------------------
# Random Sound Selection
# ---------------------------------------------------------

def get_random_file(files):
    """
    Returns a random audio file.

    Prevents crashes if list is empty.
    """

    if not files:

        return None


    return random.choice(files)



# ---------------------------------------------------------
# Application Resource Path
# ---------------------------------------------------------

def resource_path(relative_path: str):
    """
    Returns absolute path for resources.

    Used for:
    - icons
    - images
    - sounds
    """

    return (
        get_base_path()
        /
        relative_path
    )



# ---------------------------------------------------------
# Logging Helper
# ---------------------------------------------------------

def setup_logger():

    log_folder = (
        get_base_path()
        /
        "logs"
    )


    create_folder(log_folder)


    logging.basicConfig(
        level=logging.INFO,
        format=
        "%(asctime)s | %(levelname)s | %(message)s",
        handlers=[
            logging.FileHandler(
                log_folder /
                "rain_keyboard.log"
            ),
            logging.StreamHandler()
        ]
    )



# ---------------------------------------------------------
# File Validation
# ---------------------------------------------------------

def file_exists(path: Path) -> bool:
    """
    Checks if a file exists.
    """

    return path.exists() and path.is_file()



# ---------------------------------------------------------
# Clamp Values
# ---------------------------------------------------------

def clamp(
    value,
    minimum,
    maximum
):
    """
    Keeps value inside range.

    Example:

    volume 150

    becomes

    100
    """

    return max(
        minimum,
        min(
            maximum,
            value
        )
    )