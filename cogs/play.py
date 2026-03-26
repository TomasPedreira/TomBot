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
        path = f"./TomBot/audio/{text}"
        try:
            source = discord.FFmpegPCMAudio("./TomBot/audio/allah.mp3")
            vc.play(source)
            await ctx.send(f"Playing: {path}")
            print("voice latency:", vc.latency, "avg:", vc.average_latency)
        except Exception as e:
            await ctx.send(f"Play failed: {type(e).__name__}: {e}")
            print(f"Play failed: {type(e).__name__}: {e}")

async def setup(bot):
    await bot.add_cog(Play(bot))