# 🌧 Rain Keyboard

A desktop ambient keyboard sound application built with Python.

Every key press creates a relaxing environmental sound experience.

Type while listening to:

- Rain 🌧
- Thunderstorms ⛈
- Forest 🌲
- Ocean 🌊
- Fireplace 🔥

---

# Features

## Keyboard Sound Engine

Every keyboard press triggers a random sound.

Example:

```
A → rain drop
B → rain drop
Space → splash
Enter → thunder
```

---

## Available Themes

### 🌧 Rain

Soft rain sounds while typing.

### ⛈ Thunderstorm

Rain sounds with random thunder effects.

### 🌲 Forest

Nature ambience.

### 🌊 Ocean

Ocean wave atmosphere.

### 🔥 Fireplace

Relaxing fire sounds.

---

# Application Features

✅ Global keyboard detection

✅ Works in every application

✅ Modern dark interface

✅ Volume control

✅ Theme switching

✅ Background thunder

✅ System tray support

✅ Windows startup option

✅ Settings saved automatically

✅ Lightweight background application

---

# Project Structure

```
RainKeyboard/

│
├── main.py
├── gui.py
├── keyboard_listener.py
├── sound_player.py
├── settings.py
├── tray.py
├── startup.py
├── utils.py
│
├── themes/
│
│   ├── Rain/
│   │     rain1.wav
│   │     rain2.wav
│   │     thunder1.wav
│
│   ├── Forest/
│   ├── Ocean/
│   └── Fireplace/
│
├── assets/
│
├── config/
│     settings.json
│
├── requirements.txt
└── README.md
```

---

# Installation

## 1. Install Python

Download Python:

https://www.python.org/downloads/

Recommended:

Python 3.12+

---

## 2. Clone or Download Project

Open terminal inside project folder.

Example:

```
cd RainKeyboard
```

---

## 3. Create Virtual Environment

```
python -m venv venv
```

Activate:

Windows:

```
venv\Scripts\activate
```

---

## 4. Install Dependencies

```
pip install -r requirements.txt
```

---

# Adding Sounds

Create folders:

```
themes/

Rain/
Forest/
Ocean/
Fireplace/
```

Example:

```
themes/Rain/

rain1.wav
rain2.wav
rain3.wav
thunder1.wav
```

Rules:

Keyboard sounds:

```
rain1.wav
rain2.wav
rain3.wav
```

Thunder sounds:

```
thunder1.wav
thunder2.wav
```

The application automatically detects them.

---

# Running Application

Start:

```
python main.py
```

The application window will open.

Press:

```
Start
```

Now every keyboard press produces a sound.

---

# Building Windows EXE

Install PyInstaller:

```
pip install pyinstaller
```

Build:

```
pyinstaller ^
--name RainKeyboard ^
--windowed ^
--icon assets/icon.ico ^
main.py
```

After completion:

```
dist/

RainKeyboard.exe
```

---

# Controls

## GUI

Start:

Starts keyboard sound engine.

Stop:

Stops keyboard sounds.

Volume:

Controls sound level.

Theme:

Changes environment.

Thunder:

Starts background thunder.

---

# Technologies Used

Python

CustomTkinter

Pygame

Keyboard Listener

Pystray

Pillow

---

# Future Improvements

Possible additions:

- Custom sound pack importer
- Animated rain background
- User profiles
- Cloud synchronization
- Sound equalizer
- AI generated ambience
- Cross-platform support

---

# Author

Anusha

---

# License

Personal project.