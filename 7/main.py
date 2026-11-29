# 1
numbers = [1, 2, 3, 4, 5, 6, 7, 8]

for i in range(1, len(numbers), 2):
    print(numbers[i])

#------------------------------------------------------

# 2

numbers = [1, 2, 3, 4, 5, 6, 7, 8]

result = []

for num in numbers:
    if num % 2 != 0:
        result.append(num)

print(result)

#------------------------------------------------------

# 3

words = ["Привет", "Как", "Дела"]

words.reverse()

print(words)

# 4 

numbers = [2, 4, 6, 8, 10]

average = sum(numbers) / len(numbers)

result = []

for num in numbers:
    if num < average:
        result.append(num)

print(result)