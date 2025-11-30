import sys
import os
from discord import Intents, Interaction, Object
from dotenv import load_dotenv
from discord.ext import commands
import discord
from Character import Character
from Check import Check
from SelectedCharacters import CharacterSelector
from Views.roll_creation_view import RollCreationView

import commands.interactions as Interactions
import commands.shortcuts as Shortcuts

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
    guild = Object(id="1322306895352168449")
    #await bot.tree.sync(guild=guild)
    print(f"{bot.user.name} está pronto para caçar monstros!!")

@bot.command()
@commands.guild_only()
@commands.is_owner()
async def sync(ctx: commands.Context):

    synced = await ctx.bot.tree.sync()
    await ctx.send(
            f"Synced {len(synced)} commands {'globally'}"
        )
    return


@bot.tree.command(name="help", description="Descreve os comandos do bot")
async def help(interaction:Interaction):
    await interaction.response.send_message("`/intro`: Introduz o RPGTools\n`/help` : Exibe esta tela\n`/menu`: Exibe um menu para criação e seleção de personagens\n`/rolagem`: Exibe um menu para criação de rolagens e jogadas de dado, é necessário ter um personagem selecionado\n`/testes`: Exibe uma seleção para rolar testes de habilidade, é necessário ter um personagem selecionado")


@bot.tree.command(name="intro", description="Introduz o RPGToolbox")
async def intro(interaction:Interaction):
   await Interactions.introduze(interaction, bot)
    

@bot.tree.command(name="menu", description="Mostra o menu de seleção e criação de personagens")
async def menu(interaction: Interaction):
    await Interactions.menu(interaction, bot)

@bot.tree.command(name="rolagem", description="Exibe um menu com as rolagens do personagem, deve haver um personagem selecionado.")
async def menu(interaction: Interaction):
    await Interactions.rollMenu(interaction=interaction, bot=bot)
    
@bot.tree.command(name="testes", description="Exibe uma tela de rolagem para testes de habilidade, deve haver um personagem selecionado.")
async def menu(interaction: Interaction):
    await Interactions.checkMenu(interaction=interaction, bot=bot)

@bot.tree.command(name="resetaratributos", description="Reseta os atributos de um personagem selecionado.")
async def resetAttributes(interaction:Interaction):
    await Interactions.resetAttributes(interaction=interaction, bot=bot)


@bot.tree.command(name="proficiencia", description="Adiciona uma proeficiência ao personagem selecionado.")
async def adicionarproficiencia(interaction:Interaction):
    await Interactions.addProficiency(interaction=interaction, bot=bot)
    
    
@bot.tree.command(name="expertise", description="Adiciona uma expertise ao personagem selecionado.")
async def resetAttributes(interaction:Interaction):
    await Interactions.addExpertise(interaction=interaction, bot=bot)


@bot.tree.command(name="deletarpersonagem", description="Deleta o personagem selecionado.")
async def deletarPersonagem(interaction: Interaction):
    await Interactions.deletarPersonagem(interaction=interaction, bot=bot)



#####################

#   SHORTCUTS

#####################


@bot.tree.command(name="criarrolagem", description="Vai direto para a criação de rolagens.")
async def menu(interaction: Interaction):
    await Shortcuts.addRollMenu(interaction=interaction)
    
@bot.tree.command(name="rolar", description="Vai direto para rolagem de dados.")
async def menu(interaction: Interaction):
    await Shortcuts.rollMenu(interaction=interaction)

@bot.tree.command(name="crirpersonagem", description="Vai direto para o menu de criação de personagem.")
async def resetAttributes(interaction:Interaction):
    await Shortcuts.createCharacterMenu(interaction)


@bot.tree.command(name="selecionarpersonagem", description="Seleciona um personagem.")
async def resetAttributes(interaction:Interaction):
    await Shortcuts.selectCharacterMenu(interaction)


def main():
    bot.run(token=TOKEN)

if __name__ == "__main__":
    Character.loadCharacters()
    Check.loadChecks()
    main()