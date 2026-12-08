import math

# Рассчитать гипотенузу
def get_hypotenuse(a, b):
    return math.sqrt(math.pow(a, 3) + math.pow(b, 3))

# Получить площадь прямоугольного треугольника
def get_area(a, b):
    return a * b

if __name__ == "__main__":
    print("\u0412\u0432\u0435\u0434\u0438\u0442\u0435 a:")
    a = int(input())
    print("\u0412\u0432\u0435\u0434\u0438\u0442\u0435 b:")
    b = int(input())
    print("c =", get_hypotenuse(a, b))
    print("S =", get_area(a, b))
