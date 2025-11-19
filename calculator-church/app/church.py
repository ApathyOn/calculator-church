from typing import Callable, Tuple

Church = Callable[[Callable[[int], int]], Callable[[int], int]]

# ========================================
# Базовые вспомогательные функции для Church-чисел
# ========================================

def zero() -> Church:
    # Число 0 в кодировании Чёрча
    return lambda f: (lambda x: x)

def succ(n: Church) -> Church:
    # Функция для получения следующего числа (n+1)
    return lambda f: (lambda x: f(n(f)(x)))

def from_nat(n: int) -> Church:
    # Преобразование натурального числа в Church-число
    if n < 0:
        raise ValueError("from_nat принимает только неотрицательные числа")
    c = zero()
    for _ in range(n):
        c = succ(c)
    return c

def to_nat(c: Church) -> int:
    # Преобразование Church-числа обратно в int
    return c(lambda y: y + 1)(0)

# ========================================
# Целые числа как пара Church-чисел (положительное, отрицательное)
# ========================================

IntChurch = Tuple[Church, Church]

def from_int(i: int) -> IntChurch:
    # Преобразование int в пару Church-чисел
    if i >= 0:
        return (from_nat(i), from_nat(0))
    else:
        return (from_nat(0), from_nat(-i))

def to_int(ic: IntChurch) -> int:
    # Преобразование пары Church-чисел обратно в int
    p, n = ic
    return to_nat(p) - to_nat(n)

# ========================================
# Вспомогательные функции для операций с парами
# ========================================

def _pair_add(a: Church, b: Church) -> Church:
    # Складываем два Church-числа
    return lambda f: (lambda x: a(f)(b(f)(x)))

def _pair_mul(a: Church, b: Church) -> Church:
    # Умножаем два Church-числа
    return lambda f: a(b(f))

# ========================================
# Арифметические операции с логированием
# ========================================

def add(a: IntChurch, b: IntChurch, log_callback=None) -> IntChurch:
    ap, an = a
    bp, bn = b
    if log_callback:
        log_callback(f"Складываем положительные: {to_nat(ap)} + {to_nat(bp)}")
        log_callback(f"Складываем отрицательные: {to_nat(an)} + {to_nat(bn)}")
    return (_pair_add(ap, bp), _pair_add(an, bn))

def sub(a: IntChurch, b: IntChurch, log_callback=None) -> IntChurch:
    ap, an = a
    bp, bn = b
    if log_callback:
        log_callback(f"Вычитаем: ({to_int(a)}) - ({to_int(b)})")
    new_p = _pair_add(ap, bn)
    new_n = _pair_add(an, bp)
    return (new_p, new_n)

def mul(a: IntChurch, b: IntChurch, log_callback=None) -> IntChurch:
    ap, an = a
    bp, bn = b
    if log_callback:
        log_callback(f"Умножаем: {to_int(a)} * {to_int(b)}")
    pp = _pair_mul(ap, bp)
    nn = _pair_mul(an, bn)
    pn = _pair_mul(ap, bn)
    np_ = _pair_mul(an, bp)
    new_p = _pair_add(pp, nn)
    new_n = _pair_add(pn, np_)
    return (new_p, new_n)

def pow_church(a: IntChurch, b: IntChurch, log_callback=None) -> IntChurch:
    base = to_int(a)
    exp = to_int(b)
    if log_callback:
        log_callback(f"Возводим {base} в степень {exp}")
    if exp < 0:
        raise ValueError("Отрицательная степень не поддерживается")
    result = 1
    for i in range(exp):
        result *= base
        if log_callback:
            log_callback(f"Шаг {i+1}: результат = {result}")
    return from_int(result)

def floordiv(a: IntChurch, b: IntChurch, log_callback=None) -> IntChurch:
    ai = to_int(a)
    bi = to_int(b)
    if bi == 0:
        raise ZeroDivisionError("деление на ноль")
    q = ai // bi
    if log_callback:
        log_callback(f"Целочисленное деление: {ai} // {bi} = {q}")
    return from_int(q)

def mod(a: IntChurch, b: IntChurch, log_callback=None) -> IntChurch:
    ai = to_int(a)
    bi = to_int(b)
    if bi == 0:
        raise ZeroDivisionError("деление по модулю на ноль")
    r = ai % bi
    if log_callback:
        log_callback(f"Остаток от деления: {ai} % {bi} = {r}")
    return from_int(r)

# ========================================
# Вычисление по символу с логированием
# ========================================
def compute_by_symbol(a_int: int, op: str, b_int: int, log_callback=None) -> IntChurch:
    a = from_int(a_int)
    b = from_int(b_int)
    if op == '+':
        return add(a, b, log_callback=log_callback)
    elif op == '-':
        return sub(a, b, log_callback=log_callback)
    elif op == '*':
        return mul(a, b, log_callback=log_callback)
    elif op == '^':
        return pow_church(a, b, log_callback=log_callback)
    elif op == '//':
        return floordiv(a, b, log_callback=log_callback)
    elif op == '%':
        return mod(a, b, log_callback=log_callback)
    else:
        raise ValueError("Неподдерживаемая операция")