temps_f = [32, 68, 77, 104, -500, 212]
valid_temps_f = filter(lambda f: f >= -459.67, temps_f)
temps_c = list(map(lambda f: round((f - 32) * 5 / 9, 2), valid_temps_f))
print("1. Температури в °C:", temps_c)


numbers = [1, 2, 3, 4, 5, 6]
squared = map(lambda x: x ** 2, numbers)
even_squares = list(filter(lambda x: x % 2 == 0, squared))
print("2. Парні квадрати:", even_squares)


sentence = "Python допомагає писати чистий код"
words = sentence.split()
word_lengths = list(map(len, words))
print("3. Довжини слів:", word_lengths)


names = ["Anna", "Oleh", "Anna", "Maks", "Oleh", "Sofia"]
seen = set()
unique_names = filter(lambda name: not (name in seen or seen.add(name)), names)
formatted_names = list(map(lambda name: f"{name} Smith", unique_names))
print("4. Відформатовані унікальні імена:", formatted_names)