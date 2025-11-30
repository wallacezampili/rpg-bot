from typing import Final
import os
from dotenv import load_dotenv
from discord import Intents, Member, Color, Embed, ButtonStyle, Interaction
from discord.ext import commands

from discord.ui import Button, View, button, Modal
## LOAD TOKEN FROM .ENV

load_dotenv()
TOKEN = os.getenv("discord_token")

## SETUP INTENTS AND CLIENT
intents = Intents.default()
intents.message_content = True
intents.members = True
bot = commands.Bot(command_prefix="/", intents=intents)
## EVENTOS
@bot.event
async def on_ready():
    print(f"Bot conectado, Olá eu sou {bot.user}")
@bot.command(name="ping")
async def ping(ctx:commands.Context):
    await ctx.send(f"PONG! LATÊNCIA: {round(bot.latency * 1000)}ms")
  
@bot.event
async def on_member_join(member: Member):
    guild = member.guild
    print(f"Viado chamado {member.nick} entrou")
    if guild.system_channel:
        response = Embed(
            title="Bem vindo ao inferno!",
            description=f"Olá {member.mention}, bem-vindo ao **{guild.name}**!",
            color= Color.red()
        )

        response.set_thumbnail(url=member.avatar.url if member.avatar else bot.user.avatar.url)
        response.set_footer(text="🤡🤡🤡")
        response.set_image(url="https://media.tenor.com/5JzLKL2WH3IAAAAM/devil.gif")
        await guild.system_channel.send(embed=response)

@bot.command(name="bemvindo")
async def bemvindo(ctx: commands.Context):
    member = ctx.author
    guild = ctx.guild
    
    response = Embed(
            title="Bem vindo ao inferno!",
            description=f"Olá {member.mention}, bem-vindo ao **{guild.name}**!",
            color= Color.red()
        )

    response.set_thumbnail(url=member.avatar.url if member.avatar else bot.user.avatar.url)
    response.set_footer(text="🤡🤡🤡")
    response.set_image(url="https://media.tenor.com/5JzLKL2WH3IAAAAM/devil.gif")
    
    
    ##CUSTOM BTN - SUPER ULTRA IMPORTANT
    
    class customView(View):
        @button(label="CLIQUE PARA SOFRER", style=ButtonStyle.red)
        async def click_callback(self, interaction: Interaction, button: Button):
            
            r = Embed(
                title="VOCÊ OUSA ME DESAFIAR??????????????",
                color= Color.red(),
                description="Seu destino foi selado!"
            )
            
            r.set_image(url="https://pa1.aminoapps.com/6803/920dc61f0ffc024363f64cefebe34b1b15c99f1a_00.gif")
            
            await interaction.response.send_message(embed=r, view=customView2())
        
        @button(label="CLIQUE PARA SUMIR", style=ButtonStyle.danger)         
        async def click_callback(self, interaction: Interaction, button: Button):
        
            r = Embed(
                title="VOCÊ OUSA ME DESAFIAR??????????????",
                color= Color.red(),
                description="Seu destino foi selado!"
            )
            
            r.set_image(url="https://pa1.aminoapps.com/6803/920dc61f0ffc024363f64cefebe34b1b15c99f1a_00.gif")
                
            await interaction.response.send_message(embed=r, view=customView2())
            
    class customView2(View):
        @button(label="GALACTIC COCK", style=ButtonStyle.red)
        async def click_callback(self, interaction: Interaction, button: Button):
            
            r = Embed(
                title="EU SEREI O ARAUTO DO CAOS",
                color= Color.red(),
                description="MORRA!"
            )
            
            r.set_image(url="https://i.makeagif.com/media/6-18-2015/wq-B8m.gif")
            
            await interaction.response.send_message(embed=r)
                    
    view = customView()
 
    await ctx.send(embed=response, view=view)


@bot.command(name="teste")
async def teste(ctx: commands.Context):
     
     class customView(View):
        @button(label="Teste", style=ButtonStyle.primary, emoji="☠️")
        async def click(self, interaction: Interaction, button: Button):
            ember = Embed(
                title="Você apredeu essa praga, não esqueça!",
                color=Color.teal(),
            )
            
            ember.set_thumbnail(url=interaction.user.avatar.url)

            await interaction.response.send_message(embed=ember)
     
     view = customView()
     await ctx.send(view=view, embed=Embed(title="Lembrando de fazer uma revisão, testa essa praga!", color=Color.blue()))

@bot.command(name="modal", description="TESTE DE MODAL")
async def modal(ctx:commands.Context):
    class customModal(Modal):
        name = InputText(label="Nome", placeholder="BLIP BLOP")
        name2 = InputText(label="Nome2", placeholder="BLIP BLOP BLUP")
        
        async def on_submit(self, interaction:Interaction):
            await interaction.response.send_message(f"FUNCIONA, EU SOU {self.name.value}")
        
        async def on_error(self, interaction, error):
            await interaction.response.send_message(f"ERRO CRÌTICO, PROGRAMA BOSTA MANÉ")

    ctx.send(customModal())
    
def main():
    bot.run(token=TOKEN)
    
    
if __name__ == "__main__":
    main()

