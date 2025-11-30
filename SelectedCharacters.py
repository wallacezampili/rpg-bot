from Character import Character

class CharacterSelector:
    selected_characters = {}
    
    def getSelectedCharacter(userId:str) -> Character:
        for key in CharacterSelector.selected_characters.keys():
            if(key == userId):
                return CharacterSelector.selected_characters[key]
        return None
    def selectCharacter(userId:str, character:Character):
        CharacterSelector.selected_characters[userId] = character



