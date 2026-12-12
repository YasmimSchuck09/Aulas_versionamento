
fila = [0] * 5 # criar fila normal com 5 posições
fila_prioritaria = [0] * 5 # criar fila prioritaria com 5 posições

inicio = 0 # fila normal
fim = 0

inicio_prioritaria = 0 # fila prioritaria
fim_prioritaria = 0

print("===== SISTEMA DA FILA =====")

while True: # opcoes dada ao usuario
    print()
    print("1. Adicionar pessoa na lista")
    print("2. Retirar pessoa da lista")
    print("3. Mostrar a fila")
    print("4. Sair")

    opcao = int(input("Escolha uma das opções: "))
    print()

    if opcao == 1:
        nome = input("Digite o nome da pessoa: ")
        prioridade = input("A pessoa possui prioridade? (s/n): ")

        if prioridade == "s":
            if fim_prioritaria < 5:
                fila_prioritaria[fim_prioritaria] = nome
                fim_prioritaria += 1
                print()
                print(nome, ", foi adicionado(a) na fila prioritária!")
            else:
                print("Fila prioritária completa!")

        else:
            if fim < 5:
                fila[fim] = nome # adiciona um valor na proxima posição
                fim += 1
                print()
                print(nome, ", foi adicionado(a) na fila normal!")
            else:
                print("Fila normal completa!")

    elif opcao == 2:
        if inicio_prioritaria < fim_prioritaria:
            print("Removido da fila prioritária:", fila_prioritaria[inicio_prioritaria])
            inicio_prioritaria += 1

        elif inicio < fim: # analisa pra ver ha algum nome na lista
            print("Removido da fila normal:", fila[inicio]) # indica que o primeiro nome da fila vai ser removido
            inicio += 1

        else:
            print("As filas estão vazias!")

    elif opcao == 3:
        print("===== FILA PRIORITÁRIA =====")
        print()

        if inicio_prioritaria < fim_prioritaria:
            for i in range(inicio_prioritaria, fim_prioritaria):
                print(f"{i + 1} - {fila_prioritaria[i]}")
        else:
            print("A fila prioritária está vazia!")

        print()
        print("===== FILA NORMAL =====")
        print()

        if inicio < fim:
            for i in range(inicio, fim): # mostra tudo oq tem na fila
                print(f"{i + 1} - {fila[i]}")
        else:
            print("A fila normal está vazia!")

    elif opcao == 4:
        print("Saindo...")
        break
