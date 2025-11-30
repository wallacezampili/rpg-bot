import random

class Proficience:
    name = ""
    atribute = ""
    
    def __init__(self, name:str, atribute:str):
        atributes = [
        "STR",
        "DEX" ,
        "CON" ,  
        "INT" ,
        "WIS" ,
        "CHA" 
        ]
        
        if atribute not in  atribute:
            return print('Esse atributo não é válido')
        
        self.name = name
        self.atribute = atribute
    
    def roll_test(self):
        return random.randint(1, 20)
        