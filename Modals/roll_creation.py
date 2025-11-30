from discord.ui import Modal, TextInput
from Attack import Attack
import discord
from SelectedCharacters import CharacterSelector
class RollCreationModal(Modal):
    name = TextInput(label="Nome da rolagem")
    value = TextInput(label="Valor da rolagem (ex: 1d4)")
    media = TextInput(label="URL da Foto/Gif da rolagem", required=False)
    def __init__(self, proficient:str, attribute:str):
        self.proficient = bool(proficient)
        self.attribute = attribute
        
        super().__init__(title="O que você sabr fazer ? 🗡️")

    async def on_submit(self, interaction: discord.Interaction):
        roll = Attack(name=self.name.value, value=self.value.value, proficient=self.proficient, attribute=self.attribute, media=self.media.value)
        character = CharacterSelector.getSelectedCharacter(interaction.user.id)
        
        character.addRoll(roll)
        
        await interaction.response.send_message(roll.__str__())
