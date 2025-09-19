"""
Event Handlers Module
"""
import discord
from discord.ext import commands

# Import welcome settings storage
from config.welcome_settings import get_guild_settings
from config.settings import WELCOME_IMAGE_URL

class ServerWelcomeView(discord.ui.View):
    """Enhanced view for server welcome messages with interactive buttons"""
    
    def __init__(self, guild):
        super().__init__(timeout=None)  # Persistent view
        self.guild = guild
    
    @discord.ui.button(
        label="📋 Privacy Policy", 
        style=discord.ButtonStyle.secondary,
        emoji="🛡️",
        row=0
    )
    async def privacy_policy_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        """Handle privacy policy button click"""
        privacy_embed = discord.Embed(
            title="🛡️ Aurora Bot Privacy Policy",
            description="**Your privacy and data security are our top priorities!**\n\nBy using Aurora Bot, you acknowledge our privacy terms:",
            color=0x5865F2
        )
        
        privacy_embed.add_field(
            name="📊 **Data We Collect**",
            value="• **Server Information:** Server ID, member count for bot functionality\n• **User Data:** User ID, XP points, economy balances for game features\n• **Message Content:** Only for command processing (not stored)\n• **Voice Activity:** Temporary data for music streaming only",
            inline=False
        )
        
        privacy_embed.add_field(
            name="🔒 **Data Protection**",
            value="• All data is stored locally and securely\n• No personal information is shared with third parties\n• Data is only used to provide bot functionality\n• You can request data deletion anytime",
            inline=False
        )
        
        privacy_embed.add_field(
            name="📞 **Contact & Rights**",
            value="• Use `/info` command for support links\n• Right to data access and deletion\n• Privacy policy updates will be announced\n• **Full privacy policy:** [Coming Soon - Link will be added]",
            inline=False
        )
        
        privacy_embed.set_footer(
            text="Aurora Bot • Committed to your privacy and security",
            icon_url=interaction.client.user.display_avatar.url
        )
        privacy_embed.timestamp = discord.utils.utcnow()
        
        await interaction.response.send_message(embed=privacy_embed, ephemeral=True)
    
    @discord.ui.button(
        label="🎵 Try Music",
        style=discord.ButtonStyle.primary,
        emoji="🎶",
        row=0
    )
    async def music_demo_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        """Handle music demo button click"""
        music_embed = discord.Embed(
            title="🎵 Aurora Music System",
            description="**Ready to bring amazing music to your server!** 🎶\n\nHere's how to get started with Aurora's powerful music features:",
            color=0x9d4edd
        )
        
        music_embed.add_field(
            name="🎯 **Quick Start Commands**",
            value="`/play [song name]` - Play any song from YouTube\n`/skip` - Skip to the next song in queue\n`/queue` - View the current music queue\n`/volume [1-100]` - Adjust playback volume\n`/stop` - Stop music and clear queue",
            inline=False
        )
        
        music_embed.add_field(
            name="✨ **Pro Features**",
            value="🔄 **Queue System** - Add multiple songs\n🎚️ **Volume Control** - Perfect audio levels\n📱 **Voice Channel Auto-Join** - Smart connection\n🎭 **Now Playing Display** - Beautiful song info\n⏯️ **Pause/Resume** - Full playback control",
            inline=False
        )
        
        music_embed.add_field(
            name="🚀 **Try It Now!**",
            value="**Example:** `/play never gonna give you up`\n**Join a voice channel first, then use the command!** 🎧",
            inline=False
        )
        
        music_embed.set_thumbnail(url="https://cdn.discordapp.com/emojis/742847561783746570.gif")
        music_embed.set_footer(
            text="🎵 High-quality music streaming powered by yt-dlp",
            icon_url=interaction.client.user.display_avatar.url
        )
        
        await interaction.response.send_message(embed=music_embed, ephemeral=True)
    
    @discord.ui.button(
        label="💰 Economy Guide",
        style=discord.ButtonStyle.success,
        emoji="💎",
        row=0
    )
    async def economy_guide_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        """Handle economy guide button click"""
        economy_embed = discord.Embed(
            title="💰 Aurora Economy System",
            description="**Start your journey to virtual wealth!** 💎\n\nAurora features a complete economy with jobs, daily rewards, and shopping!",
            color=0x57f287
        )
        
        economy_embed.add_field(
            name="💸 **Earning Money**",
            value="`/daily` - Get daily coins (up to 500 with streaks!)\n`/work` - Choose from 6 different jobs\n`/level up` - Earn 50 coins per level gained\nChat actively to gain XP and level up!",
            inline=False
        )
        
        economy_embed.add_field(
            name="🎮 **Games & Fun**",
            value="`/coinflip [amount]` - Double or nothing!\n`/slots [amount]` - Try your luck at slots\n`/leaderboard` - See the richest users\n`/rank` - Check your level and XP",
            inline=False
        )
        
        economy_embed.add_field(
            name="🛒 **Shop & Rewards**",
            value="`/shop` - Browse items to purchase\n`/inventory` - View your items\n`/bank` - Secure coin storage\nBuy custom roles, titles, and more!",
            inline=False
        )
        
        economy_embed.add_field(
            name="🚀 **Get Started**",
            value="**Type `/daily` right now to get your first coins!** 💰",
            inline=False
        )
        
        economy_embed.set_footer(
            text="💎 Complete economy system with persistent data",
            icon_url=interaction.client.user.display_avatar.url
        )
        
        await interaction.response.send_message(embed=economy_embed, ephemeral=True)
    
    @discord.ui.button(
        label="🎯 All Commands",
        style=discord.ButtonStyle.secondary,
        emoji="📋",
        row=1
    )
    async def all_commands_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        """Handle all commands button click"""
        commands_embed = discord.Embed(
            title="📋 Aurora Bot Commands",
            description="**Complete command list - 59 powerful commands!** ⚡\n\n*Use either `/command` or `!command` format*",
            color=0xfee75c
        )
        
        commands_embed.add_field(
            name="🎵 **Music (12 commands)**",
            value="`play` `skip` `stop` `queue` `volume` `pause` `resume` `nowplaying` `shuffle` `loop` `disconnect` `move`",
            inline=False
        )
        
        commands_embed.add_field(
            name="💰 **Economy (15 commands)**",
            value="`balance` `daily` `work` `shop` `buy` `inventory` `bank` `deposit` `withdraw` `pay` `coinflip` `slots` `leaderboard` `give` `reset`",
            inline=False
        )
        
        commands_embed.add_field(
            name="📈 **Leveling (8 commands)**",
            value="`rank` `levels` `setlevel` `addxp` `leaderboard` `setxpmultiplier` `viewxpmultiplier` `rewards`",
            inline=False
        )
        
        commands_embed.add_field(
            name="🛡️ **Moderation (12 commands)**",
            value="`ban` `unban` `kick` `mute` `unmute` `warn` `warnings` `clear` `slowmode` `lock` `unlock` `role`",
            inline=False
        )
        
        commands_embed.add_field(
            name="🎮 **Fun & Games (6 commands)**",
            value="`8ball` `roll` `flip` `hug` `kiss` `pat`",
            inline=False
        )
        
        commands_embed.add_field(
            name="⚙️ **Utility (6 commands)**",
            value="`help` `info` `ping` `embed` `setprefix` `welcome`",
            inline=False
        )
        
        commands_embed.set_footer(
            text="💡 Tip: Type /help to see detailed command descriptions!",
            icon_url=interaction.client.user.display_avatar.url
        )
        
        await interaction.response.send_message(embed=commands_embed, ephemeral=True)

class EventHandlers:
    def __init__(self, bot):
        self.bot = bot
    
    async def setup_events(self):
        @self.bot.event
        async def on_ready():
            print(f'{self.bot.user} has landed on Discord!')
            try:
                synced = await self.bot.tree.sync()
                print(f"Synced {len(synced)} command(s)")
            except Exception as e:
                print(f"Failed to sync commands: {e}")

        @self.bot.event
        async def on_member_join(member):
            """Welcome new members with a customizable embed"""
            guild_id = str(member.guild.id)
            
            # Get server-specific settings
            guild_settings = get_guild_settings(guild_id)
            
            # Find welcome channel - use custom setting if available, otherwise auto-detect
            welcome_channel = None
            if 'welcome_channel_id' in guild_settings:
                welcome_channel = member.guild.get_channel(guild_settings['welcome_channel_id'])
                if welcome_channel and not welcome_channel.permissions_for(member.guild.me).send_messages:
                    welcome_channel = None  # Can't send messages in configured channel
            
            # If no custom channel or it's invalid, use auto-detection
            if not welcome_channel:
                # Priority order: welcome > general > first available text channel
                for channel in member.guild.text_channels:
                    if channel.name.lower() in ['welcome', 'welcomes']:
                        welcome_channel = channel
                        break
                    elif channel.name.lower() in ['general', 'main', 'chat']:
                        welcome_channel = channel
                        break
                
                # If no specific channel found, use the first text channel the bot can send to
                if not welcome_channel:
                    for channel in member.guild.text_channels:

                        if channel.permissions_for(member.guild.me).send_messages:
                            welcome_channel = channel
                            break
            
            if not welcome_channel:
                return  # No suitable channel found
            
            # Create welcome embed using custom or default settings
            if 'custom_embed' in guild_settings:
                # Use custom embed settings
                custom = guild_settings['custom_embed']
                welcome_embed = discord.Embed(
                    title=self.process_welcome_placeholders(custom.get('title', f"🎉 Welcome to {member.guild.name}!"), member),
                    description=self.process_welcome_placeholders(custom.get('description', f"Welcome to our community!"), member),
                    color=custom.get('color', 0x00ff9f)
                )
                
                # Add custom fields if they exist
                for field in custom.get('fields', []):
                    welcome_embed.add_field(
                        name=self.process_welcome_placeholders(field['name'], member),
                        value=self.process_welcome_placeholders(field['value'], member),
                        inline=field.get('inline', True)
                    )
            else:
                # Use default enhanced welcome embed
                welcome_embed = discord.Embed(
                    title=f"🎊 Welcome to {member.guild.name}! 🎊",
                    description=f"✨ **Hey there, amazing soul!** ✨\n\n🌈 We're absolutely **thrilled** to have you join our incredible community! 💫\n\n🚀 Get ready for an **epic adventure** filled with fun, friendship, and fantastic memories! 🎯",
                    color=0x7289da  # Discord blurple color
                )
            
            # Only add default fields if not using custom embed
            if 'custom_embed' not in guild_settings:
                # Add member info with enhanced styling  
                from datetime import datetime
                join_time = member.joined_at if member.joined_at else datetime.utcnow()
                account_age = (join_time.replace(tzinfo=None) - member.created_at.replace(tzinfo=None)).days
                welcome_embed.add_field(
                    name="👤 About You ✨",
                    value=f"🏷️ **Name:** {member.display_name}",
                    inline=True
                )
                
                # Add enhanced server stats
                welcome_embed.add_field(
                    name="📊 Community Stats 🏆",
                    value=f"👥 **Total Members:** {member.guild.member_count:,}\n🏅 **You're Member:** #{member.guild.member_count}",
                    inline=True
                )
                
                # Add welcome message with emojis
                welcome_embed.add_field(
                    name="🎯 What's Next? 🌟",
                    value="📋 Check out our server rules and guidelines\n💬 Introduce yourself to our amazing community\n🔍 Explore all the awesome channels we have\n🎮 Jump into conversations and activities\n🤝 Make new friends and have a blast!\n💎 Most importantly, **enjoy your stay!**",
                    inline=False
                )
            
            # Set avatar, footer, and timestamp only if not using custom embed with these settings
            if 'custom_embed' not in guild_settings:
                # Set member avatar as thumbnail
                if member.avatar:
                    welcome_embed.set_thumbnail(url=member.avatar.url)
                else:
                    welcome_embed.set_thumbnail(url=member.default_avatar.url)
                
                # Add welcome image as main image if available, otherwise use server banner
                if WELCOME_IMAGE_URL:
                    welcome_embed.set_image(url=WELCOME_IMAGE_URL)
                elif member.guild.banner:
                    welcome_embed.set_image(url=member.guild.banner.url)
                
                # Enhanced footer with timestamp
                current_time = discord.utils.utcnow()
                if member.guild.icon:
                    welcome_embed.set_footer(
                        text=f"🎊 Joined {member.guild.name} • {current_time.strftime('%B %d, %Y at %I:%M %p')} 🎊",
                        icon_url=member.guild.icon.url
                    )
                else:
                    welcome_embed.set_footer(text=f"🎊 Joined {member.guild.name} • {current_time.strftime('%B %d, %Y at %I:%M %p')} 🎊")
                
                # Set timestamp
                welcome_embed.timestamp = current_time
            else:
                # For custom embeds, apply custom settings
                custom = guild_settings['custom_embed']
                if custom.get('thumbnail'):
                    welcome_embed.set_thumbnail(url=self.process_welcome_placeholders(custom['thumbnail'], member))
                elif custom.get('thumbnail') is None:  # Default to user avatar if not explicitly disabled
                    if member.avatar:
                        welcome_embed.set_thumbnail(url=member.avatar.url)
                    else:
                        welcome_embed.set_thumbnail(url=member.default_avatar.url)
                
                if custom.get('image'):
                    welcome_embed.set_image(url=self.process_welcome_placeholders(custom['image'], member))
                elif WELCOME_IMAGE_URL:
                    welcome_embed.set_image(url=WELCOME_IMAGE_URL)
                
                if custom.get('footer'):
                    welcome_embed.set_footer(text=self.process_welcome_placeholders(custom['footer'], member))
                
                if custom.get('timestamp', True):  # Default to True if not specified
                    welcome_embed.timestamp = discord.utils.utcnow()
            
            try:
                # Send the welcome message with user ping outside embed
                welcome_msg = await welcome_channel.send(content=f"🎊 Welcome {member.mention}! 🎊", embed=welcome_embed)
                
                # Add welcome reactions
                welcome_reactions = ["🎊", "✨", "💫", "🌟", "🚀", "💎"]
                for reaction in welcome_reactions:
                    try:
                        await welcome_msg.add_reaction(reaction)
                    except:
                        pass  # Ignore reaction errors
                        
            except discord.Forbidden:
                print(f"Failed to send welcome message in {welcome_channel.name} - no permission")
            except Exception as e:
                print(f"Error sending welcome message: {e}")

        @self.bot.event
        async def on_guild_join(guild):
            """Send welcome messages when Aurora bot is added to a new server"""
            print(f"Aurora bot joined new server: {guild.name} (ID: {guild.id})")
            
            # Create DM embed for guild owner
            dm_embed = discord.Embed(
                title="🎉 Thank You for Adding Aurora Bot! 🎉",
                description=f"✨ **Hello {guild.owner.display_name}!**\n\nThank you so much for adding **Aurora Bot** to **{guild.name}**! 🚀\n\nAurora is ready to bring music, fun games, economy features, and much more to your server!",
                color=0x7289da
            )
            
            dm_embed.add_field(
                name="🎵 **What Aurora Can Do**",
                value="🎶 **Music Streaming** from YouTube\n💰 **Economy System** with coins & jobs\n📈 **Leveling System** with XP rewards\n🛡️ **Moderation Tools** for server management\n🎮 **Fun Games** like coinflip & slots\n⚡ **Custom Prefixes** & hybrid commands",
                inline=False
            )
            
            dm_embed.add_field(
                name="🚀 **Quick Start Guide**",
                value="• Use `/help` to see all 59 commands\n• Use `/info` to see bot statistics\n• Use `/setprefix` to customize your prefix\n• Use `/play <song>` to start music\n• Use `/daily` to start earning coins!",
                inline=False
            )
            
            dm_embed.add_field(
                name="💡 **Pro Tips**",
                value=f"🔄 **Hybrid Commands:** Both `/command` and `!command` work\n⚙️ **Permissions:** Make sure Aurora has proper permissions\n🎯 **Support:** Use `/info` for invite & support links",
                inline=False
            )
            
            dm_embed.set_thumbnail(url=self.bot.user.display_avatar.url)
            dm_embed.set_footer(
                text="Aurora Bot • Making Discord servers awesome since 2025! 💙",
                icon_url=self.bot.user.display_avatar.url
            )
            dm_embed.timestamp = discord.utils.utcnow()
            
            # Try to send DM to guild owner
            try:
                await guild.owner.send(embed=dm_embed)
                print(f"✅ DM sent to {guild.owner.display_name} for server {guild.name}")
            except discord.Forbidden:
                print(f"❌ Could not send DM to {guild.owner.display_name} (DMs disabled)")
            except Exception as e:
                print(f"❌ Error sending DM to guild owner: {e}")
            
            # Find a channel to send server welcome message
            welcome_channel = None
            
            # Priority order: general > welcome > first available text channel
            for channel in guild.text_channels:
                if channel.name.lower() in ['general', 'main', 'chat']:
                    if channel.permissions_for(guild.me).send_messages:
                        welcome_channel = channel
                        break
                elif channel.name.lower() in ['welcome', 'welcomes']:
                    if channel.permissions_for(guild.me).send_messages:
                        welcome_channel = channel
                        break
            
            # If no specific channel found, use the first text channel we can send to
            if not welcome_channel:
                for channel in guild.text_channels:
                    if channel.permissions_for(guild.me).send_messages:
                        welcome_channel = channel
                        break
            
            # Create AMAZING server introduction embed with interactive buttons
            if welcome_channel:
                # Enhanced server welcome embed with stunning design
                server_embed = discord.Embed(
                    title="✨🎊 AURORA BOT HAS ARRIVED! 🎊✨",
                    description=f"## 🚀 **Welcome to the Future, {guild.name}!**\n\n🌟 **I'm Aurora Bot** - your new **all-in-one server companion** packed with **59 powerful commands** to transform your Discord experience!\n\n🎯 **Ready to explore music, economy, games, and so much more?**",
                    color=0xff6b6b
                )
                
                # Feature showcase with stunning visuals
                server_embed.add_field(
                    name="🎵 **Premium Music Experience**",
                    value="🎧 **YouTube Music Streaming**\n🎚️ Advanced Queue System\n🔊 Volume & Quality Control\n🎼 Now Playing Display",
                    inline=True
                )
                
                server_embed.add_field(
                    name="💎 **Complete Economy System**",
                    value="💰 **Daily Rewards & Streaks**\n🏢 6 Different Job Types\n🎰 Casino Games & Gambling\n🛒 Custom Shop & Inventory",
                    inline=True
                )
                
                server_embed.add_field(
                    name="📈 **Advanced Leveling**",
                    value="⚡ **XP & Level System**\n🏆 Custom Multipliers\n📊 Detailed Leaderboards\n🎁 Level-up Rewards",
                    inline=True
                )
                
                server_embed.add_field(
                    name="🛡️ **Powerful Moderation**",
                    value="⚔️ **Advanced Mod Tools**\n🚫 Ban/Kick/Mute System\n⚠️ Warning Management\n🔒 Channel Controls",
                    inline=True
                )
                
                server_embed.add_field(
                    name="🎮 **Interactive Entertainment**",
                    value="🎲 **Fun Mini Games**\n🤗 Social Commands\n🎰 Gambling Features\n🎉 Server Activities",
                    inline=True
                )
                
                server_embed.add_field(
                    name="⚙️ **Smart Customization**",
                    value="🔧 **Custom Prefixes**\n🎨 Embed Builder\n💬 Welcome Messages\n📋 Help System",
                    inline=True
                )
                
                # Call to action with amazing design
                server_embed.add_field(
                    name="🚀 **Ready to Get Started?**",
                    value="🔸 **Click the buttons below** to explore each feature!\n🔸 **Type `/help`** to see all 59 commands\n🔸 **Both `/command` and `!command` work perfectly!**\n🔸 **Join a voice channel and try `/play [song]`**",
                    inline=False
                )
                
                # Set beautiful visuals
                server_embed.set_author(
                    name=f"Aurora Bot • Now Serving {guild.member_count:,} Members",
                    icon_url=self.bot.user.display_avatar.url
                )
                server_embed.set_thumbnail(url=self.bot.user.display_avatar.url)
                
                # Add server banner if available
                if guild.banner:
                    server_embed.set_image(url=guild.banner.url)
                
                server_embed.set_footer(
                    text="🎊 Welcome to the Aurora experience! • Click buttons below to explore features",
                    icon_url=guild.icon.url if guild.icon else self.bot.user.display_avatar.url
                )
                server_embed.timestamp = discord.utils.utcnow()
                
                # Create the interactive view with buttons
                view = ServerWelcomeView(guild)
                
                try:
                    # Send the AMAZING enhanced server welcome message with interactive buttons
                    welcome_msg = await welcome_channel.send(
                        content="🌟 **Everyone say hello to Aurora Bot!** 🌟", 
                        embed=server_embed, 
                        view=view
                    )
                    
                    # Add stunning welcome reactions
                    welcome_reactions = ["🎊", "✨", "🚀", "🎵", "💎", "🔥", "⚡", "🌟"]
                    for reaction in welcome_reactions:
                        try:
                            await welcome_msg.add_reaction(reaction)
                        except:
                            pass
                    
                    print(f"✅ Enhanced server welcome message sent to #{welcome_channel.name} in {guild.name}")
                    
                except discord.Forbidden:
                    print(f"❌ Could not send welcome message in #{welcome_channel.name} - no permission")
                except Exception as e:
                    print(f"❌ Error sending server welcome message: {e}")
            else:
                print(f"❌ No suitable channel found in {guild.name} to send welcome message")

        @self.bot.event
        async def on_command_error(ctx, error):
            if isinstance(error, commands.CommandNotFound):
                return
            print(f"An error occurred: {error}")

        @self.bot.event
        async def on_application_command_error(interaction, error):
            if not interaction.response.is_done():
                await interaction.response.send_message(f"An error occurred: {str(error)}", ephemeral=True)
            print(f"Slash command error: {error}")
    
    def process_welcome_placeholders(self, text, member):
        """Process welcome message placeholders"""
        if not text:
            return text
        
        # User placeholders
        text = text.replace("{user_name}", member.display_name)
        text = text.replace("{user_mention}", member.mention)
        text = text.replace("{user_avatar}", member.avatar.url if member.avatar else member.default_avatar.url)
        text = text.replace("{user_id}", str(member.id))
        
        # Server placeholders
        if member.guild:
            text = text.replace("{server_name}", member.guild.name)
            text = text.replace("{server_icon}", member.guild.icon.url if member.guild.icon else "")
            text = text.replace("{server_member_count}", str(member.guild.member_count))
            text = text.replace("{server_id}", str(member.guild.id))
        
        # Date placeholders
        from datetime import datetime
        now = datetime.now()
        text = text.replace("{date}", now.strftime("%B %d, %Y"))
        text = text.replace("{time}", now.strftime("%I:%M %p"))
        
        return text