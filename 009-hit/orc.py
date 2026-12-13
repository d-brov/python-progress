class Monster:
    def __init__(self, name, hp, damage):
        self.name = name
        self.hp = hp
        self.damage = damage        # first

    def take_damage(self, amount):
        self.hp = self.hp - amount       # second
        if self.hp < 0:
            self.hp = 0
        print(f"{self.name} took {amount} damage! HP left: {self.hp}")

class Hero:
    def __init__(self, name, attack):
        self.name = name
        self.attack = attack

    def hit(self, target):
        print(f"{self.name} attacks {target.name}")
        target.take_damage(self.attack)

orc = Monster("Orc", 100, 15)
elliot = Hero("Elliot", 35)
elliot.hit(orc)
elliot.hit(orc)
