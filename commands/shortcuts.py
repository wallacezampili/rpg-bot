import discord
from Views.character_selection import CharacterSelectionView
from Views.roll_creation_view import RollCreationView
from SelectedCharacters import CharacterSelector
from Views.rols_menu import RollView
from Character import Character
from Modals.character_creation import CharacterModal
async def selectCharacterMenu(interaction: discord.Interaction):
    characters = Character.getCharByOwner(interaction.user.id)
    await interaction.response.send_message(view=CharacterSelectionView(characters=characters))
    
async def createCharacterMenu(interaction: discord.Interaction):
   await interaction.response.send_modal(CharacterModal())

async def addRollMenu(interaction: discord.Interaction):
    selected_character = CharacterSelector.getSelectedCharacter(interaction.user.id)

    if not selected_character:
        return await interaction.response.send_message(
            "☠️   Nenhum personagem selecionado, use o comando **menu** para selecionar um personagem!"
        )
   
    await interaction.response.send_message(view=RollCreationView())
    
async def rollMenu(interaction: discord.Interaction):
    selected_character = CharacterSelector.getSelectedCharacter(interaction.user.id)

    if not selected_character:
        return await interaction.response.send_message(
            "☠️   Nenhum personagem selecionado, use o comando **menu** para selecionar um personagem!"
        )
   
    await interaction.response.send_message(view=RollView(character=selected_character))
    
    