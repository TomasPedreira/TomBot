from discord.ext import commands

class Disconnect(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def disconnect(self, ctx):
        if ctx.guild is None:
            await ctx.send("This only works in a server.")
            return

        if ctx.voice_client is None:
            await ctx.send("Not connected to voice.")
            return

        try:
            channel_name = ctx.voice_client.channel.name
            await ctx.voice_client.disconnect()
            await ctx.send(f"Disconnected from {channel_name}")
        except Exception as e:
            await ctx.send(f"Disconnect failed: {type(e).__name__}: {e}")
            print(f"Disconnect failed: {type(e).__name__}: {e}")

async def setup(bot):
    await bot.add_cog(Disconnect(bot))
