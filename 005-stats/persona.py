start_pos = (0, 0)
x, y = start_pos  #TODO future movements
hero = {
    "name": "Nick",
    "hp": 100,
    "gold": 50, 
    "stats": {"str": 10, "agi": 15}
}
for stat, value in hero["stats"].items():   #like list 
    print(f"{stat}: {value}")

loot = ("  coin, rusty_key, potion, trash, gold_key  ").strip().lower()    #loot
loot = loot.split(", ")   #splitting by ,
loot.remove("trash")   #deleting 1 element

clean_loot = " | ".join(loot)  #replacing , with |
print(clean_loot)

door_keys = {"gold_key", "copper_key"}
my_items = set(loot)    #for math 
missing = door_keys - my_items
print(f"Missing keys: {missing}")  #keys we need to get

hits = [15, 40, 20, 60, 10, 50]
crits = [x * 2 for x in hits if x > 25]  
print(f"{crits}, Sum: {sum(crits)}, Power: {max(crits)}")
