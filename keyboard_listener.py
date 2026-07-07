"""
===========================================================
keyboard_listener.py

Global keyboard event listener for Rain Keyboard.

Responsibilities:
- Detect keyboard presses
- Trigger sounds
- Run listener in background
- Maintain key statistics

Author: Anusha
Version: 1.0
===========================================================
"""

import keyboard
import threading
import logging


logger = logging.getLogger(__name__)


class KeyboardListener:
    """
    Listens for global keyboard events.
    """


    def __init__(self, sound_player):

        self.sound_player = sound_player

        self.running = False

        self.listener_thread = None

        self.key_count = 0



    # -----------------------------------------------------
    # Start Listener
    # -----------------------------------------------------


    def start(self):

        """
        Start global keyboard monitoring.
        """


        if self.running:

            logger.warning(
                "Keyboard listener already running"
            )

            return



        self.running = True



        self.listener_thread = threading.Thread(

            target=self.listen,

            daemon=True

        )


        self.listener_thread.start()



        logger.info(
            "Keyboard listener started"
        )



    # -----------------------------------------------------
    # Keyboard Loop
    # -----------------------------------------------------


    def listen(self):

        """
        Main keyboard monitoring loop.
        """


        keyboard.on_press(
            self.key_pressed
        )


        while self.running:

            keyboard.wait()



    # -----------------------------------------------------
    # Key Event
    # -----------------------------------------------------


    def key_pressed(self, event):

        """
        Called every time a key is pressed.
        """


        if not self.running:

            return



        self.key_count += 1



        try:


            self.sound_player.play_key_sound()



        except Exception as e:


            logger.error(
                f"Keyboard sound error: {e}"
            )



    # -----------------------------------------------------
    # Stop Listener
    # -----------------------------------------------------


    def stop(self):

        """
        Stop keyboard monitoring.
        """


        if not self.running:

            return



        self.running = False



        keyboard.unhook_all()



        logger.info(
            "Keyboard listener stopped"
        )



    # -----------------------------------------------------
    # Enable / Disable
    # -----------------------------------------------------


    def toggle(self):


        if self.running:

            self.stop()


        else:

            self.start()



    # -----------------------------------------------------
    # Statistics
    # -----------------------------------------------------


    def get_key_count(self):

        """
        Returns total keys pressed.
        """


        return self.key_count



    def reset_counter(self):

        """
        Reset statistics.
        """


        self.key_count = 0