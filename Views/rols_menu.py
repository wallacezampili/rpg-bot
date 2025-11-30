import discord
from discord.ui import View, button, Button
from Views.roll_creation_view import RollCreationView
from Views.roll_view import RollView
from Character import Character

class RollOptionsView(View):
    @button(label="Rolar dados", style=discord.ButtonStyle.primary)
    async def select_callback(self, interaction: discord.Interaction, button: Button):
        if len(self.character.rolls) == 0:
            return await interaction.response.send_message(f"{self.character.name} ainda não possuí rolagens registradas. Use o comando `/rolagem` e selecione a opção no menu para cria uma!")
        await interaction.response.send_message(view=RollView(character=self.character))
    
    @button(label="Criar Rolagem", style=discord.ButtonStyle.green)
    async def create_callback(self, interaction: discord.Interaction, button: Button):
        await interaction.response.send_message(view=RollCreationView())
        
    def __init__(self, character:Character):
        self.character = character
        super().__init__()
        