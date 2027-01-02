



numbers = [1, 2, 3, 6, 7, 8, 10]

missing = []

for i in range(1, numbers[-1]):
    if i not in numbers:
        missing.append(i)
    print(i)
print(missing)
