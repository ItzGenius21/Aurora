"""
Moderation Commands Module
"""
import discord
from discord.ext import commands
from discord import app_commands
from datetime import datetime, timedelta
from config.settings import COLORS
from bot.utils.hybrid_helpers import hybrid_send, hybrid_defer

class ModerationCommands(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    async def setup_commands(self):
        # Add the cog to the bot for hybrid commands
        await self.bot.add_cog(self)
    
    @commands.hybrid_command(name="kick", description="Kick a member from the server")
    @app_commands.describe(member="The member to kick", reason="Reason for kicking")
    async def kick(self, ctx: commands.Context, member: discord.Member, reason: str = "No reason provided"):
        try:
            await member.kick(reason=reason)
            
            embed = discord.Embed(
                title="👢 Member Kicked",
                description=f"**{member.mention}** has been kicked.\nReason: {reason}",
                color=COLORS['moderation']
            )
            
            await hybrid_send(ctx, embed=embed)
            
        except discord.Forbidden:
            await hybrid_send(ctx, "❌ I don't have permission to kick this member!", ephemeral=True)
        except Exception as e:
            await hybrid_send(ctx, f"❌ An error occurred: {str(e)}", ephemeral=True)

    @commands.hybrid_command(name="ban", description="Ban a member from the server")
    @app_commands.describe(member="The member to ban", reason="Reason for banning")
    async def ban(self, ctx: commands.Context, member: discord.Member, reason: str = "No reason provided"):
        try:
            await member.ban(reason=reason, delete_message_days=1)
            
            embed = discord.Embed(
                title="🔨 Member Banned",
                description=f"**{member.mention}** has been banned.\nReason: {reason}",
                color=COLORS['error']
            )
            
            await hybrid_send(ctx, embed=embed)
            
        except discord.Forbidden:
            await hybrid_send(ctx, "❌ I don't have permission to ban this member!", ephemeral=True)
        except Exception as e:
            await hybrid_send(ctx, f"❌ An error occurred: {str(e)}", ephemeral=True)

    @commands.hybrid_command(name="timeout", description="Timeout a member")
    @app_commands.describe(
        member="The member to timeout",
        duration="Duration (e.g., 1h, 30m, 1d)",
        reason="Reason for timeout"
    )
    async def timeout(self, ctx: commands.Context, member: discord.Member, duration: str, reason: str = "No reason provided"):
        try:
            duration_mapping = {
                's': 'seconds', 'm': 'minutes', 'h': 'hours', 'd': 'days'
            }
            
            unit = duration[-1].lower()
            if unit not in duration_mapping:
                await hybrid_send(ctx, "❌ Invalid duration format! Use: 1s, 30m, 1h, 1d", ephemeral=True)
                return
            
            try:
                amount = int(duration[:-1])
            except ValueError:
                await hybrid_send(ctx, "❌ Invalid duration format! Use: 1s, 30m, 1h, 1d", ephemeral=True)
                return
            
            kwargs = {duration_mapping[unit]: amount}
            timeout_duration = timedelta(**kwargs)
            
            if timeout_duration.total_seconds() > 2419200:  # 28 days max
                await hybrid_send(ctx, "❌ Timeout duration cannot exceed 28 days!", ephemeral=True)
                return
            
            await member.timeout(timeout_duration, reason=reason)
            
            embed = discord.Embed(
                title="⏰ Member Timed Out",
                description=f"**{member.mention}** has been timed out.",
                color=COLORS['moderation'],
                timestamp=datetime.utcnow()
            )
            embed.add_field(name="Duration", value=duration, inline=True)
            embed.add_field(name="Reason", value=reason, inline=False)
            embed.add_field(name="Moderator", value=ctx.author.mention, inline=True)
            embed.set_footer(text="Moderation Action")
            
            await hybrid_send(ctx, embed=embed)
            
        except discord.Forbidden:
            await hybrid_send(ctx, "❌ I don't have permission to timeout this member!", ephemeral=True)
        except Exception as e:
            await hybrid_send(ctx, f"❌ An error occurred: {str(e)}", ephemeral=True)

    @commands.hybrid_command(name="clear", description="Delete a specified number of messages")
    @app_commands.describe(amount="Number of messages to delete (1-100)")
    async def clear(self, ctx: commands.Context, amount: int):
        if amount < 1 or amount > 100:
            await hybrid_send(ctx, "❌ Please specify a number between 1 and 100!", ephemeral=True)
            return
        
        # Check if this is a guild text channel that supports purge
        if not isinstance(ctx.channel, discord.TextChannel):
            await hybrid_send(ctx, "❌ This command can only be used in server text channels!", ephemeral=True)
            return
        
        try:
            deleted = await ctx.channel.purge(limit=amount)
            
            embed = discord.Embed(
                title="🧹 Messages Cleared",
                description=f"Successfully deleted **{len(deleted)}** messages.",
                color=COLORS['success'],
                timestamp=datetime.utcnow()
            )
            embed.set_footer(text=f"Cleared by {ctx.author.display_name}")
            
            await hybrid_send(ctx, embed=embed, ephemeral=True)
            
        except discord.Forbidden:
            await hybrid_send(ctx, "❌ I don't have permission to delete messages!", ephemeral=True)
        except Exception as e:
            await hybrid_send(ctx, f"❌ An error occurred: {str(e)}", ephemeral=True)