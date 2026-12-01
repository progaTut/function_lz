def Farengit(tempearature):
    FarTemperature =tempearature *9/5 +32
    return FarTemperature

def main():
    temperature = float(input("Введите температуру в цельсия"))
    print("Температура в фареннгейт", Farengit(temperature))

if __name__ == "__main__":
    main()