from random import randint

class Roll:
    
    name = ""
    value = ""
    attribute = ""
    proficient = ''
    
    def __init__(self, name:str, value:str, attribute:str, proficient:bool, media:str=""):
       
        
        attributes = (
        "strength",
        "dexterity",
        "constitution",
        "intelligence",
        "wisdom",
        "charisma",
        )
        
        if attribute.lower() not in  attributes:
            return print('Esse atributo não é válido')
        
        self.name = name
        self.value = value
        self.proficient = proficient
        self.media = media
        self.attribute = attribute.lower()
        
    def roll(self):
        rolls = self.value.split('+')
        results = []
        total = 0
        for r in rolls:
            
            ## Extrai os valores da string
            splitted = r.split('d')
            num_dices = int(splitted[0])
            dice = int(splitted[1])
            
            ## Rola o dado de acordo com a quantidade x de dados (xdy)
            for i in range(num_dices):
                random_dice = randint(1, dice)
                results.append(random_dice)
                total += random_dice
                #print(f'{r} Roll {i+1}: {random_dice}')
        #print(results)
        return {"rolls": results, "roll_total": total, "attribute": self.attribute}
    
    def toJson(self):
        return {
            "name": self.name,
            "value": self.value,
            "attribute": self.attribute,
            "proficient": self.proficient,
            "media": self.media
        }
    def __str__(self):
        return f"Nome: {self.name}\nAtributo: {self.attribute}\nDados: {self.value}"
