"""
===========================================================
gui.py

Main graphical user interface for Rain Keyboard.

Author: Anusha
Version: 1.0
===========================================================
"""

from tray import SystemTray
import customtkinter as ctk
import logging


from sound_player import SoundPlayer
from keyboard_listener import KeyboardListener


logger = logging.getLogger(__name__)


class RainKeyboardGUI(ctk.CTk):


    def __init__(self, settings):

        super().__init__()


        self.settings = settings


        self.title(
            "Rain Keyboard 🌧"
        )


        self.geometry(
            f"{self.settings.get('window_width')}x"
            f"{self.settings.get('window_height')}"
        )


        self.resizable(
            False,
            False
        )


        # ------------------------------------------------
        # Backend Services
        # ------------------------------------------------


        self.sound_player = SoundPlayer(
            self.settings
        )


        self.keyboard_listener = KeyboardListener(
            self.sound_player
        )

        self.tray = SystemTray(self)
        self.tray.start()

        self.create_widgets()


        self.update_statistics()



    # ====================================================
    # UI CREATION
    # ====================================================


    def create_widgets(self):


        # Main title

        self.title_label = ctk.CTkLabel(

            self,

            text="🌧 Rain Keyboard",

            font=ctk.CTkFont(
                size=32,
                weight="bold"
            )

        )


        self.title_label.pack(
            pady=25
        )



        # Status

        self.status_label = ctk.CTkLabel(

            self,

            text="Status: Ready",

            font=ctk.CTkFont(
                size=16
            )

        )


        self.status_label.pack(
            pady=10
        )



        # ------------------------------------------------
        # Theme Selection
        # ------------------------------------------------


        theme_frame = ctk.CTkFrame(
            self
        )


        theme_frame.pack(
            pady=15,
            padx=20,
            fill="x"
        )


        theme_label = ctk.CTkLabel(

            theme_frame,

            text="Theme"

        )


        theme_label.pack(
            pady=5
        )


        self.theme_box = ctk.CTkComboBox(

            theme_frame,

            values=[

                "Rain",
                "Forest",
                "Ocean",
                "Fireplace"

            ],

            command=self.change_theme

        )


        self.theme_box.pack(
            pady=10
        )


        self.theme_box.set(
            self.settings.theme
        )



        # ------------------------------------------------
        # Volume
        # ------------------------------------------------


        volume_frame = ctk.CTkFrame(
            self
        )


        volume_frame.pack(
            pady=15,
            padx=20,
            fill="x"
        )



        self.volume_label = ctk.CTkLabel(

            volume_frame,

            text=f"Volume: {self.settings.volume}%"

        )


        self.volume_label.pack()



        self.volume_slider = ctk.CTkSlider(

            volume_frame,

            from_=0,

            to=100,

            command=self.change_volume

        )


        self.volume_slider.pack(
            pady=10
        )


        self.volume_slider.set(

            self.settings.volume

        )



        # ------------------------------------------------
        # Buttons
        # ------------------------------------------------


        button_frame = ctk.CTkFrame(
            self
        )


        button_frame.pack(
            pady=20
        )



        self.start_button = ctk.CTkButton(

            button_frame,

            text="▶ Start",

            command=self.start

        )


        self.start_button.grid(

            row=0,

            column=0,

            padx=10

        )



        self.stop_button = ctk.CTkButton(

            button_frame,

            text="■ Stop",

            command=self.stop

        )


        self.stop_button.grid(

            row=0,

            column=1,

            padx=10

        )



        self.thunder_button = ctk.CTkButton(

            button_frame,

            text="⛈ Thunder",

            command=self.toggle_thunder

        )


        self.thunder_button.grid(

            row=0,

            column=2,

            padx=10

        )



        # ------------------------------------------------
        # Statistics
        # ------------------------------------------------


        self.stats_label = ctk.CTkLabel(

            self,

            text="Keys Pressed: 0",

            font=ctk.CTkFont(
                size=18
            )

        )


        self.stats_label.pack(
            pady=20
        )



        self.protocol(

            "WM_DELETE_WINDOW",

            self.close

        )



    # ====================================================
    # EVENTS
    # ====================================================


    def start(self):


        self.keyboard_listener.start()


        self.sound_player.enable()


        self.status_label.configure(

            text="Status: Running 🟢"

        )



    def stop(self):


        self.keyboard_listener.stop()


        self.sound_player.disable()


        self.status_label.configure(

            text="Status: Stopped 🔴"

        )



    def change_volume(self,value):


        value=int(value)


        self.volume_label.configure(

            text=f"Volume: {value}%"

        )


        self.sound_player.set_volume(
            value
        )



    def change_theme(self,value):


        self.sound_player.change_theme(
            value
        )



    def toggle_thunder(self):


        if self.sound_player.running:


            self.sound_player.stop_thunderstorm()


            self.thunder_button.configure(

                text="⛈ Thunder"

            )


        else:


            self.sound_player.start_thunderstorm()


            self.thunder_button.configure(

                text="⛈ Thunder ON"

            )



    # ====================================================
    # Statistics Update
    # ====================================================


    def update_statistics(self):


        count = (

            self.keyboard_listener
            .get_key_count()

        )


        self.stats_label.configure(

            text=f"Keys Pressed: {count}"

        )


        self.after(

            1000,

            self.update_statistics

        )



    # ====================================================
    # Close
    # ====================================================


    def close(self):


        try:

            self.keyboard_listener.stop()

            self.sound_player.shutdown()


        except Exception as e:

            logger.error(e)



        self.destroy()