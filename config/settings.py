"""
Bot Configuration Settings
"""
import os
from discord import Intents

# Bot Configuration
BOT_PREFIX = "!"
BOT_DESCRIPTION = "A comprehensive Discord bot with music, moderation, and entertainment features"

# Discord Intents
INTENTS = Intents.default()
INTENTS.message_content = True
INTENTS.voice_states = True
INTENTS.guilds = True
INTENTS.guild_messages = True
INTENTS.members = True  # Required for member join events

# Environment Variables
DISCORD_TOKEN = os.getenv('DISCORD_TOKEN')
TENOR_API_KEY = os.getenv('TENOR_API_KEY')
BOT_INVITE_LINK = os.getenv('BOT_INVITE_LINK')
SUPPORT_SERVER_LINK = os.getenv('SUPPORT_SERVER_LINK')
WELCOME_IMAGE_URL = os.getenv('WELCOME_IMAGE_URL')

# Music Configuration
YTDL_OPTIONS = {
    'format': 'bestaudio/best',
    'outtmpl': '%(extractor)s-%(id)s-%(title)s.%(ext)s',
    'restrictfilenames': True,
    'noplaylist': True,
    'nocheckcertificate': True,
    'ignoreerrors': False,
    'logtostderr': False,
    'quiet': True,
    'no_warnings': True,
    'default_search': 'auto',
    'source_address': '0.0.0.0'
}

FFMPEG_OPTIONS = {
    'before_options': '-reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5',
    'options': '-vn',
    'executable': 'ffmpeg'
}

# Embed Colors - Blue Theme
COLORS = {
    'music': 0x3498db,        # Bright blue
    'moderation': 0x2980b9,   # Medium blue
    'action': 0x5dade2,       # Light blue
    'info': 0x74b9ff,        # Sky blue
    'help': 0x0984e3,        # Royal blue
    'utility': 0x6c5ce7,     # Blue-purple
    'error': 0x6b73ff,       # Blue-purple (error)
    'success': 0x00b8d4      # Blue-cyan
}