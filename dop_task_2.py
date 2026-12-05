def digit_root(num):
    if type(num) == int and num >= 1 and num <= 10**7:

        while num >= 10:
            total = 0

            for digit in str(num):
                total += int(digit)

            num = total

        return num
    else:
        print('Ошибка! Число должно быть натуральным и не больше 10^7')
print(digit_root(4851))
print(digit_root(97569))
print(digit_root(889987))