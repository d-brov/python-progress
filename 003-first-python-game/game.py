import random
chance = random.randint(1, 100)
skater_name = input("Enter your skater name: ")
score = 0
stamina = 100
falls = 0
for element in range(1, 6):
    choice = int(input(f"Enter your choice! Good luck {skater_name}...\n1-Safe double\n2-Triple Lutz\n3-Triple Axel\n4-Step sequence\nEnter number(1/2/3/4): "))
    if choice == 1:
        stamina -= 10
        if random.randint(1, 100) <= 90:
            score += 4.5
            print("Perfect! Clean double!")
        else:
            score -= 1
            falls += 1
            print("OH IT IS A FALL!")
    elif choice == 2:
        stamina -= 25
        if stamina >= 30:
            if random.randint(1, 100) <= 75:
                score += 9.5
                print("Perfect! Clean triple Lutz!")
            else:
                score -= 2
                falls += 1
                print("OH IT IS A FALL!")
        else:
            if random.randint(1, 100) <= 40:
                score += 9.5
                print("Perfect! Clean triple Lutz!")
            else:
                score -= 2
                falls += 1
                print("OH IT IS A FALL!")
    elif choice == 3:
        stamina -= 45
        if stamina >= 50:
            if random.randint(1, 100) <= 35:
                score += 15
                print("Perfect! Clean triple Axel!")
            else:
                score -= 3
                falls += 1
                print("OH IT IS A FALL!")
        else:
            if random.randint(1, 100) <= 15:
                score += 15
                print("Perfect! Clean triple Axel!")
            else:
                score -= 3
                falls += 1
                print("OH IT IS A FALL!")
    elif choice == 4:
        if stamina < 85:
            stamina += 15
            score += 3
            print("Perfect sequence!")
        else:
            stamina += 0
            score += 3
            print("Perfect sequence!")


print(f"SUCH A BEAUTIFUL PROGRAM!\n===Results===\nStamina: {stamina}\nScore: {score}\nFalls: {falls}")
if score >= 30:
    print(f"===CONGRATS! {skater_name} is the one and only GOLD MEDALIST!===")
elif score >= 25:
    print(f"===CONGRATS! {skater_name}, you are a silver medalist!===")
elif score >= 15:
    print(f"===CONGRATS! {skater_name}, you are a bronze medalist!===")
else:
    print(f"==={skater_name}, keep training!===")
