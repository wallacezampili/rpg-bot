from discord.ui import Select, View
import discord
from discord import SelectOption
from Modals.roll_creation import RollCreationModal



class AttributeSelect(Select):
    def __init__(self):
        options_attributes = [
            SelectOption(label="Força", value="strength", emoji="💪"),
            SelectOption(label="Destreza", value="dexterity", emoji="🏹"),
            SelectOption(label="Constituição", value="constitution", emoji="❤️"),
            SelectOption(label="Inteligência", value="intelligence", emoji="🧠"),
            SelectOption(label="Sabedoria", value="wisdom", emoji="🦉"),
            SelectOption(label="Carisma", value="charisma", emoji="🎭"),
        ]

        super().__init__(options=options_attributes, placeholder="Qual atributo essa rolagem usa ? 🤔")
    
    async def callback(self, interaction:discord.Interaction):
        global prof_select_check
        global attr_select_check
        global attr_select_value
        global prof_select_value
        
        attr_select_check = 1
        attr_select_value = self.values[0]

        if prof_select_check and attr_select_check:
            await interaction.response.send_modal(RollCreationModal(proficient=prof_select_value, attribute=attr_select_value))
        else:
            await interaction.response.defer()


class ProficiencySelect(Select):
    def __init__(self):
        
        options_proficiency = [
            SelectOption(label="Sem proeficiência", value="0", emoji="🤪"),
            SelectOption(label="Proeficiente", value="1", emoji="😎"),
        ]
        
        super().__init__(options=options_proficiency, placeholder="Seu personagem é proeficiente nessa rolagem ? 🤺")

    async def callback(self, interaction:discord.Interaction):
        global prof_select_check
        global attr_select_check 
        global attr_select_value
        global prof_select_value
        
        prof_select_check = 1
        prof_select_value = self.values[0]
        
        if prof_select_check and attr_select_check:
            await interaction.response.send_modal(RollCreationModal(proficient=prof_select_value, attribute=attr_select_value))
        else:
            await interaction.response.defer()

        
        return
    
class RollCreationView(View):

    def __init__(self):
        global prof_select_check
        global attr_select_check
        global attr_select_value
        global prof_select_value
        
        prof_select_check = 0
        attr_select_check = 0
        
        attr_select_value = None
        prof_select_value = None
        
        super().__init__()
        self.add_item(AttributeSelect())
        self.add_item(ProficiencySelect())
    
    


