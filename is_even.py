def isEven(number):
    return number %2 == 0

def main():
    number = int(input("Введите число"))
    if isEven(number) == True:
        print("Число четное")
    else:
        print("Число нечетное")

if __name__ == "__main__":
    main()

