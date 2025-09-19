"""
Action Commands Module
"""
import discord
from discord.ext import commands
from discord import app_commands
from datetime import datetime
from typing import Optional
from bot.utils.gif_handler import get_gif
from bot.utils.hybrid_helpers import hybrid_send
from config.settings import COLORS

class ActionCommands(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    async def setup_commands(self):
        # Add the cog to the bot for hybrid commands
        await self.bot.add_cog(self)

    @commands.hybrid_command(name="hug", description="Give someone a warm hug!")
    @app_commands.describe(user="The user you want to hug")
    async def hug(self, ctx: commands.Context, user: discord.Member):
        gif_url = await get_gif("hug")
        
        embed = discord.Embed(
            title="🤗 Hug!",
            description=f"**{ctx.author.mention}** hugs **{user.mention}**!",
            color=0xffb3d9
        )
        
        if gif_url:
            embed.set_image(url=gif_url)
        
        await hybrid_send(ctx, embed=embed)

    @commands.hybrid_command(name="kiss", description="Give someone a sweet kiss!")
    @app_commands.describe(user="The user you want to kiss")
    async def kiss(self, ctx: commands.Context, user: discord.Member):
        gif_url = await get_gif("kiss")
        
        embed = discord.Embed(
            title="💋 Kiss!",
            description=f"**{ctx.author.mention}** kisses **{user.mention}**!",
            color=0xff6b9d
        )
        
        if gif_url:
            embed.set_image(url=gif_url)
        
        await hybrid_send(ctx, embed=embed)

    @commands.hybrid_command(name="slap", description="Slap someone playfully!")
    @app_commands.describe(user="The user you want to slap")
    async def slap(self, ctx: commands.Context, user: discord.Member):
        gif_url = await get_gif("slap")
        
        embed = discord.Embed(
            title="👋 Slap!",
            description=f"**{ctx.author.mention}** slaps **{user.mention}**!",
            color=0xff6b6b
        )
        
        if gif_url:
            embed.set_image(url=gif_url)
        
        await hybrid_send(ctx, embed=embed)

    @commands.hybrid_command(name="poke", description="Poke someone to get their attention!")
    @app_commands.describe(user="The user you want to poke")
    async def poke(self, ctx: commands.Context, user: discord.Member):
        gif_url = await get_gif("poke")
        
        embed = discord.Embed(
            title="👆 Poke!",
            description=f"**{ctx.author.mention}** pokes **{user.mention}**!",
            color=0xffd93d
        )
        
        if gif_url:
            embed.set_image(url=gif_url)
        
        await hybrid_send(ctx, embed=embed)

    @commands.hybrid_command(name="pat", description="Give someone a gentle pat!")
    @app_commands.describe(user="The user you want to pat")
    async def pat(self, ctx: commands.Context, user: discord.Member):
        gif_url = await get_gif("pat head")
        
        embed = discord.Embed(
            title="🤚 Pat!",
            description=f"**{ctx.author.mention}** pats **{user.mention}**!",
            color=0xa8e6cf
        )
        
        if gif_url:
            embed.set_image(url=gif_url)
        
        await hybrid_send(ctx, embed=embed)

    @commands.hybrid_command(name="cuddle", description="Cuddle with someone!")
    @app_commands.describe(user="The user you want to cuddle")
    async def cuddle(self, ctx: commands.Context, user: discord.Member):
        gif_url = await get_gif("cuddle")
        
        embed = discord.Embed(
            title="🫂 Cuddle!",
            description=f"**{ctx.author.mention}** cuddles with **{user.mention}**!",
            color=0xffaaa5
        )
        
        if gif_url:
            embed.set_image(url=gif_url)
        
        embed.set_footer(text="Cuddles make everything better!", 
                        icon_url=self.bot.user.avatar.url if self.bot.user and self.bot.user.avatar else None)
        
        await hybrid_send(ctx, embed=embed)

    @commands.hybrid_command(name="dance", description="Dance with someone or by yourself!")
    @app_commands.describe(user="The user you want to dance with (optional)")
    async def dance(self, ctx: commands.Context, user: Optional[discord.Member] = None):
        gif_url = await get_gif("dance")
        
        if user:
            embed = discord.Embed(
                title="💃 Let's Dance!",
                description=f"**{ctx.author.mention}** dances with **{user.mention}**! What amazing moves! 🕺",
                color=0xc44569,
                timestamp=datetime.utcnow()
            )
        else:
            embed = discord.Embed(
                title="💃 Solo Dance!",
                description=f"**{ctx.author.mention}** is dancing solo! Looking great! 🕺",
                color=0xc44569,
                timestamp=datetime.utcnow()
            )
        
        if gif_url:
            embed.set_image(url=gif_url)
        
        embed.set_footer(text="Dance like nobody's watching!", 
                        icon_url=self.bot.user.avatar.url if self.bot.user and self.bot.user.avatar else None)
        
        await hybrid_send(ctx, embed=embed)

    @commands.hybrid_command(name="wave", description="Wave hello to someone!")
    @app_commands.describe(user="The user you want to wave to")
    async def wave(self, ctx: commands.Context, user: discord.Member):
        gif_url = await get_gif("wave hello")
        
        embed = discord.Embed(
            title="👋 Friendly Wave!",
            description=f"**{ctx.author.mention}** waves hello to **{user.mention}**! Hey there! 😊",
            color=0x54a0ff,
            timestamp=datetime.utcnow()
        )
        
        if gif_url:
            embed.set_image(url=gif_url)
        
        embed.set_footer(text="Such a friendly greeting!", 
                        icon_url=self.bot.user.avatar.url if self.bot.user and self.bot.user.avatar else None)
        
        await hybrid_send(ctx, embed=embed)