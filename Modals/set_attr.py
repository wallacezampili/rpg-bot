from discord.ui import TextInput, Modal, View
import discord
import Views.attrselect_view as AttrView
from Character import Character

class AttributeModalPart2(Modal):
    ## ATRIBUTOS
    intelligence = TextInput(label="Inteligência", style=discord.TextStyle.short, min_length=1, max_length=2)
    wisdom = TextInput(label="Sabedoria", style=discord.TextStyle.short, min_length=1, max_length=2)
    charisma = TextInput(label="Carisma", style=discord.TextStyle.short, min_length=1, max_length=2)
    
    ## INICIALIZA SETANDO O PERSONAGEM 
    def __init__(self, character:Character):
        self.character = character
        super().__init__(title="Mostre sua força")
    
    
    async def on_submit(self, interaction: discord.Interaction):
        ## Setar os atributos pelos quais esse modal é responsável
        if not (self.intelligence.value.isdigit() and self.wisdom.value.isdigit() and self.charisma.value.isdigit()):
            return await interaction.response.send_message("☠️   Os atributos do personagem precisam ser um números!")
        
        self.character.setAttribute("intelligence", int(self.intelligence.value), save=0)
        self.character.setAttribute("wisdom", int(self.wisdom.value), save=0)
        self.character.setAttribute("charisma", int(self.charisma.value), save=1)
        await interaction.response.send_message(self.character.__str__())

class AttributeModal(Modal):
    ## ATRIBUTOS
    strength = TextInput(label="Força", style=discord.TextStyle.short, min_length=1, max_length=2)
    dexterity = TextInput(label="Destreza", style=discord.TextStyle.short, min_length=1, max_length=2)
    constitution = TextInput(label="Constituição", style=discord.TextStyle.short, min_length=1, max_length=2)
    
    ## INICIALIZA SETANDO O PERSONAGEM 
    def __init__(self, character:Character):
        self.character = character
        super().__init__(title="Mostre sua força")
        
    async def on_submit(self, interaction: discord.Interaction):
        ## Setar os atributos pelos quais esse modal é responsável
        if not (self.strength.value.isdigit() and self.dexterity.value.isdigit() and self.constitution.value.isdigit()):
            return await interaction.response.send_message("☠️   Os atributos do personagem precisam ser um números!")
        
        self.character.setAttribute("strength", int(self.strength.value), save=0)
        self.character.setAttribute("dexterity", int(self.dexterity.value), save=0)
        self.character.setAttribute("constitution", int(self.constitution.value), save=1)
        
        
        
        ## Cria a view que redireciona para a parte 2 da seleção de atributos
        attr_view = AttrView.SelectAttrView(modalSelector=1, character=self.character)


        emb = discord.Embed(title="Selecione o resto dos atributos", description="O discord tem uma limitação de apenas 5 caixas de texto por formulário, por isso há uma divisão em duas partes.")
        emb.set_thumbnail(url=interaction.user.avatar.url)
        
        ## Envia a view
        await interaction.response.send_message(embed=emb, view=attr_view)