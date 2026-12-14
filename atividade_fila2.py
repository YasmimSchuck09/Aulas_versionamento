print("===== SISTEMA TIME-SHARING =====")

clock = int(input("Digite o clock do processador em ms:"))

job1 = int(input("Digite o tempo de duração do Job1 (ms):"))
job2 = int(input("Digite o tempo de duração do Job2 (ms):"))

tempo_restante1 = job1
tempo_restante2 = job2

while tempo_restante1 > 0 or tempo_restante2 > 0:

    #processamento do job1
    if tempo_restante1 > 0:
        tempo_executado = min(clock, tempo_restante1) # define quanto tempo o job1 utilizará o CPU

        print ("\nJob1 está no CPU sendo executado")
        print("Tempo executado: ", tempo_executado, "ms")

        tempo_restante1 = tempo_restante1 - tempo_executado # determina quanto tempo o jo1 ainda tem para ser executado

        print("O tempo restante do Job1 é: ", tempo_restante1, "ms")

        if tempo_restante1 == 0:
            print("Job1 finalizado!")


    #processamento do job2
    if tempo_restante2 > 0:
        tempo_executado = min(clock, tempo_restante2)

        print("\nJob2 está no CPU sendo executado")
        print("Tempo executado: ", tempo_executado, "ms")

        tempo_restante2 = tempo_restante2 - tempo_executado # determina quanto tempo o job2 ainda tem para ser executado
        
        print("O tempo restante do Job2 é: ", tempo_restante2, "ms")

        if tempo_restante2 == 0:
            print("Job2 finalizado!")

print("\n===== PROCESSAMENTO DO JOB COMCLUIDO =====")