def suma(start, end):
    if start > end:
        start, end = end, start
    total = 0
    for num in range(start, end + 1):
        total += num
    return total
start = int(input("Введіть початок діапазону: "))
end = int(input("Введіть кінець діапазону: "))
print(f"Сума чисел у діапазоні від {start} до {end}: {suma(start, end)}")

def multiply(numbers):
    result = 1
    for num in numbers:
        result *= num
    return result
inpstr = input("Введіть числа, розділені пробілами: ")
numbers = [int(i) for i in inpstr.split()]
print(f"Добуток чисел: {multiply(numbers)}")


def minimum(numbers):
    if not numbers:
        return None
    min = numbers[0]
    for num in numbers:
        if num < min:
            min = num
    return min
str1 = input("Введіть числа, розділені пробілами: ")
numbers1 = [int(i) for i in str1.split()]
print(f"Мінімальне число: {minimum(numbers1)}")

def simple(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True
def simples(numbers):
    count = 0
    for num in numbers:
        if simple(num):
            count += 1
    return count
gg = input("Введіть числа, розділені пробілами: ")
numbers2 = [int(i) for i in gg.split()]
print(f"Кількість простих чисел: {simples(numbers2)}")


def remove(numbers3, target):
    count1 = 0
    i = 0
    while i < len(numbers3):
        if numbers3[i] == target:
            numbers3.pop(i)
            count1 += 1
        else:
            i += 1
    return count1
input3 = input("Введіть числа, розділені пробілами: ")
numbers3 = [int(i) for i in input3.split()]
target = int(input("Введіть число для видалення: "))
print(f"Видалено {remove(numbers3, target)} елементів")
print(f"Оновлений список: {numbers3}")

def combine(list1, list2):
    return list1 + list2
input2 = input("Введіть числа для першого списку, розділені пробілами: ")
list1 = [int(i) for i in input2.split()]
input4 = input("Введіть числа для другого списку, розділені пробілами: ")
list2 = [int(i) for i in input4.split()]
print(f"Об'єднаний список: {combine(list1, list2)}")

def stupin(numbers, power):
    result11 = []
    for num in numbers:
        result11.append(num ** power)
    return result11
inputt = input("Введіть числа, розділені пробілами: ")
numbers = [int(i) for i in inputt.split()]
stup = int(input("Введіть ступінь: "))
print(f"Список чисел, піднесених до ступеня {stup}: {stupin(numbers, stup)}")