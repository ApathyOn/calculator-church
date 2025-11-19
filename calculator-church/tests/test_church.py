import pytest
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import church

# =========================================
# 1. Проверка конвертации from_int <-> to_int
# =========================================
def test_from_to_int_small():
    for i in range(-5, 9):
        c = church.from_int(i)
        assert church.to_int(c) == i

# =========================================
# 2. Проверка базовых операций: add, sub, mul
# =========================================
def test_add_sub_mul():
    assert church.to_int(church.add(church.from_int(2), church.from_int(3))) == 5
    assert church.to_int(church.sub(church.from_int(2), church.from_int(5))) == -3
    assert church.to_int(church.mul(church.from_int(-2), church.from_int(3))) == -6

# =========================================
# 3. Проверка сложных операций: pow, floordiv, mod
# =========================================
def test_pow_div_mod():
    assert church.to_int(church.pow_church(church.from_int(2), church.from_int(3))) == 8
    assert church.to_int(church.floordiv(church.from_int(7), church.from_int(3))) == 2
    assert church.to_int(church.mod(church.from_int(7), church.from_int(3))) == 1

# =========================================
# 4. Деление на ноль
# =========================================
def test_div_by_zero():
    with pytest.raises(ZeroDivisionError):
        church.floordiv(church.from_int(1), church.from_int(0))

# =========================================
# 5. Проверка отрицательных чисел и их комбинаций
# =========================================
def test_negative_numbers():
    assert church.to_int(church.add(church.from_int(-4), church.from_int(-3))) == -7
    assert church.to_int(church.sub(church.from_int(-5), church.from_int(-2))) == -3
    assert church.to_int(church.mul(church.from_int(-3), church.from_int(-2))) == 6

# =========================================
# 6. Проверка операции pow_church для степени 0 и 1
# =========================================
def test_pow_edge_cases():
    assert church.to_int(church.pow_church(church.from_int(5), church.from_int(0))) == 1
    assert church.to_int(church.pow_church(church.from_int(5), church.from_int(1))) == 5
    assert church.to_int(church.pow_church(church.from_int(0), church.from_int(3))) == 0

# =========================================
# 7. Проверка функции compute_by_symbol (символьный ввод)
# =========================================
def test_compute_by_symbol():
    assert church.to_int(church.compute_by_symbol(2, '+', 3)) == 5
    assert church.to_int(church.compute_by_symbol(5, '-', 8)) == -3
    assert church.to_int(church.compute_by_symbol(-2, '*', 3)) == -6
    assert church.to_int(church.compute_by_symbol(2, '^', 3)) == 8
    assert church.to_int(church.compute_by_symbol(7, '//', 3)) == 2
    assert church.to_int(church.compute_by_symbol(7, '%', 3)) == 1

# =========================================
# 8. Проверка на некорректные операции
# =========================================
def test_invalid_operation():
    with pytest.raises(ValueError):
        church.compute_by_symbol(2, '@', 3)

# =========================================
# 9. Тесты логирования шагов вычислений
# =========================================
class LogCollector:
    def __init__(self):
        self.messages = []

    def log(self, msg):
        self.messages.append(msg)

def test_add_logging():
    logger = LogCollector()
    a = church.from_int(2)
    b = church.from_int(3)
    result = church.add(a, b, log_callback=logger.log)
    assert church.to_int(result) == 5
    assert any("Складываем положительные" in m for m in logger.messages)
    assert any("Складываем отрицательные" in m for m in logger.messages)

def test_sub_logging():
    logger = LogCollector()
    a = church.from_int(5)
    b = church.from_int(2)
    result = church.sub(a, b, log_callback=logger.log)
    assert church.to_int(result) == 3
    assert any("Вычитаем" in m for m in logger.messages)
def test_mul_logging():
    logger = LogCollector()
    a = church.from_int(2)
    b = church.from_int(3)
    result = church.mul(a, b, log_callback=logger.log)
    assert church.to_int(result) == 6
    assert any("Умножаем" in m for m in logger.messages)

def test_pow_logging():
    logger = LogCollector()
    a = church.from_int(2)
    b = church.from_int(3)
    result = church.pow_church(a, b, log_callback=logger.log)
    assert church.to_int(result) == 8
    assert any("Возводим 2 в степень 3" in m for m in logger.messages)
    assert any("Шаг 1" in m for m in logger.messages)
    assert any("Шаг 2" in m for m in logger.messages)
    assert any("Шаг 3" in m for m in logger.messages)