average = 0
best = 0
total = 0
for i in range(1,5):
    height = int(input(f"Enter jump height in cm {i}: "))
    if height > best:
        best = height
    total += height
average = total / 4
print(f"The best height = {best} | Average height = {average}")
