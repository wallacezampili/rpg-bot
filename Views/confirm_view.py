import discord
from discord.ui import View, button

class ConfirmView(View):
    
    
    @button(label="Confirmar", style=discord.ButtonStyle.green)
    async def confirm_callback(self, interaction: discord.Interaction, button):
        await self.function(interaction)
    
    
    @button(label="Cancelar", style=discord.ButtonStyle.red)
    async def cancel_callback(self, interaction: discord.Interaction, button):
        await interaction.response.send_message(content=self.cancel_text, ephemeral=True)
    
    def __init__(self, confirm_callback, cancel_text:str):
        
        self.cancel_text = cancel_text
        self.function = confirm_callback
        super().__init__()
    
    
  
    

    