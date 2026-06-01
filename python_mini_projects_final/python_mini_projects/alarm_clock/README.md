# ⏰ Alarm Clock

A terminal-based countdown alarm clock built with Python.

## Features
- Live MM:SS countdown display
- Plays an MP3 alarm when time is up
- Input validation — rejects negative numbers and non-integers

## Setup

```bash
pip install playsound
```

Place `Alarm-sound.mp3` in the same directory as the script.

## Usage

```bash
python alarm_clock.py
```

You'll be prompted for minutes and seconds. The terminal clears and shows a live countdown.

## Project Structure

```
alarm_clock/
├── alarm_clock.py      # Main script
├── Alarm-sound.mp3     # Alarm audio (add your own)
└── README.md
```
