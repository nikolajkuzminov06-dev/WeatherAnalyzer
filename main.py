import Src.CAPE, Src.humidity, Src.precipitation, Src.dewPoint, Src.windSpeed

while True:
    print("Выберите пункт.")
    print("1. C.A.P.E. в килоджоулях на килограмм.")
    print("2. Влажность воздуха в процентах.")
    print("3. Осадки дождя в миллиметрах за 12 часов.")
    print("4. Точка росы в градусах цельсия.")
    print("5. Скорость ветра в километрах в час")
    print("0. Выйти.")

    choice = int(input())

    if choice == 1:
        Src.CAPE.cape_run()
    elif choice == 2:
        Src.humidity.humidity_run()
    elif choice == 3:
        Src.precipitation.precipitation_run()
    elif choice == 4:
        Src.dewPoint.dewpoint_run()
    elif choice == 5:
        Src.windSpeed.windSpeed_run()
    elif choice == 0:
        break
    else:
        print("Неправильный ввод!")