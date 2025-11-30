import discord
from discord.ext import commands

from SelectedCharacters import CharacterSelector

from Views.menu import Menu
from Views.rols_menu import RollOptionsView
from Views.check_menu import CheckMenu
from Views.attrselect_view import SelectAttrView
from Views.proficiency_menu import ProficiencyView
from Views.expertise_menu import ExpertiseView
from Views.confirm_view import ConfirmView
from Character import Character

from random import choice


async def introduze(interaction: discord.Interaction, bot: commands.Bot):

    introduction = discord.Embed(
        title=f"Olá, eu sou {bot.user.name}",
        description=f"**{bot.user.name}** chegou para ajudar em seus problemas com **Dragões e Masmorras**!",
        color=discord.Color.dark_red(),
    )

    introduction.set_thumbnail(url=bot.user.avatar.url)
    introduction.set_image(
        url="https://media.tenor.com/a665URl98JoAAAAi/monster-hunter-rathalos.gif"
    )
    introduction.set_footer(text="Criado por TheLastKilled")

    return await interaction.response.send_message(embed=introduction)


async def menu(interaction: discord.Interaction, bot: commands.Bot):

    menu_view = Menu()
    menu_embed = discord.Embed(
        title="Crie e selecione seus personagens para começar a caçar tesouros!!",
        description="Com os personagens, é possível criar rolagens customizadas e rolar testes para ajudar nas suas aventuras de RPG!!",
        color=discord.Color.dark_red(),
    )

    menu_embed.set_thumbnail(url=bot.user.avatar.url)

    await interaction.response.send_message(view=menu_view, embed=menu_embed)


async def rollMenu(interaction: discord.Interaction, bot: commands.Bot):
    selected_character = CharacterSelector.getSelectedCharacter(interaction.user.id)

    if not selected_character:
        return await interaction.response.send_message(
            "☠️   Nenhum personagem selecionado, use o comando **menu** para selecionar um personagem!"
        )

    embed = discord.Embed(
        title=f"{selected_character.name} está pronto para rolar alguns dados!! 🎲",
        description="Role seus ataques ou adcione novas rolagens a seus personagens.",
        color=discord.Color.teal(),
    )

    await interaction.response.send_message(
        embed=embed, view=RollOptionsView(character=selected_character)
    )


async def checkMenu(interaction: discord.Interaction, bot: commands.Bot):
    selected_character = CharacterSelector.getSelectedCharacter(interaction.user.id)

    if not selected_character:
        return await interaction.response.send_message(
            "☠️   Nenhum personagem selecionado, use o comando **menu** para selecionar um personagem!"
        )

    embed = discord.Embed(
        title=f"{selected_character.name} está pronto para user suas habilidades!! 📖",
        description="Selecione o teste de habilidade que deseja rolar!",
        color=discord.Color.purple(),
    )

    return await interaction.response.send_message(
        embed=embed, view=CheckMenu(character=selected_character)
    )


async def resetAttributes(interaction: discord.Interaction, bot: commands.Bot):
    selected_character = CharacterSelector.getSelectedCharacter(interaction.user.id)

    if not selected_character:
        return await interaction.response.send_message(
            "☠️   Nenhum personagem selecionado, use o comando **menu** para selecionar um personagem!"
        )

    return await interaction.response.send_message(
        view=SelectAttrView(character=selected_character)
    )


async def addProficiency(interaction: discord.Interaction, bot: commands.Bot):
    selected_character = CharacterSelector.getSelectedCharacter(interaction.user.id)

    if not selected_character:
        return await interaction.response.send_message(
            "☠️   Nenhum personagem selecionado, use o comando **menu** para selecionar um personagem!"
        )

    return await interaction.response.send_message(
        view=ProficiencyView(character=selected_character)
    )


async def addExpertise(interaction: discord.Interaction, bot: commands.Bot):
    selected_character = CharacterSelector.getSelectedCharacter(interaction.user.id)

    if not selected_character:
        return await interaction.response.send_message(
            "☠️   Nenhum personagem selecionado, use o comando **menu** para selecionar um personagem!"
        )

    return await interaction.response.send_message(
        view=ExpertiseView(character=selected_character)
    )


async def deletarPersonagem(interaction: discord.Interaction, bot: commands.bot):
    selected_character = CharacterSelector.getSelectedCharacter(interaction.user.id)

    if not selected_character:
        return await interaction.response.send_message(
            "☠️   Nenhum personagem selecionado, use o comando **menu** para selecionar um personagem!"
        )

    
    cancel_text = f"O personagem {selected_character.name} passa bem 😮‍💨"

    confirm_embed = discord.Embed(
        title=f"Tem certeza de que quer deletar {selected_character.name} ? Ele deixará a party 😢",
        color=discord.Color.dark_grey(),
    )

    async def deleteCharacter(interaction: discord.Interaction):
        image = selected_character.image
        
        response = Character.deleteCharacter(
            name=selected_character.name, owner=interaction.user.id
        )

        if response:
            
            death_cause = choice(
                [
                    "foi atacado por uma Aranha gigante 🕷️🕸️",
                    "foi atacado por Dragão Vermelho 🐲",
                    "caiu em uma armadilha explosiva 🧨",
                    "perdeu o cérebro para um Devorador de mentes 🧠",
                    "foi levado embora por um grifo 🦃",
                    "caiu de uma montanha 🏔️",
                    "decidiu beber veneno para fugir das pessoas desse servidor ☠️"
                ]
            )
            
            confirm_text = f"O personagem {selected_character.name} {death_cause}!"
            
            death_embed = discord.Embed(
                title=confirm_text,
                color= discord.Color.random(),
                description=f"{selected_character.name} {choice(["foi jogar no vasco! ", "virou camiseta de saudade"])}! 🪦"
            )
            
            if image:
                death_embed.set_thumbnail(url=image)
            else:
                death_embed.set_thumbnail(url=interaction.user.avatar.url)
            
            Character.saveCharacters()
            return await interaction.response.send_message(embed=death_embed)
            
            
        
        return await interaction.response.send_message(
            content=f"Nenhum personagem encontrado, a party não está em perigo! 😮‍💨"
        )

    return await interaction.response.send_message(
        view=ConfirmView(cancel_text=cancel_text, confirm_callback=deleteCharacter),
        embed=confirm_embed,
    )
