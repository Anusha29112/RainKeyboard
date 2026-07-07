"""
===========================================================
settings.py

Handles loading and saving application settings.
===========================================================
"""

from pathlib import Path
import json
import logging

logger = logging.getLogger(__name__)


class SettingsManager:

    DEFAULT_SETTINGS = {
        "theme": "Rain",
        "volume": 80,
        "enabled": True,
        "run_on_startup": False,
        "run_in_background": True,
        "window_width": 850,
        "window_height": 650
    }

    def __init__(self):

        self.config_folder = Path("config")
        self.config_folder.mkdir(exist_ok=True)

        self.settings_file = self.config_folder / "settings.json"

        self.settings = {}

        self.load()

    #####################################################

    def load(self):

        """
        Load settings from JSON.
        """

        if not self.settings_file.exists():

            logger.info("Creating default settings.")

            self.settings = self.DEFAULT_SETTINGS.copy()

            self.save()

            return

        try:

            with open(self.settings_file, "r") as file:

                self.settings = json.load(file)

        except Exception as e:

            logger.error(e)

            self.settings = self.DEFAULT_SETTINGS.copy()

            self.save()

    #####################################################

    def save(self):

        """
        Save settings to JSON.
        """

        with open(self.settings_file, "w") as file:

            json.dump(
                self.settings,
                file,
                indent=4
            )

    #####################################################

    def get(self, key):

        return self.settings.get(
            key,
            self.DEFAULT_SETTINGS.get(key)
        )

    #####################################################

    def set(self, key, value):

        self.settings[key] = value

        self.save()

    #####################################################

    def toggle_enabled(self):

        current = self.get("enabled")

        self.set("enabled", not current)

    #####################################################

    def reset_defaults(self):

        self.settings = self.DEFAULT_SETTINGS.copy()

        self.save()

    #####################################################

    @property
    def theme(self):

        return self.get("theme")

    @theme.setter
    def theme(self, value):

        self.set("theme", value)

    #####################################################

    @property
    def volume(self):

        return self.get("volume")

    @volume.setter
    def volume(self, value):

        value = max(0, min(100, int(value)))

        self.set("volume", value)

    #####################################################

    @property
    def enabled(self):

        return self.get("enabled")

    @enabled.setter
    def enabled(self, value):

        self.set("enabled", bool(value))