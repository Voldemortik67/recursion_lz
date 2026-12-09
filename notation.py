def convert_to_base(n, base): 
    digits = "0123456789ABCDEF"#Строка со всеми возможными цифрами для систем до 16-ричной
    if n < base: #Базовый случай: если число меньше основания, возвращаем цифру
        return digits[n]
    else: 
        return convert_to_base(n // base, base) + digits[n % base]#Делим число нацело и приписываем остаток от деления справа

number = int(input("Введите целое положительное число: "))
base = int(input("Введите основание новой системы счисления (от 2 до 16): "))

if 2 <= base <= 16 and number >= 0: # Проверяем корректность введенных чисел и выводим ответ
    answer = convert_to_base(number, base)
    print("Результат:", answer)
else:
    print("Ошибка: основание должно быть от 2 до 16, а число не отрицательным.")