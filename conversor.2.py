
print("Este é o conversor de temperaturas")
print("Digite a opção que vc deseja:")
print("1- Fahrenheit para Celsius")
print("2- Celsius para Fahrenheit")
print("3- Kelvin para Celsius")
print("4- Celsius para Kelvin")
print("5- Fahrenheit para Kelvin")
print("6- Kelvin para Fahrenheit")
print("7- Celsius para RØmer")
print("8- RØmer para Celsius")
print("9- Celsius para Newton")
print("10- Newton para Celsius")
print("11- Celsius para Delisle")
print("12- Delisle para Celsius")
print("13- Celsius para Réaumur")
print("14- Réaumur para Celsius")
print("15- Celsius para Rankine")
print("16- Rankine para Celsius")

opcao = float(input("Opção:"))

if opcao == 1: 
    print("Conversão de Fahrenheit para Celsius")
    fahrenheit = float(input("Digite a temperatura:"))
    celsius = ((fahrenheit -32) * 5) / 9

    print("A conversão Fahrenheit para Celsius é: ", celsius,"°C")


elif opcao == 2:
    print("Conversão de Celsius para Fahrenheit")
    celsius = float(input("Digite a temperatura:"))
    fahrenheit = (celsius * 9) / 5 + 32

    print("A conversão Celsius para Fahrenheit é: ", round(fahrenheit, 2), "°F")


elif opcao == 3:
    print("Conversão de Kelvin para Celsius")
    kelvin = float(input("Digite a temperatura:"))
    celsius = kelvin - 273.15

    print("A conversão Kelvin para Celsius é: ", round(celsius, 3), "°C")


elif opcao == 4:
    print("Conversão de Celsius para Kelvin")
    celsius = float(input("Digite a temperatura:"))
    kelvin = celsius + 273.15

    print("A conversão de Celsius para Kelvin é: ", round(kelvin, 4), "K")


elif opcao == 5:
    print("Conversão de Fahrenheit para Kelvin")
    fahrenheit = float(input("Digite a temperatura:"))
    Kelvin = (fahrenheit - 32) * 5/9 + 273.15

    print("A conversão de Fahrenheit para Kelvin é: ", round(Kelvin, 5), "K")


elif opcao == 6:
    print("Conversão de Kelvin para Fahrenheit")
    kelvin = float(input("Digite a temperatura:"))
    fahrenheit = (kelvin - 273.15) * 9/5 + 32

    print("A conversão de Kelvin para Fahrenheit é: ", round(fahrenheit, 6), "°F")


elif opcao == 7:
    print("Conversão de Celsius para RØmer")
    Celsius = float(input("Digite a temperatura:"))
    RØmer = (Celsius * 21 / 40) + 7.5

    print("A conversão de Celsius para RØmer é: ", round(RØmer, 7), "Rø")


elif opcao == 8:
    print("Conversão de RØmer para Celsius")
    RØmer = float(input("Digite a temperatura:"))
    Celsius = (RØmer - 7.5) * 40 / 21

    print("A conversão de RØmer para Celsius é: ", round(Celsius, 8), "°C")


elif opcao == 9:
    print("Conversão de Celsius para Newton")
    celsius = float(input("Digite a temperatura:"))
    Newton = celsius * 0.33
    print("A conversão de Celsius para Newton é: ", round(Newton, 9), "N")


elif opcao == 10:
    print("Conversão de Newton para Celsius")
    Newton = float(input("Digite a temperatura:"))
    Celsius = Newton * (100 / 33)

    print("A conversão de Newton para Celsius é: ", round(Celsius, 10), "°C")


elif opcao == 11:
    print("Conversão de Celsius para Delisle ")
    Celsius = float(input("Digite a temperatura:"))
    Delisle = (100 - Celsius) * 1.5

    print("A conversão de Celsius para Delisle é: ", round(Delisle , 11), "D")


elif opcao == 12:
    print("Conversão de Delisle para Celsius")
    Delisle = float(input("Digite a temperatura:"))
    Celsius =  100 - (Delisle * 2 / 3)

    print("A conversão de Delisle para Celsius é: ", round(Celsius, 12), "°C")


elif opcao == 13:
    print("Conversão de Celsius para Réaumur ")
    Celsius = float(input("Digite a temperatura:"))
    Réaumur = Celsius * 0.8

    print("A conversão de Celsius para Réaumur é: ", round(Réaumur, 13), "R")


elif opcao == 14:
    print("Conversão de Réaumur para Celsius")
    Réaumur = float(input("Digite a temperatura:"))
    Celsius = Réaumur * 1.25

    print("A conversão de Réaumur para Celsius é: ", round(Celsius, 14), "°C")


elif opcao == 15:
    print("Conversão de Celsius para Rankine")
    Celsius = float(input("Digite a temperatura:"))
    Rankine = (Celsius * 9 / 5) + 491.67

    print("A conversão de Celsius para Rankine é: ", round(Rankine, 2), "Ra")


elif opcao == 16:
    print("Conversão de Rankine para Celsius")
    Rankine = float(input("Digite a temperatura:"))
    Celsius = (Rankine - 491.67) * 5 / 9

    print("A conversão de Rankine para Celsius é: ", round(Celsius, 2), "°C")


else: 
    print("Digite uma das opções para ser feita a conversao!")
