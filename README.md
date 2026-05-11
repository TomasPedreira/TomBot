# TomBot

## Setup

1. Create a virtual environment:
   `python -m venv .venv`
2. Activate it on PowerShell:
   `.\\.venv\\Scripts\\Activate.ps1`
3. Install dependencies:
   `python -m pip install -r requirements.txt`
4. Create `.env` from `.env.example` and set `DISCORD_TOKEN`.
5. Install FFmpeg or set `FFMPEG_PATH` in `.env` to the full path to `ffmpeg.exe`.
6. Start the bot:
   `python bot.py`
