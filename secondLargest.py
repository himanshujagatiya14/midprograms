numbers = [5, 3, 8, 2, 7]

largest = 0
second_largest = 0

for n in numbers:
    if n > largest:
        second_largest = largest
        largest = n
    elif n > second_largest and n != largest:
        second_largest = n

print(second_largest)
