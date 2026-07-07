"""
===========================================================
startup.py

Windows startup manager for Rain Keyboard.

Features:
- Add application to Windows startup
- Remove application from startup
- Check startup status

Author: Anusha
Version: 1.0
===========================================================
"""


import os
import sys
import logging
from pathlib import Path


logger = logging.getLogger(__name__)


class StartupManager:


    def __init__(self):

        self.app_name = "RainKeyboard"


        self.startup_folder = (

            Path(
                os.getenv("APPDATA")
            )

            /

            "Microsoft"

            /

            "Windows"

            /

            "Start Menu"

            /

            "Programs"

            /

            "Startup"

        )


        self.shortcut_path = (

            self.startup_folder

            /

            f"{self.app_name}.bat"

        )



    # -----------------------------------------------------
    # Get Application Path
    # -----------------------------------------------------


    def get_application_path(self):

        """
        Returns current executable/script path.
        """

        if getattr(
            sys,
            "frozen",
            False
        ):

            return sys.executable


        return Path(
            sys.argv[0]
        ).resolve()



    # -----------------------------------------------------
    # Enable Startup
    # -----------------------------------------------------


    def enable_startup(self):

        """
        Creates startup batch file.
        """


        try:


            self.startup_folder.mkdir(

                parents=True,

                exist_ok=True

            )



            app_path = (

                self.get_application_path()

            )



            command = (

                f'@echo off\n'

                f'start "" "{app_path}"'

            )



            with open(

                self.shortcut_path,

                "w"

            ) as file:


                file.write(command)



            logger.info(

                "Startup enabled"

            )


            return True



        except Exception as e:


            logger.error(

                f"Startup enable failed: {e}"

            )


            return False



    # -----------------------------------------------------
    # Disable Startup
    # -----------------------------------------------------


    def disable_startup(self):

        """
        Removes startup file.
        """


        try:


            if self.shortcut_path.exists():


                self.shortcut_path.unlink()



            logger.info(

                "Startup disabled"

            )


            return True



        except Exception as e:


            logger.error(

                f"Startup disable failed: {e}"

            )


            return False



    # -----------------------------------------------------
    # Check Status
    # -----------------------------------------------------


    def is_enabled(self):

        """
        Checks if startup is enabled.
        """


        return (

            self.shortcut_path.exists()

        )



    # -----------------------------------------------------
    # Toggle
    # -----------------------------------------------------


    def toggle(self):

        """
        Enable/Disable startup.
        """


        if self.is_enabled():


            return self.disable_startup()



        else:


            return self.enable_startup()