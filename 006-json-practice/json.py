import json
hero = {"name": "Nick", "gold": 100, "attack": 15}

def upgrade_sword(hero_data, spend_gold):
    bonus = (spend_gold // 10) * 2
    hero_data["gold"] = hero_data["gold"] - spend_gold
    hero_data["attack"] = hero_data["attack"] + bonus
    return hero_data

while True:
    try:
        amount = int(input("How much gold to spend on upgrade? "))
        if amount > hero["gold"] or amount <= 0:
            print("Not enough gold or invalid amount")
        else:
            hero = upgrade_sword(hero, amount)
            print(f"Upgrade complete! New stats: {hero}")
            break
    except ValueError:
        print("Enter a valid number")
with open("hero_save.json", "w", encoding="utf-8") as file:
    json.dump(hero, file, indent=4)

print("Game saved to hero_save.json")
