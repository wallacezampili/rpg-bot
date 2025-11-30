from discord.ui import Button, View, button
import Modals.character_creation as CharModal
from Views.character_selection import CharacterSelectionView
import discord
from Character import Character

class Menu(View):
    @button(label="Selecionar Personagem", style=discord.ButtonStyle.primary)
    async def select_char(self, interaction: discord.Interaction, button: Button):
        characters = Character.getCharByOwner(interaction.user.id)
        if len(characters) == 0:
            return await interaction.response.send_message("Nenhum personagem criado! Crie um para começar a explorar masmorras! 🪙")
        
        embed = discord.Embed(title="Escolha seu aventureiro 🧙‍♂️🗺️", description="Selecione o nome do seu personagem e comece a lutar com alguns dragões!! 🐉", color=discord.Color.dark_red())
        
        return await interaction.response.send_message(embed=embed, view=CharacterSelectionView(characters=characters))
        
    @button(label="Criar Personagem", style=discord.ButtonStyle.green)
    async def create_char(self, interaction: discord.Interaction, button: Button):
        await interaction.response.send_modal(CharModal.CharacterModal())
    