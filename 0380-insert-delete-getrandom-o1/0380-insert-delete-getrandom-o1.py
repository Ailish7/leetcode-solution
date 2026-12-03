import random
class RandomizedSet:

    def __init__(self):
        self.con = set()
        

    def insert(self, val: int) -> bool:
        if val not in self.con:
            self.con.add(val)
            return True
        else:
            return False
        

    def remove(self, val: int) -> bool:
        if val not in self.con:
            return False
        else:
            self.con.remove(val)
            return True

    def getRandom(self) -> int:
        return random.choice(tuple(self.con))

