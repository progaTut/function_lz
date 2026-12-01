import math
def circleArea(r):
    area = math.pi *r**2
    return area

def circleLength(r):
    length = 2 * math.pi * r 
    return length

def main():
    radius = float(input("Введите радиус круга"))
    print("площадь круга",circleArea(radius))
    print("длинна окружности",circleLength(radius))


if __name__ == "__main__":
    main()