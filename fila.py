
fila = [0] * 5 # criar fila com 5 posições
inicio = 0
fim = 0

print("===== SISTEMA DA FILA =====")

while True:
    print()
    print("1. Adicionar pessoa na lista")
    print("2. Retirar pessoa da lista")
    print("3. Mostrar a fila")
    print("4. Sair")

    opcao = int(input("Escolha uma das opções: "))
    print()

    if opcao == 1:
        if fim < 5:
            nome = input("Digite o nome da pessoa: ")
            fila[fim] = nome # adiciona um valor na proxima posição
            fim += 1
            print()
            print(nome,", foi adicionado(a) na fila!")
        else:
            print("Fila completa!")

    elif opcao == 2:
        if inicio < fim: # analisa pra ver ha algum nome na lista
            print("Removido:", fila[inicio]) # indica que o primeiro nome da fila vai ser removido
            inicio += 1
        else:
            print("A fila está vazia!")

    elif opcao == 3:
        if inicio < fim:
            print("===== FILA =====")
            print()

            for i in range(inicio, fim): # mostra tudo oq tem na fila
                print(f"{i + 1} - {fila[i]}")

        else:
            print("A fila esta vazia!")

    elif opcao == 4:
        print("Saindo...")
        break
