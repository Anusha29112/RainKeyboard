"""
===========================================================
tray.py

System tray controller for Rain Keyboard.

Features:
- Minimize application to tray
- Restore window
- Enable/disable sounds
- Exit application

Author: Anusha
Version: 1.0
===========================================================
"""

import threading
import logging

import pystray

from PIL import Image, ImageDraw


logger = logging.getLogger(__name__)



class SystemTray:


    def __init__(self, gui):

        self.gui = gui

        self.icon = None



    # -----------------------------------------------------
    # Create Icon Image
    # -----------------------------------------------------


    def create_image(self):

        """
        Creates simple tray icon.

        Later you can replace this with:
        assets/icon.ico
        """


        image = Image.new(

            "RGB",

            (64,64),

            "black"

        )


        draw = ImageDraw.Draw(image)


        draw.ellipse(

            (10,10,54,54),

            fill="blue"

        )


        draw.text(

            (22,22),

            "🌧",

        )


        return image



    # -----------------------------------------------------
    # Tray Menu
    # -----------------------------------------------------


    def create_menu(self):


        return pystray.Menu(

            pystray.MenuItem(

                "Show",

                self.show_window

            ),


            pystray.MenuItem(

                "Start",

                self.start_sound

            ),


            pystray.MenuItem(

                "Stop",

                self.stop_sound

            ),


            pystray.MenuItem(

                "Exit",

                self.exit_app

            )

        )



    # -----------------------------------------------------
    # Start Tray
    # -----------------------------------------------------


    def start(self):


        image = self.create_image()


        menu = self.create_menu()


        self.icon = pystray.Icon(

            "RainKeyboard",

            image,

            "Rain Keyboard",

            menu

        )


        thread = threading.Thread(

            target=self.icon.run,

            daemon=True

        )


        thread.start()



        logger.info(
            "System tray started"
        )



    # -----------------------------------------------------
    # Restore Window
    # -----------------------------------------------------


    def show_window(self):


        self.gui.after(

            0,

            self.gui.deiconify

        )



    # -----------------------------------------------------
    # Controls
    # -----------------------------------------------------


    def start_sound(self,_=None):


        self.gui.start()



    def stop_sound(self,_=None):


        self.gui.stop()



    # -----------------------------------------------------
    # Exit
    # -----------------------------------------------------


    def exit_app(self,_=None):


        try:

            if self.icon:

                self.icon.stop()



            self.gui.close()


        except Exception as e:


            logger.error(e)