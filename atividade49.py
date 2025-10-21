# Controle de Tarefas de Desenvolvimento
# Peça ao usuário quantas tarefas ele precisa realizar hoje.
# Com um for, exiba “Tarefa X concluída” até todas estarem finalizadas.
# Solicita ao usuário a quantidade de tarefas
try:
    num_tarefas = int(input("Quantas tarefas você precisa realizar hoje? "))
    if num_tarefas <= 0:
        print("Nenhuma tarefa para hoje. Aproveite o dia!")
    else:
        for i in range(num_tarefas):
            print(f"Tarefa {i + 1} concluída!")
except ValueError:
    print("Entrada inválida. Por favor, digite um número inteiro.")
