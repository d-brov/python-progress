import json
try:
    with open("new_save.json", "r", encoding="utf-8")as pizza:
        player = json.load(pizza)
        print("Save loaded!")
except FileNotFoundError:
    print("Save not found. Creating new hero...")
    player = {"name": "Elliot", "level": 1, "coins": 50}
print(player)
# just practicing some types of errors 
