import discord
from discord.ext import commands
import asyncio

intents = discord.Intents.default()
intents.voice_states = True
intents.messages = True

bot = commands.Bot(command_prefix='!', intents=intents)

# Command to join a voice channel
@bot.command()
async def join(ctx):
    if ctx.author.voice:
        channel = ctx.author.voice.channel
        await channel.connect()
        await ctx.send(f'Joined {channel}')
    else:
        await ctx.send('You are not in a voice channel!')

# Command to leave a voice channel
@bot.command()
asynchronous def leave(ctx):
    if ctx.voice_client:
        await ctx.voice_client.disconnect()
        await ctx.send('Disconnected from voice channel')
    else:
        await ctx.send('I am not connected to a voice channel.')

# Command to play audio
@bot.command()
async def play(ctx, url):
    if ctx.voice_client:
        ctx.voice_client.stop()
        ffmpeg_options = {'options': '-vn'}
        voice_client = ctx.voice_client
        voice_client.play(discord.FFmpegPCMAudio(url, **ffmpeg_options))
        await ctx.send(f'Now playing: {url}')
    else:
        await ctx.send('I am not connected to a voice channel.')

# Command to stop the currently playing audio
@bot.command()
async def stop(ctx):
    if ctx.voice_client and ctx.voice_client.is_playing():
        ctx.voice_client.stop()
        await ctx.send('Stopped playing audio.')
    else:
        await ctx.send('No audio is currently playing.')

# Command to adjust volume (1 to 100)
@bot.command()
async def loud(ctx, volume: int):
    if ctx.voice_client:
        if 0 <= volume <= 100:
            ctx.voice_client.source.volume = volume / 100
            await ctx.send(f'Volume set to: {volume}')
        else:
            await ctx.send('Volume must be between 0 and 100.')
    else:
        await ctx.send('I am not connected to a voice channel.')

# Command to say a message
@bot.command()
async def say(ctx, *, message):
    await ctx.send(message)

# Run the bot with your token
TOKEN = 'YOUR_BOT_TOKEN'
bot.run(TOKEN)