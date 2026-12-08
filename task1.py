# функция считает сколько раз цифра встречается в числе
def count_cifra(chislo, cifra):
    # если осталась одна цифра или сразу 0, просто сравниваем её
    if chislo < 10:
        if chislo == cifra:
            return 1
        else:
            return 0

    # берём самую последнюю цифру числа
    poslednyaya_cifra = chislo % 10
    # оставляем всё число без последней цифры
    ostatok = chislo // 10

    # проверяем, подходит ли последняя цифра
    if poslednyaya_cifra == cifra:
        sovpadenie = 1
    else:
        sovpadenie = 0

    # прибавляем результат для этой цифры к тому, что насчитается дальше
    return sovpadenie + count_cifra(ostatok, cifra)


# проверяем на примерах из задания
print(count_cifra(707170, 7))
print(count_cifra(12121, 1))
print(count_cifra(0, 0))
print(count_cifra(1234, 9))