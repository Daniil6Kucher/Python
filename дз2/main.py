surname = input("Введіть ваше прізвище: ").lower()

max_count = 0
most_common = []

for letter in surname:
    if letter.isalpha(): 
        count = surname.count(letter)
        if count > max_count:
            max_count = count
            most_common = [letter]
        elif count == max_count and letter not in most_common:
            most_common.append(letter)

print(f"Найчастіше зустрічається: {', '.join(most_common)} ({max_count} раз(и))")