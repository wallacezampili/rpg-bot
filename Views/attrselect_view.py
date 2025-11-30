import discord
from discord.ui import View, button
from Character import Character
import Modals.set_attr as AttrModal

class SelectAttrView(View):
            ## Inicializa com o personagem que será criado e com a página atual do formulário que é dividido em 2
            def __init__(self, *, timeout = 180, character: Character, modalSelector=0):
                self.modalSelector = modalSelector
                self.character = character
                super().__init__(timeout=timeout)
           
            @button(label="Selecionar Atributos", style=discord.ButtonStyle.red)
            async def callback(self, interaction: discord.Interaction, button):
                if self.modalSelector == 0:
                    modal = AttrModal.AttributeModal(character=self.character)
                    await interaction.response.send_modal(modal)
                elif self.modalSelector == 1:
                    modal = AttrModal.AttributeModalPart2(character=self.character)
                    await interaction.response.send_modal(modal)
                
                