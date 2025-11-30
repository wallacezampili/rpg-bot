from discord.ui import View, button
import discord
from Character import Character

class DamageView(View):
    @button(label="Dano", style=discord.ButtonStyle.primary, emoji="🗡️")
    async def callback(self, interaction: discord.Interaction, button):
        atributos_dict = {
            "strength": "Força 💪✨",
            "dexterity": "Destreza 🏹💨",
            "constitution": "Constituição ❤️🛡️",
            "intelligence": "Inteligência 🧠📖",
            "wisdom": "Sabedoria 🦉🔮",
            "charisma": "Carisma 🎭💖",
        }
        
        rolls = self.results["rolls"]
        attribute = self.results["attribute"]
        attribute_bonus = self.results["attribute_bonus"]
        damage_total = self.results["damage_total"]
        
        dice_results = ""
        for r in range(len(rolls)):
            if r == len(rolls) - 1:
                dice_results += f"{str(rolls[r])}"
            else:
                dice_results += f"{str(rolls[r])} + "
        
        damage_embed = discord.Embed(
            title=f"{self.character.name} causou {damage_total} de dano! ⚔️",
            color=discord.Color.red(),
            description=f"**Cálculo de dano ⚔️**:  {dice_results} + {attribute_bonus} = {damage_total}"
        )      
        
        damage_embed.add_field(
            name="Bônus 🐲\n",
            value=f"**Bônus de {atributos_dict[attribute]}**:  {attribute_bonus}",
        )
        
        await interaction.response.send_message(embed=damage_embed)
        
        
    def __init__(self, results, character: Character):
        self.results = results
        self.character = character
        super().__init__()