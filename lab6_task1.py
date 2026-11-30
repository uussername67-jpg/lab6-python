s = input("Введіть рядок слів: ")
words = s.split()

if len(words) > 0:
    word = min(words, key=len)
    print("Найкоротше слово:", word)

    if word.lower() == word.lower()[::-1]:
        print("Слово є паліндромом")
    else:
        print("Слово не є паліндромом")
else:
    print("Рядок порожній")