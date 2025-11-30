import discord
from discord.ui import View, Button, Select
from Character import Character
from SelectedCharacters import CharacterSelector

# class CharacterSelectionView(View):
#     def __init__(self, characters):
#         super().__init__()
#         for character in characters:
            
#             class select_button(Button):
#                 def __init__(self):
#                     super().__init__(style=discord.ButtonStyle.red, label=character.name)
#                 async def callback(self, interaction:discord.Interaction):
#                     CharacterSelector.selectCharacter(interaction.user.id, character)
#                     await interaction.response.send_message(f"Personagem {character.name} foi selecionado!")
            
            
#             self.add_item(select_button())

class CharacterSelect(Select):
    def __init__(self, characters):
        self.characters = characters
        character_options = []
        for i in range(len(characters)):
            option = discord.SelectOption(label=characters[i].name, value=i)
            character_options.append(option)
        
        super().__init__(options=character_options)
        
            
    async def callback(self, interaction:discord.Interaction):
        await interaction.response.defer()
        
        character = self.characters[int(self.values[0])]
        CharacterSelector.selectCharacter(interaction.user.id, character)
        
        embed = discord.Embed(
            title=f"Personagem {character.name} foi selecionado!",
            color=discord.Color.dark_blue()
        )
        
        if image:= character.image:
            embed.set_thumbnail(url=image)
        else:
            embed.set_thumbnail(url=interaction.user.avatar.url)
       
        
        
        return await interaction.followup.send(embed=embed)      
        
class CharacterSelectionView(View):
    def __init__(self, characters):
        super().__init__()
        self.add_item(CharacterSelect(characters=characters))    
