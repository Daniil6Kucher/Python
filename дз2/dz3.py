import math

# 1. Куб числа
cube = lambda x: x ** 3
print("1. Куб числа 3:", cube(3))  


is_multiple = lambda a, b: b != 0 and a % b == 0
print("\n2. Перевірка кратності:")
print("10 кратне 5:", is_multiple(10, 5))   
print("10 кратне 3:", is_multiple(10, 3))   
print("15 кратне 0:", is_multiple(15, 0))   


average = lambda a, b: (a + b) / 2
print("\n3. Середнє арифметичне 10 і 20:", average(10, 20))  


c_to_f = lambda c: (c * 9 / 5) + 32
f_to_c = lambda f: (f - 32) * 5 / 9
print("\n4. Конвертація температури:")
print("25°C у Фаренгейтах:", c_to_f(25))      
print("77°F у Цельсіях:", f_to_c(77))         


hypotenuse = lambda a, b: math.sqrt(a ** 2 + b ** 2)
print("\n5. Гіпотенуза для катетів 3 і 4:", hypotenuse(3, 4))  


is_leap_year = lambda y: (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)
print("\n6. Високосний рік:")
print("2024:", is_leap_year(2024))  
print("1900:", is_leap_year(1900))  
print("2000:", is_leap_year(2000))  
print("2026:", is_leap_year(2026))  


max_of_three = lambda a, b, c: max(a, b, c)
print("\n7. Максимум з (12, 45, 7):", max_of_three(12, 45, 7))  