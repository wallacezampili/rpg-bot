from Roll import Roll
import json

class Check(Roll):
    ## Static Loaded Checks
    checks = []    
    
    def loadChecks():
        with open('./db/Checks.json', 'r') as check_file:
            for check in json.load(check_file):
                
                name = check['name']
                attribute = check['attribute']
                            
                c = Check(name, attribute)
                Check.checks.append(c)
    ## Get check by name
    def getCheckByName(checkName:str):
        for check in Check.checks:
            if(check.name.lower() == checkName.lower()):
                return check
        return
                
    def __init__(self, name, atribute):
        super().__init__(name, "1d20", atribute, 0)

