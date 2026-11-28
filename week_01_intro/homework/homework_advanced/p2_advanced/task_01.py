"""
ДЗ презентации 2, повышенный уровень, задача 1.
Время: 20–30 минут.

Тема: арифметические операторы, // и %.

Условие:
    Дано целое число секунд. Переведите его в формат ЧЧ:ММ:СС.
    Используйте только // и %.
"""

sec = int(input())
hour = sec // 3600
minute = sec % 3600 // 60
second = sec % 60
print(f"{hour:02d}:{minute:02d}:{second:02d}")

if __name__ == "__main__":
    assert seconds_to_hms(3661) == "01:01:01"
    assert seconds_to_hms(0) == "00:00:00"
    assert seconds_to_hms(59) == "00:00:59"
    assert seconds_to_hms(3600) == "01:00:00"
    print("task_01 (p2 advanced): тесты пройдены")
