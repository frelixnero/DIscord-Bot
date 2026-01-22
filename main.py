import discord
from discord.ext import commands
import os
import logging
from dotenv import load_dotenv

load_dotenv()
token = os.getenv('DISCORD_TOKEN')

handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')
# logging.basicConfig(level=logging.INFO, handlers=[handler])

# Intents
intents = discord.Intents.default()
intents.message_content = True
intents.members = True
bot = commands.Bot(command_prefix='!', intents=intents)

# role
gamerRole = "Gamer"

# on ready event
@bot.event
async def on_ready():
    print(f'Logged in as {bot.user}')
    
# new user join event
@bot.event
async def on_member_join(member):
    await member.send(f'Welcome to the server, {member.name}!')
    # channel = discord.utils.get(member.guild.text_channels, name='general')
    # if channel:
    #     await channel.send(f'Welcome to the server, {member.mention}!')


# simple message event
@bot.event
async def on_message(message):
    if message.author == bot.user:
        return
    await message.channel.send(f'You said: {message.content}')
    
    if 'hello bot' in message.content.lower():
        await message.channel.send('Hello! How can I assist you today?')
    if 'shit' in message.content.lower():
        await message.delete()
        await message.channel.send(f'Please watch your language @{message.author.mention}')
        
    await bot.process_commands(message)
    

# Command with "!"
@bot.command()
async def hello(ctx):
    await ctx.send(f'Hello {ctx.author.mention}! How can I assist you today?')
    
    
# Assign Roles
@bot.command()
async def assign(ctx):
    role = discord.utils.get(ctx.guild.roles, name=gamerRole)
    
    if role:
        await ctx.author.add_roles(role)
        await ctx.send(f"Role {role.name} assigned to {ctx.author.mention}")
    else :
        await ctx.send(f"Role {gamerRole} not found.")

# Disassign Roles
@bot.command()
async def disassign(ctx):
    role = discord.utils.get(ctx.guild.roles, name=gamerRole)
    
    if role:
        await ctx.author.remove_roles(role)
        await ctx.send(f"Role {role.name} removed from {ctx.author.mention}")
    else :
        await ctx.send(f"Role {gamerRole} not found.")
 
 
# Send DM
@bot.command()
async def dm(ctx, *, message: str):
    try:
        await ctx.author.send(message)
        await ctx.send(f'DM sent to {ctx.author.mention}!')
    except discord.Forbidden:
        await ctx.send(f'Sorry {ctx.author.mention}, I cannot send you a DM. Please check your privacy settings.')
        
# Reply Command
@bot.command()
async def reply(ctx):
    await ctx.reply(f'Hey {ctx.author.mention} this is a reply to your command!')
    

# POll Command
@bot.command()
async def poll(ctx, *, question: str):
    embed = discord.Embed(title="Poll", description=question, color=0x00ff00)
    poll_message = await ctx.send(embed=embed)
    await poll_message.add_reaction('👍')
    await poll_message.add_reaction('👎')
    
        
#  Role COmmand 
@bot.command()
@commands.has_role(gamerRole)
async def secretGamer(ctx):
    await ctx.send(f'This is a secret message for {gamerRole} members only, {ctx.author.mention}!')
    
@secretGamer.error
async def secretGamer_error(ctx, error):
    if isinstance(error, commands.MissingRole):
        await ctx.send(f'Sorry {ctx.author.mention}, you do not have the required role to access this command.')
    else:
        raise error
    
bot.run(token, log_handler=handler, log_level=logging.DEBUG)