
print("Este é o conversor de temperaturas")
print("Digite a opção que vc deseja:")
print("1- Fahrenheit para Celcius")
print("2- Celcius para Fahrenheit")
print("3- Kelvin para Celcius")
print("4- Celcius para Kelvin")
print("5- Fahrenheit para Kelvin")
print("6- Kelvin para Fahrenheit")
print("7- Celcius para RØmer")
print("8- RØmer para Celcius")
print("9- Celcius para Newton")
print("10- Newton para Celcius")

opcao = float(input("Opção:"))

if opcao == 1: 
    print("Conversão de Fahrenheit para Celcius")
    fahrenheit = float(input("Digite a temperatura:"))
    celcius = ((fahrenheit -32) * 5) / 9

    print("A conversão Fahrenheit para Celcius é: ", celcius,"°C")


elif opcao == 2:
    print("Conversão de Celsius para Fahrenheit")
    celsius = float(input("Digite a temperatura:"))
    fahrenheit = (celsius * 9) / 5 + 32

    print("A conversão Celsius para Fahrenheit é: ", round(fahrenheit, 2), "°F")


elif opcao == 3:
    print("Conversão de Kelvin para Celcius")
    kelvin = float(input("Digite a temperatura:"))
    celcius = kelvin - 273.15

    print("A conversão Kelvin para Celcius é: ", round(celcius, 3), "°C")


elif opcao == 4:
    print("Conversão de Celcius para Kelvin")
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
    print("Conversão de Celsius  para RØmer")
    Celsius  = float(input("Digite a temperatura:"))
    RØmer = (Celsius * 21 / 40) + 7.5

    print("A conversão de Celsius  para RØmer é: ", round(RØmer, 7), "Rø")


elif opcao == 8:
    print("Conversão de RØmer para Celsius ")
    RØmer = float(input("Digite a temperatura:"))
    Celsius = (RØmer - 7.5) * 40 / 21

    print("A conversão de RØmer para Celsius  é: ", round(Celsius , 8), "°C")


elif opcao == 9:
    print("Conversão de Celcius para Newton ")
    celcius = float(input("Digite a temperatura:"))
    Newton = celcius * 0.33
    print("A conversão de Celcius para Newton é: ", round(Newton , 9), "°C")


elif opcao == 10:
    print("Conversão de Newton para Celsius ")
    Newton = float(input("Digite a temperatura:"))
    Celsius = Newton * (100 / 33)

    print("A conversão de Newton para Celsius é: ", round(Celsius , 10), "°C")

    
else: 
    print("Digite uma das opções para ser feita a conversao!")
