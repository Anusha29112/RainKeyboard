"""
==========================================================
Rain Keyboard
----------------------------------------------------------
Main Entry Point

Author : Anusha
Version: 1.0
==========================================================
"""

import logging
import sys
from pathlib import Path

import customtkinter as ctk

from gui import RainKeyboardGUI
from settings import SettingsManager


# --------------------------------------------------------
# Configure Logging
# --------------------------------------------------------

LOG_FOLDER = Path("logs")
LOG_FOLDER.mkdir(exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(LOG_FOLDER / "rain_keyboard.log"),
        logging.StreamHandler(sys.stdout),
    ],
)

logger = logging.getLogger(__name__)


# --------------------------------------------------------
# Application
# --------------------------------------------------------


class RainKeyboardApplication:
    """
    Main Application Controller.
    Responsible for loading settings and launching the GUI.
    """

    def __init__(self):

        logger.info("Starting Rain Keyboard...")

        self.settings = SettingsManager()

        self.gui = RainKeyboardGUI(
            settings=self.settings
        )

    def run(self):
        """
        Launch GUI.
        """

        logger.info("Launching GUI...")
        self.gui.mainloop()


# --------------------------------------------------------
# Main
# --------------------------------------------------------

def main():

    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")

    try:

        app = RainKeyboardApplication()
        app.run()

    except KeyboardInterrupt:

        logger.info("Application closed.")

    except Exception as e:

        logger.exception(e)


if __name__ == "__main__":
    main()