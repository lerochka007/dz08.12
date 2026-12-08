# функция считает все числа внутри списка, даже если там куча вложенных списков
def count_numbers(spisok):
    # сюда будем складывать количество найденных чисел
    schetchik = 0
    # проходим по каждому элементу текущего списка
    for element in spisok:
        # если попался ещё один список, заходим внутрь него этой же функцией
        if isinstance(element, list):
            schetchik += count_numbers(element)
        # если это обычное число то просто прибавляем 1
        else:
            schetchik += 1
    # возвращаем всё что насчитали. если список пустой вернётся 0.
    return schetchik


# проверяем на примерах из задания
print(count_numbers([2, [5, 7], [], [9, [1, 3]]]))
print(count_numbers([]))
print(count_numbers([[], [[]]]))
print(count_numbers([1, [2, [3]], 4]))