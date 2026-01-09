def containsSeven(num):
    while num > 0:
        if num % 10 == 7:
            return True
        num = num // 10
    return False


def altSeq(n):
    value = 1
    direction = 1   # 1 = up, -1 = down

    if n == 1:
        return value

    for i in range(2, n + 1):
        value = value + direction

        if i % 7 == 0 or containsSeven(i):
            direction = -direction

    return value
