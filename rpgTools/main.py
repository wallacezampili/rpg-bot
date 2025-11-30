from Check import Check
from Attack import Attack
from Character import Character

def Chars():
    print("---------------------------")
    for c in Character.characters:
        print(c)
    print("===========================\n\n\n")


def roll_adder(char:Character):
    char.addRoll(Attack("Greatsword", "2d8", "strength", 1))
     
def roll_test(char:Character, add=1):
    if(add):
       roll_adder(char)

    char.roll("Greatsword", debugRoll=1)

    char.rollCheck("Athletics", debugRoll=1)
    

def setAttr(char: Character):
    char.setAttribute("dexterity", 12, 0)
    char.setAttribute("strength", 16, 0)
    char.setAttribute("charisma", 10, 0)
    char.addProficiency("Persuasion")
    

if __name__ == "__main__":
   Check.loadChecks()
   Character.loadCharacters()
   
   try:
       a = Character("Coco", "Ana", 2)
    
   except Exception as e:
       a = Character.getCharByName("Coco")
   
   roll_test(a, 1)
   
  
       


   
   
   
   
   
 