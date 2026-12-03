# p8_task1.py — Домашняя работа 8, базовый уровень.
# Задача 1. Журнал сервиса: парсинг лога и сводка по пользователям.
#
# На вход подаётся список строк лога. Формат строки:
#     "<timestamp> <user> <action>"
# например:
#     "10:00 alice login"
#     "10:01 bob upload"
#     "10:02 alice logout"
#
# Подзадачи:
#   1.1. Вернуть список кортежей (timestamp, user, action).
#   1.2. Вернуть множество пользователей, встречающихся в логе.
#   1.3. Вернуть словарь {user: количество строк} (через while по индексам).
#   1.4. Вернуть список пользователей в порядке первого появления
#        (использовать enumerate и множество seen).
#   1.5. Вернуть кортеж (самый активный пользователь, число строк);
#        при равенстве — тот, кто встретился раньше.

def log_parse(lines: list[str]) -> list[tuple[str, str, str]]:
    result = []
    for line in lines:
        timestamp, user, action = line.split()
        result.append((timestamp, user, action))
    return result


def log_users(lines: list[str]) -> set[str]:
    result = set()
    for timestamp, user, action in log_parse(lines):
        result.add(user)
    return result


def log_counts(lines: list[str]) -> dict[str, int]:
    result = {}
    i = 0
    while i < len(lines):
        timestamp, user, action = lines[i].split()
        if user in result:
            result[user] += 1
        else:
            result[user] = 1
        i += 1
    return result

def log_first_seen(lines: list[str]) -> list[str]:
    result = []
    seen = set()
    for i, line in enumerate(lines):
        timestamp, user, action = line.split()
        if user not in seen:
            seen.add(user)
            result.append(user)
    return result

def log_top_user(lines: list[str]) -> tuple[str, int]:
    counts = log_counts(lines)
    top_user = ""
    top_count = 0
    for user in log_first_seen(lines):
        if counts[user] > top_count:
            top_user = user
            top_count = counts[user]
    return (top_user, top_count)

# ============================================================
# Assert-тесты
# ============================================================

if __name__ == "__main__":
    LOG = [
        "10:00 alice login",
        "10:01 bob upload",
        "10:02 alice logout",
        "10:03 carol login",
        "10:04 alice upload",
    ]

    assert log_parse(LOG) == [
        ("10:00", "alice", "login"),
        ("10:01", "bob", "upload"),
        ("10:02", "alice", "logout"),
        ("10:03", "carol", "login"),
        ("10:04", "alice", "upload"),
    ]
    assert log_parse([]) == []

    assert log_users(LOG) == {"alice", "bob", "carol"}
    assert log_users([]) == set()

    assert log_counts(LOG) == {"alice": 3, "bob": 1, "carol": 1}
    assert log_counts([]) == {}

    assert log_first_seen(LOG) == ["alice", "bob", "carol"]
    assert log_first_seen([]) == []

    assert log_top_user(LOG) == ("alice", 3)
    assert log_top_user(["1 x a", "2 y b"]) == ("x", 1)
    assert log_top_user(["1 x a", "2 y b", "3 x c", "4 y d"]) == ("x", 2)

    print("p8_task1 (base): все assert-тесты пройдены.")
