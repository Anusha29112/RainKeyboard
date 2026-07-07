"""
===========================================================
sound_player.py

Audio engine for Rain Keyboard.

Responsible for:
- Loading sound themes
- Playing keyboard sounds
- Thunder ambience
- Volume control

Author: Anusha
Version: 1.0
===========================================================
"""

import pygame
import random
import threading
import time
import logging

from pathlib import Path

from utils import (
    get_theme_path,
    get_audio_files
)


logger = logging.getLogger(__name__)


class SoundPlayer:
    """
    Main audio controller.
    """


    def __init__(self, settings):

        self.settings = settings


        # pygame audio initialization

        pygame.mixer.init()


        self.enabled = True


        self.volume = (
            self.settings.volume / 100
        )


        self.current_theme = (
            self.settings.theme
        )


        self.keyboard_sounds = []

        self.thunder_sounds = []


        self.running = False


        self.thunder_thread = None


        self.load_theme(
            self.current_theme
        )


        logger.info(
            "Sound Player initialized"
        )


    # -----------------------------------------------------
    # Theme Loading
    # -----------------------------------------------------


    def load_theme(self, theme):

        """
        Loads sounds from selected theme.

        Example:

        themes/
          rain/
             rain1.wav
             rain2.wav
             thunder1.wav

        """

        logger.info(
            f"Loading theme: {theme}"
        )


        self.current_theme = theme


        theme_folder = (
            get_theme_path(theme)
        )


        if not theme_folder.exists():

            logger.warning(
                f"Theme folder missing: {theme_folder}"
            )

            return



        all_sounds = get_audio_files(
            theme_folder
        )


        self.keyboard_sounds = []

        self.thunder_sounds = []



        for sound in all_sounds:


            name = (
                sound.name.lower()
            )


            if "thunder" in name:

                self.thunder_sounds.append(
                    sound
                )

            else:

                self.keyboard_sounds.append(
                    sound
                )



        logger.info(
            f"Keyboard sounds: {len(self.keyboard_sounds)}"
        )

        logger.info(
            f"Thunder sounds: {len(self.thunder_sounds)}"
        )



    # -----------------------------------------------------
    # Keyboard Sound
    # -----------------------------------------------------


    def play_key_sound(self):

        """
        Plays random sound when key pressed.
        """


        if not self.enabled:

            return



        if not self.keyboard_sounds:

            return



        sound_file = random.choice(
            self.keyboard_sounds
        )


        self.play(
            sound_file
        )



    # -----------------------------------------------------
    # Play Audio
    # -----------------------------------------------------


    def play(self, sound_file):

        """
        Plays a sound file.

        Runs asynchronously so typing
        is not blocked.
        """


        try:


            def worker():


                sound = pygame.mixer.Sound(
                    str(sound_file)
                )


                sound.set_volume(
                    self.volume
                )


                sound.play()



            thread = threading.Thread(
                target=worker,
                daemon=True
            )


            thread.start()



        except Exception as e:


            logger.error(
                f"Sound error: {e}"
            )



    # -----------------------------------------------------
    # Volume
    # -----------------------------------------------------


    def set_volume(
        self,
        value
    ):

        """
        Set volume.

        Input:

        0 - 100
        """


        value = max(
            0,
            min(
                100,
                int(value)
            )
        )


        self.volume = (
            value / 100
        )


        self.settings.volume = value



    # -----------------------------------------------------
    # Enable / Disable
    # -----------------------------------------------------


    def enable(self):

        self.enabled = True


        self.settings.enabled = True



    def disable(self):

        self.enabled = False


        self.settings.enabled = False



    def toggle(self):


        if self.enabled:

            self.disable()

        else:

            self.enable()



    # -----------------------------------------------------
    # Thunder System
    # -----------------------------------------------------


    def start_thunderstorm(self):

        """
        Starts random thunder
        in background.
        """


        if self.running:

            return



        self.running = True


        self.thunder_thread = threading.Thread(

            target=self.thunder_loop,

            daemon=True

        )


        self.thunder_thread.start()



        logger.info(
            "Thunder started"
        )



    def stop_thunderstorm(self):


        self.running = False


        logger.info(
            "Thunder stopped"
        )



    def thunder_loop(self):


        while self.running:


            wait_time = random.randint(
                3,
                9
            )


            time.sleep(
                wait_time
            )



            if not self.running:

                break



            if not self.thunder_sounds:

                continue



            thunder = random.choice(
                self.thunder_sounds
            )


            self.play(
                thunder
            )



    # -----------------------------------------------------
    # Theme Switching
    # -----------------------------------------------------


    def change_theme(
        self,
        theme
    ):


        self.load_theme(
            theme
        )


        self.settings.theme = theme



    # -----------------------------------------------------
    # Shutdown
    # -----------------------------------------------------


    def shutdown(self):


        self.stop_thunderstorm()


        pygame.mixer.quit()


        logger.info(
            "Audio engine closed"
        )