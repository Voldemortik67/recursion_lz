def add_large_numbers(num1, num2, carry=0):
    if num1 == "" and num2 == "" and carry == 0:#Базовый случай: цифры закончились и в уме ничего нет
        return ""

    if num1 != "":#Берем последнюю цифру первого числа или 0, если оно закончилось
        digit1 = int(num1[-1])
    else:
        digit1 = 0

    if num2 != "":#Берем последнюю цифру второго числа или 0, если оно закончилось
        digit2 = int(num2[-1])
    else:
        digit2 = 0

    total = digit1 + digit2 + carry#Складываем цифры и перенос в уме с прошлого шага
    current_digit = total % 10
    new_carry = total // 10

    rest_sum = add_large_numbers(num1[:-1], num2[:-1], new_carry)#Отрезаем последние цифры и идем дальше
    return rest_sum + str(current_digit)

n1 = input("Введите первое число: ")
n2 = input("Введите второе число: ")

result = add_large_numbers(n1, n2)
print("Сумма чисел равна:", result)