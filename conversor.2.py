

print("Este é o conversor de temperaturas")
print("Digite a opção que vc deseja:")
print("1- Fahrenheit para Celcius")
print("2- Celcius para Fahrenheit")

opcao = float(input())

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

else: 
    print("Digite uma das opções para ser feita a conversao!")
