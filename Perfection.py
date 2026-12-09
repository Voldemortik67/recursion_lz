def sum_divisors(n, current=1):
    if current > n // 2:#Базовый случай: дальше половины числа делителей нет
        return 0
    if n % current == 0:#Если число делится без остатка, прибавляем делитель к сумме
        return current + sum_divisors(n, current + 1)
    return sum_divisors(n, current + 1)

num = int(input("Введите целое число: "))

if num > 1 and sum_divisors(num) == num:#Проверяем, что число больше 1 и равно сумме своих делителей
    print("Да, это число является совершенным.")
else:
    print("Нет, это число не является совершенным.")