# 1

text = "Привет как дела сегодня"

words = text.split()

for i, word in enumerate(words):
    print(i + 1, word)

# 2

numbers = [1, 2, 3, 2, 4, 1, 5]

result = []
indexes = []

for i, num in enumerate(numbers):
    if num not in result:
        result.append(num)
        indexes.append(i)

print(result)
print(indexes)

# 3 

continents = ["Южная Америка", "Северная Америка"]


continents.extend(["Євразия", "Африка", "Австралия", "Антарктида"])

continents.sort()

print(continents)
