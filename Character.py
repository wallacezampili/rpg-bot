from Roll import Roll
from Check import Check
from Attack import Attack
from math import floor, ceil
import json

debug = 0
def error_handling_protocol(error_message):
    print(error_message)


class Character:
    ## Proficiências
    ## Rolagens
    ## Atributos
    ## Level -> Bônus de proficiência

    ## STATIC CHARACTERS LOADADED
    characters = []

    name = ""
    level = 0
    owner = ""

    def loadCharacters():
        with open("./db/Characters.json", "r") as char_file:
            try:
                for char in json.load(char_file):

                    name = char["name"]
                    owner = char["owner"]
                    level = char["level"]
                    attr = char["attributes"]
                    rolls = char["rolls"]
                    proficiencies = char["proficiencies"]
                    expertises = char["expertises"]
                    image = ""
                    if char["image"]:
                        image = char["image"]
                  
                    Character(
                        name=name,
                        owner=owner,
                        level=level,
                        atributes=attr,
                        rolls=rolls,
                        proficiencies=proficiencies,
                        expertises=expertises,
                        image=image,
                        save=0,
                    )

            except Exception as e:
                error_handling_protocol("Nenhum personagem foi encontrado!")

    def saveCharacters():
        print("-----------------------------------")
        print("💾 Salvando.....")
        print("-----------------------------------")
        print(f"\n\nPersonagens salvos:{Character.characters}\n\n")
        jsonformatted_chars = []
        for char in Character.characters:
            jsonformatted_chars.append(char.toJson())

        with open("./db/Characters.json", "w") as char_file:
            json.dump(jsonformatted_chars, char_file, indent=4)
        
        print("-----------------------------------")
        print("😀 Salvamento Completo")
        print("-----------------------------------")
        print(f"\n\nPersonagens salvos:{Character.characters}\n\n")

    def getCharByOwner(owner_name: str):
        search_results = []

        for char in Character.characters:
            if char.owner == owner_name:
                search_results.append(char)

        return search_results

    # Mudanças:
    # Pegar a chave do discord para filtrar o personagem por dono e retornar apenas
    # o personagem daquele usuário
    def getCharByName(char_name: str):
        for char in Character.characters:
            if char.name == char_name:
                return char

    def checkExistence(char_name: str, char_owner: str):
        chars = Character.getCharByOwner(char_owner)
        for c in chars:
            if c.name == char_name:
                return c

        return False

    ## Inicializa o personagem
    def __init__(
        self,
        name: str,
        owner: str,
        level: int,
        image:str = "",
        atributes=[],
        rolls=[],
        proficiencies=[],
        expertises=[],
        save: bool = 1,
    ):
        
        char_exists = Character.checkExistence(name, owner)

        if char_exists:
            raise ValueError(f"Já existe um personagem com nome {name} e dono {owner}")

        self.name = name
        self.owner = owner
        self.level = level
        self.proficiencies = []
        self.expertises = []
        self.rolls = []
        self.image = image
        
        self.attributes = {
            "strength": 0,
            "dexterity": 0,
            "constitution": 0,
            "intelligence": 0,
            "wisdom": 0,
            "charisma": 0,
        }

        for attr in atributes:
            self.setAttribute(attr, atributes[attr], save=0)

        for roll in rolls:

            rollName = roll["name"]
            value = roll["value"]
            attribute = roll["attribute"]
            proficient = roll["proficient"]
            media = roll["media"]
            
            r = Attack(name=rollName, value=value, attribute=attribute, proficient=proficient, media=media)

            self.addRoll(r, 0)
        
        
        if debug:    
            print("-----------------------------------")    
            print("🕹️  Rolagens adicionadas")
            print("-----------------------------------")
            print(f"\n\nRolagens:{self.rolls}\n{Character.characters}\n\n")
        
        
        
        for prof in proficiencies:
            self.addProficiency(prof, 0)
        if debug:
            print("-----------------------------------")   
            print("🤫  Proficiências adicionadas")
            print("-----------------------------------")   
            print(f"\n\nProficiências:{self.proficiencies}\n{Character.characters}\n\n")
            
        
        for expertise in expertises:
            self.addExpertise(expertise, 0)
        if debug:
            print("-----------------------------------")   
            print("😈  Expertises adicionadas")
            print("-----------------------------------")   
            print(f"\n\nExpertises:{self.expertises}\n{Character.characters}\n\n")
        
        
        Character.characters.append(self)
        if debug:
            print("-----------------------------------")   
            print("😶‍🌫️  Personagem no Vetor")
            print("-----------------------------------")   
            print(f"\n\nRolagens:{self.rolls}\n{Character.characters}\n\n")
        
        
        if save:
            Character.saveCharacters()

    ## Transforma o objeto em um dicionário para compatibilidade com json
    def toJson(self):

        rolls = []
        for r in self.rolls:
            rolls.append(r.toJson())

        return {
            "name": self.name,
            "level": self.level,
            "owner": self.owner,
            "proficiencies": self.proficiencies,
            "expertises": self.expertises,
            "attributes": self.attributes,
            "image": self.image,
            "rolls": rolls            
        }

    ## Define o valor de um atributo
    def setAttribute(self, name: str, value: int, save: bool = 1):
        if name.lower() in self.attributes.keys():
            self.attributes[name.lower()] = value

        if save:
            Character.saveCharacters()

    ## Adiciona uma rolagem
    def addRoll(self, roll: Attack, save:bool=1):
        if (not roll.attribute) or (not roll.value) or (not roll.name):
            return print("Roll inválida")

        for r in self.rolls:
            if r.name == roll.name and r.value == roll.value:
                print("🎲  Personagem já tem rolagem")
                return
        self.rolls.append(roll)
        if save:
            Character.saveCharacters()

    ## Retorna o resultado de uma rolagem
    def roll(self, rollName: str, debugRoll=1):
        roll = self.searchRoll(rollName)

        if not roll:
            return False

        result = roll.roll()
        prof_bonus = 0

        if debugRoll:
            print(type(roll))
            print("Rolls no personagem:")
            for r in self.rolls:
                print(r)
            print("Resultado parcial:")
            print(result)
        
        if result["hit"]:

            hit_value = result["hit"]

            if roll.proficient:
                prof_bonus = self.getProficienceBonus()

            attr_bonus = self.getAttributeBonus(roll.attribute)

            result["proeficiency_bonus"] = prof_bonus
            result["attribute_bonus"] = attr_bonus
            result["hit_total"] = attr_bonus + hit_value + prof_bonus
            result["damage_total"] = result["damage"] + attr_bonus

        if debugRoll:
               print("-----------------------------------")   
               print(f"🃏  Personagem Selecionado - {self.name}")
               print(f"⚔️  Teste de Ataque - {roll.name}")
               print("-----------------------------------")   
               print("\n")
               print(f"Acerto: {result["hit"]}\nAcerto Total(Acerto + Atributo + Proficiência): {result["hit_total"]}\nBônus de Atributo: {result["attribute_bonus"]}\nBônus de Proficiência: {result["proeficiency_bonus"]}\nDano Total(Rolagem de dano + Bônus de Atributo): {result["damage_total"]}\nRolagens de dano: {result["rolls"]}")
               print("\n")
        
        return result

    
    ## Delete Character
    def deleteCharacter(name:str, owner: str):
        for i in range(len(Character.characters)):
            character = Character.characters[i]
            
            if character.name == name and character.owner == owner:
                Character.characters.pop(i)
                return True
            
        return False
    
    ## Retorna um objeto rolagem depois de buscá-lo no personagem
    def searchRoll(self, rollName: str):
        for roll in self.rolls:
            if roll.name.lower() == rollName.lower():
                return roll

    ## Retorna o bônus de atributo
    def getAttributeBonus(self, attribute):
        if attribute not in self.attributes:
            return error_handling_protocol(f"{attribute} não é um atributo válido")

        return floor((self.attributes[attribute] - 10) / 2)

    ## Retorna o bônus de proficiência
    def getProficienceBonus(self):
        return ceil(self.level / 4) + 1

    ## Adiciona uma proficiência ao personagem
    def addProficiency(self, proficiency_name: str, save: bool = 1):

        check = Check.getCheckByName(proficiency_name)
        ## Checa se a rolagem existe
        if not check:
            return error_handling_protocol("☠️  Proficência não encontrada")
    
        ## Checa se já tem essa proficiência
        if check.name in self.proficiencies:
            return error_handling_protocol("😈 Personagem já proeficiente")
        self.proficiencies.append(check.name)
        if save:
            return Character.saveCharacters()

    ## Adiciona uma expertise ao personagem
    def addExpertise(self, expertise_name: str, save: bool = 1):
        check = Check.getCheckByName(expertise_name)

        ## Checa se a rolagem existe
        if check:
            ## Checa se já tem essa proficiência
            if check.name in self.expertises:
                return error_handling_protocol("Already have this expertise")

            self.expertises.append(check.name)
            if save:
                return Character.saveCharacters()
        return error_handling_protocol("☠️ Proficência não encontrada")

    ## Rola um teste
    def rollCheck(self, checkName: str, debugRoll=1):
        check = Check.getCheckByName(checkName)
        proficiency_bonus = 0
        expertise_bonus = 0

        if check:
            results = check.roll()
            attr_bonus = self.getAttributeBonus(check.attribute)

            if check.name in self.proficiencies:
                proficiency_bonus = self.getProficienceBonus()

            if check.name in self.expertises:
                expertise_bonus = self.getProficienceBonus()

            results["attribute_bonus"] = attr_bonus
            results["proeficiency_bonus"] = proficiency_bonus
            results["expertise_bonus"] = expertise_bonus
            results["roll_total"] += proficiency_bonus + attr_bonus + expertise_bonus
        
            if debugRoll:
               print("-----------------------------------")   
               print(f"🃏  Personagem Selecionado - {self.name}")
               print(f"🪶  Teste de Habilidade - {check.name}")
               print("-----------------------------------")   
               print("\n")
               print(f"Total: {results["roll_total"]} \nBônus de Atributo: {results["attribute_bonus"]}\nBônus de Proficiência: {results["proeficiency_bonus"]}\nBônus de Expertise: {results["expertise_bonus"]}\nRolagem: {results["rolls"]}")
               print("\n")
            
            return results

        return

    ## Imprime a classe
    def __str__(self):
        string_value = f"Nome: {self.name}\nLevel: {self.level}\nDono: {self.owner}\n"

        for atr in self.attributes:
            string_value += f"{atr}: {self.attributes[atr]} \n"

        return string_value
