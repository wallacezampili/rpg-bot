import discord
from Character import Character
from discord.ui import View, Select
from Check import Check

testes_habilidade_dict = {
    "Acrobatics": "Acrobacia 🤸✨",
    "Animal Handling": "Adestrar Animais 🐴💛",
    "Arcana": "Arcanismo 🔮📖",
    "Athletics": "Atletismo 💪🏃",
    "Deception": "Enganação 🎭😏",
    "History": "História 📜🏰",
    "Insight": "Intuição 🧐💡",
    "Intimidation": "Intimidação 😈👀",
    "Investigation": "Investigação 🔍🕵️",
    "Medicine": "Medicina ⚕️🩺",
    "Nature": "Natureza 🌿🍃",
    "Perception": "Percepção 👀🔍",
    "Performance": "Atuação 🎭🎶",
    "Persuasion": "Persuasão 🗣️✨",
    "Religion": "Religião ⛪🙏",
    "Sleight of Hand": "Prestidigitação 🃏🖐️",
    "Stealth": "Furtividade 🥷🌑",
    "Survival": "Sobrevivência 🌲🏕️"
}



class CheckSelect(Select):
    def __init__(self, character:Character):
        self.character = character
        options = []
        for check in Check.checks:
            opt = discord.SelectOption(label=testes_habilidade_dict[check.name], value=check.name)
            options.append(opt)
        super().__init__(options=options, min_values=1, max_values=1)
    
    async def callback(self, interaction):
        results = self.character.rollCheck(self.values[0]) 

        atributos_dict = {
            "strength": "Força 💪✨",
            "dexterity": "Destreza 🏹💨",
            "constitution": "Constituição ❤️🛡️",
            "intelligence": "Inteligência 🧠📖",
            "wisdom": "Sabedoria 🦉🔮",
            "charisma": "Carisma 🎭💖",
        }

        rolls = results["rolls"]
        roll_total = results["roll_total"]
        

        attribute = results["attribute"]
        proeficiency_bonus = results["proeficiency_bonus"]
        expertise_bonus = results["expertise_bonus"]
        attribute_bonus = results["attribute_bonus"]

        

        roll_embed = discord.Embed(
            title=f"{self.character.name} rolou um teste de {testes_habilidade_dict[self.values[0]]}",
            description=f"**Resultado 🧐 **:  {roll_total}",
            color=discord.Color.purple()
        )

        roll_embed.add_field(
            name="Bônus 🐲\n",
            value=f"**Bônus de Proeficiência 🪶**:  {proeficiency_bonus}\n**Bônus de Expertise 🤓**:  {expertise_bonus}\n**Bônus de {atributos_dict[attribute]}**:  {attribute_bonus}",
        )
        
        if image:= self.character.image:
            roll_embed.set_thumbnail(url=image)
        else:
            roll_embed.set_thumbnail(url=interaction.user.avatar.url)

        dice_results = ""
        for r in range(len(rolls)):
            if r == len(rolls) - 1:
                dice_results += f"{str(rolls[r])}"
            else:
                dice_results += f"{str(rolls[r])}, "

        roll_embed.add_field(
            name="Resultados do Dado 🎲\n",
            value=f"**Rolagens 🍀**:  {dice_results}",
        )

        await interaction.response.send_message(embed=roll_embed)


class CheckMenu(View):
    def __init__(self, character:Character):
        super().__init__()

        self.add_item(CheckSelect(character=character))