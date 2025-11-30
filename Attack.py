from Roll import Roll
from random import randint
class Attack(Roll):
    def roll(self):
        hit_value = randint(1, 20)
        roll = super().roll()
        ## ?????????????????
        return {"hit": hit_value, "rolls": roll["rolls"], "damage": roll["roll_total"], "attribute": roll["attribute"]}

