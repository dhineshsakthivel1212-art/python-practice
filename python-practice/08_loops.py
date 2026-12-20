# 08 - Loops
print("For loop:")
for number in range(1, 6):
    print(number)

print("While loop:")
count = 1
while count <= 5:
    print(count)
    count += 1

print("Break and continue:")
for number in range(1, 6):
    if number == 3:
        continue
    if number == 5:
        break
    print(number)
