import discord
from discord.ext import commands
from typing import Optional

async def hybrid_send(ctx: commands.Context, content: Optional[str] = None, embed: Optional[discord.Embed] = None, view: Optional[discord.ui.View] = None, ephemeral: bool = False):
    """
    Hybrid-safe send function that works for both slash and prefix commands
    """
    # Build kwargs to avoid passing None values
    kwargs = {}
    if content is not None:
        kwargs['content'] = content
    if embed is not None:
        kwargs['embed'] = embed
    if view is not None:
        kwargs['view'] = view
    
    if hasattr(ctx, 'interaction') and ctx.interaction and hasattr(ctx.interaction, 'response'):
        # This is a slash command
        if ctx.interaction.response.is_done():
            # Response already sent, use followup
            await ctx.interaction.followup.send(ephemeral=ephemeral, **kwargs)
        else:
            # Send initial response
            await ctx.interaction.response.send_message(ephemeral=ephemeral, **kwargs)
    else:
        # This is a prefix command - ignore ephemeral
        await ctx.send(**kwargs)

async def hybrid_defer(ctx: commands.Context):
    """
    Hybrid-safe defer function
    """
    if hasattr(ctx, 'interaction') and ctx.interaction and hasattr(ctx.interaction, 'response'):
        await ctx.interaction.response.defer()
    else:
        # For prefix commands, just start typing
        async with ctx.typing():
            pass