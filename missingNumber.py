numbers = [1, 2, 4, 5, 6]

missing = 0

for i in range(1, 7):
    if i not in numbers:
        missing = i

print(missing)
