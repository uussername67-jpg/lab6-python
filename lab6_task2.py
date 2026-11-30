n = int(input("Введіть кількість рядків: "))

best = ""
maximum = 0

for i in range(n):
    s = input("Введіть рядок: ")

    for c in s:
        k = s.count(c)

        if k > maximum:
            maximum = k
            best = s

print("Рядок:", best)
print("Кількість однакових символів:", maximum)