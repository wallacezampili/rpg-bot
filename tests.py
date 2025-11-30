# import math
# import json
# from Character import Character
# from Roll import Attack

# a = Character("Louis", "Wallce", 2)

# atrs = [8, 16, 10, 16, 10, 14]

# i =0
# for atr in a.attributes:
#     a.setAttribute(atr, atrs[i])
#     i+=1

# tlk = Attack('Dagger', '1d4', 'dexterity')
# a.addRoll(tlk)
# print(tlk.attribute)
# with open("./Characters.json", "w") as char_file:
#     json.dump(a.to_json(), char_file, indent=4)


# def atr_bonus(value: int):
#     return math.floor((value - 10) / 2)


class bullshit:
    def __init__(self, f):
        self.f = f
    def tryfin(self):
        self.f()



def cock():
    print("Big CHUNGUS COCK!")
    
a = bullshit(cock)

a.tryfin()        