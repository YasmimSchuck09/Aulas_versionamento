print("===== TIME-SHARING =====")

clock = int(input("Digite o clock do processador em ms:"))
job = int(input("Digite a quantidade de tarefas para serem executadas:"))

jobs = [] # cria uma lista para armazenar os tmepos dos jobs

for i in range(job): # determina quantas vexes o codigo vai repedir (range)
    tempo_duracao = int(input(f"Digite o tempo de duração da tarefa {i + 1} (ms):")) # de acordo com a quant. q o usuario informar vai aparecer o numero
    jobs.append(tempo_duracao)

while any(tempo > 0 for tempo in jobs): # define q deve manter o programa executando enquanto existir pelo menos q job nao terminado 

    for i in range(job):
        if jobs[i] > 0: # aqui verificamos se ainda tem tempo para ser executado
            
            tempo_executado = min(clock, jobs[i]) # min = identifica o menor valor entre numeros

            print(f"\nJob {i + 1} está no CPU")
            print("Tempo executado:", tempo_executado, "ms")

        jobs[i] = jobs[i] - tempo_executado
        print("Tempo restante:", jobs[i], "ms")

    if jobs[i] == 0:
        print(f"Job {i + 1} finalizado!")

print("\n===== TODOS OS JOBS FORAM FINALIZADOS =====")