import asyncio
import os
from pathlib import Path

from discord.ext import commands
import discord

class Play(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def play(self, ctx, text=None):
        if ctx.voice_client is None:
            await ctx.send("Not in voice")
            return
        if text is None:
            await ctx.send("Escreve o nome da musica burro de merda")
            return
        vc = ctx.voice_client

        if vc.is_playing():
            vc.stop()
        audio_dir = Path(__file__).resolve().parent.parent / "audio"
        query = text.casefold().strip()
        matches = [
            path for path in audio_dir.iterdir()
            if path.is_file() and query in path.stem.casefold()
        ]

        if not matches:
            await ctx.send(f"No music found for: {text}")
            return

        audio_path = matches[0]
        ffmpeg_path = os.getenv("FFMPEG_PATH") or "ffmpeg"
        try:
            def after_play(error):
                if error:
                    print(f"Player error: {error}")
                    return

                asyncio.run_coroutine_threadsafe(
                    ctx.send(f"Finished playing: {audio_path.name}"),
                    self.bot.loop,
                )

            source = discord.FFmpegPCMAudio(
                str(audio_path),
                executable=ffmpeg_path,
            )
            vc.play(source, after=after_play)
            await ctx.send(f"Playing: {audio_path.name}")
            print("voice latency:", vc.latency, "avg:", vc.average_latency)
        except FileNotFoundError:
            await ctx.send("FFmpeg not found. Install it or set FFMPEG_PATH in .env to ffmpeg.exe.")
        except Exception as e:
            await ctx.send(f"Play failed: {type(e).__name__}: {e}")
            print(f"Play failed: {type(e).__name__}: {e}")

    @commands.command()
    async def stop(self, ctx):
        vc = ctx.voice_client

        if vc is None:
            await ctx.send("Not in voice")
            return

        if not vc.is_playing() and not vc.is_paused():
            await ctx.send("Nothing is playing")
            return

        vc.stop()
        await ctx.send("Stopped playback")

async def setup(bot):
    await bot.add_cog(Play(bot))
