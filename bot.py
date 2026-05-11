import os
import asyncio
import discord
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

INITIAL_EXTENSIONS = (
    "cogs.ping",
    "cogs.connect",
    "cogs.disconnect",
    "cogs.play",
)

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

@bot.command()
@commands.is_owner()
async def load(ctx, extension):
    try:
        await bot.load_extension(f"cogs.{extension}")
        await ctx.send(f"Loaded {extension}")
    except Exception as e:
        await ctx.send(f"Load failed: {e}")

@bot.command()
@commands.is_owner()
async def reload(ctx, extension):
    try:
        await bot.reload_extension(f"cogs.{extension}")
        await ctx.send(f"Reloaded {extension}")
    except Exception as e:
        await ctx.send(f"Reload failed: {e}")

@bot.command()
@commands.is_owner()
async def unload(ctx, extension):
    try:
        await bot.unload_extension(f"cogs.{extension}")
        await ctx.send(f"Unloaded {extension}")
    except Exception as e:
        await ctx.send(f"Unload failed: {e}")

async def main():
    if not TOKEN:
        raise RuntimeError("DISCORD_TOKEN is not set. Create a .env file with DISCORD_TOKEN=your_bot_token.")

    async with bot:
        for extension in INITIAL_EXTENSIONS:
            await bot.load_extension(extension)
        await bot.start(TOKEN)

asyncio.run(main())
