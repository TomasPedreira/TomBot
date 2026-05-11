from discord.ext import commands

class Connect(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def connect(self, ctx, *, text=None):
        if ctx.guild is None:
            await ctx.send("This only works in a server.")
            return

        if ctx.author.voice is None or ctx.author.voice.channel is None:
            await ctx.send("You are not in a voice channel.")
            return

        channel = ctx.author.voice.channel
        print(ctx.voice_client)
        try:
            if ctx.voice_client is not None:
                await ctx.send(f"Moved to {channel.name}")
                await ctx.voice_client.move_to(channel)
            else:
                vc = await channel.connect()
                await ctx.send(f"Joined {channel.name}")
                print("connected:", vc, "guild vc:", ctx.guild.voice_client)
        except Exception as e:
            await ctx.send(f"Join failed: {type(e).__name__}: {e}")
            print(f"Join failed: {type(e).__name__}: {e}")

async def setup(bot):
    await bot.add_cog(Connect(bot))
