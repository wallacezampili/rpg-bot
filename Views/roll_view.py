import discord
from discord.ui import View, Select, button
from Character import Character
from Views.damage_view import DamageView

class RollSelect(Select):
    
    def __init__(self, character: Character):
        self.character = character

        options = []
        for i in range(len(self.character.rolls)):
            option = discord.SelectOption(label=self.character.rolls[i].name, value=i)
            options.append(option)

        
        
        super().__init__(
            placeholder="Será que você vai tirar 20? 🎲",
            options=options,
            min_values=1,
            max_values=1,
        )

    async def callback(self, interaction):
        selected_roll = self.character.rolls[int(self.values[0])]
        results = self.character.roll(selected_roll.name)
        print(results)
        
        atributos_dict = {
            "strength": "Força 💪✨",
            "dexterity": "Destreza 🏹💨",
            "constitution": "Constituição ❤️🛡️",
            "intelligence": "Inteligência 🧠📖",
            "wisdom": "Sabedoria 🦉🔮",
            "charisma": "Carisma 🎭💖",
        }

        hit = results["hit"]
        rolls = results["rolls"]

        attribute = results["attribute"]
        proeficiency_bonus = results["proeficiency_bonus"]
        attribute_bonus = results["attribute_bonus"]

        hit_total = results["hit_total"]

        roll_embed = discord.Embed(
            title=f"{self.character.name} usou {self.character.rolls[int(self.values[0])].name}",
            description=f"**Acerto 🎯**:{hit} + {proeficiency_bonus if proeficiency_bonus > 0 else ""} + {attribute_bonus} = {hit_total}",
            color=discord.Color.teal()
        )

        roll_embed.add_field(
            name="Bônus 🐲\n",
            value=f"**Bônus de Proeficiência 🪶**:  {proeficiency_bonus}\n**Bônus de {atributos_dict[attribute]}**:  {attribute_bonus}",
        )

        
        if image:= self.character.image:
            roll_embed.set_thumbnail(url=image)
        else:
            roll_embed.set_thumbnail(url=interaction.user.avatar.url)
       
        
        if selected_roll.media:
            roll_embed.set_image(url=selected_roll.media)
        
        dice_results = ""
        for r in range(len(rolls)):
            if r == len(rolls) - 1:
                dice_results += f"{str(rolls[r])}"
            else:
                dice_results += f"{str(rolls[r])}, "

     

        await interaction.response.send_message(embed=roll_embed, view=DamageView(results=results, character=self.character))


class RollView(View):
    def __init__(self, character: Character):
        print(character)
        super().__init__()

        self.add_item(RollSelect(character=character))
