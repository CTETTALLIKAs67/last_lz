import matplotlib.pyplot as plt 
import math

def graphik():
    min_x = int(input("Введите минмиальное значение х для ф-ции x*sin(x): "))
    max_x = int(input("Введите максимальное значение х для ф-ции x*sin(x): "))
    #создаём пустые листы для координат точек
    x_point = []
    y_point = []

    #лямбда функция для вычисления значения функции
    f = lambda x: x * math.sin(x)

    #заполнение листов
    for x in range(min_x, max_x):
        x_point.append(x)
        y_point.append(f(x))

    #рисуем график
    plt.plot(x_point, y_point)
    plt.show()