class Monster:
    def __init__(self, name, hp, damage):
        self.name = name
        self.hp = hp
        self.damage = damage        # first

    def take_damage(self, amout):
        self.hp = self.hp - amout       # second
        if self.hp < 0:
            self.hp = 0

        print(f"{self.name} took {amout} damage! HP left: {self.hp}")    # screen

goblin = Monster("Goblin", 60, 12)   # data

goblin.take_damage(25)   # values
goblin.take_damage(50)
