import sys
import os
import discord 
from discord import Intents, Embed, Interaction
from discord import app_commands
from dotenv import load_dotenv
from discord.ext import commands
import discord.ui

##Load extensions
sys.path.insert(1, "./commands")


##SETUP ENV
load_dotenv()
TOKEN = os.getenv("discord_token")

##SRTUP INTENTS
intents = Intents.default()
intents.message_content = True
intents.members = True
bot = commands.Bot(command_prefix="?", intents=intents)

@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"{bot.user.name} está pronto para caçar monstros!!")

# @bot.command(name="intro")
# async def intro(ctx:commands.Context):
#    await interactions.introduze(ctx,bot)
    

@bot.tree.command()
async def ola(interaction):
    await interaction.response.send_message(f"Olá, {interaction.user.name}")

def main():
    bot.run(token=TOKEN)

if __name__ == "__main__":
    main()