def sumDigits(number):
    total = 0
    for digit in str(number):
        total += int(digit)
    return total

def main ():
    number = int(input("Введите число"))
    print("Сумма цифр числа" , sumDigits(number))

if __name__ == "__main__":
    main()

