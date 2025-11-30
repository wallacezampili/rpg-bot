from discord.ui import Modal, TextInput
import Views.attrselect_view as AttrView
import discord
from Character import Character


class CharacterModal(Modal, title="Quem é você? 🃏"):
    name = TextInput(label="Nome")
    image = TextInput(label="URL da imagem do seu personagem", required=False)
    level = TextInput(label="Level",style=discord.TextStyle.short, min_length=1, max_length=2)
    
    async def on_submit(self, interaction:discord.Interaction):
               
        if(not str.isdigit(self.level.value)):
            return await interaction.response.send_message("☠️   O level do personagem precisa ser um número!")

        ## ID do usuário do discord para identificar o dono do personagem
        char_owner = interaction.user.id
        
        
        ## Cria um personagem
        new_char = Character(name=self.name.value, owner=char_owner, level=int(self.level.value), image=self.image.value)        
        
        ## Cria a View de seleção de atributos
        view = AttrView.SelectAttrView(character=new_char)
        
        ## Cria a embed
        response_embed = discord.Embed(title="Novo integrante na party criado!!", description=f"{self.name.value} chegou no level {self.level.value}!!", color=discord.Color.dark_teal())
      
        
        if image:= new_char.image:
            response_embed.set_thumbnail(url=image)
        else:
            response_embed.set_thumbnail(url=interaction.user.avatar.url)
        
        await interaction.response.send_message(embed=response_embed)
        await interaction.followup.send(embed=discord.Embed(title="Selecione os atributos dos seu personagem!"), view=view)
        
    
    