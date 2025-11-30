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
        self.character.addProficiency(self.values[0])
        
        embed = discord.Embed(
            title=f"{self.character.name} aprendeu {testes_habilidade_dict[self.values[0]]}",
            color= discord.Color.purple()
            )
       
        if image:= self.character.image:
            embed.set_thumbnail(url=image)
        else:
            embed.set_thumbnail(url=interaction.user.avatar.url)
       
        await interaction.response.send_message(embed=embed)


class ProficiencyView(View):
    def __init__(self, character:Character):
        super().__init__()

        self.add_item(CheckSelect(character=character))