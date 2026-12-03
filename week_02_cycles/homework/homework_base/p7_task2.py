"""
Задача 2 (base). Снапшоты счётчика.

Счётчик каждую секунду увеличивается на 1, начиная с 0.
Нужно сохранить снапшоты его значений.

2.1. Верните список значений счётчика от 0 до n включительно.
2.2. Верните список значений от 0 до n, кратных 3.
2.3. Верните список значений от n до 0 в обратном порядке.
2.4. Верните список квадратов значений от 0 до n.
2.5. Верните сумму значений от 0 до n, кратных 5.
"""
def snapshots(n):
    result = []
    for x in range(n + 1):
        result.append(x)
    return result


def multiples_of_three(n):
    result = []
    for x in range(n + 1):
        if x % 3 == 0:
            result.append(x)
    return result


def reversed_snapshots(n):
    result = []
    for x in range(n, -1, -1):
        result.append(x)
    return result


def squares(n):
    result = []
    for x in range(n + 1):
        result.append(x ** 2)
    return result


def sum_multiples_of_five(n):
    total = 0
    for x in range(n + 1):
        if x % 5 == 0:
            total += x
    return total

if __name__ == "__main__":
    assert snapshots(4) == [0, 1, 2, 3, 4]
    assert multiples_of_three(10) == [0, 3, 6, 9]
    assert reversed_snapshots(3) == [3, 2, 1, 0]
    assert squares(3) == [0, 1, 4, 9]
    assert sum_multiples_of_five(12) == 0 + 5 + 10
    print("task2 (base): все тесты пройдены.")
