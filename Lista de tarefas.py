tarefas = []  # lista começa vazia

while True:
    print("\n=== To-do List ===")
    print("1 - Adicionar tarefa")
    print("2 - Ver tarefas")
    print("3 - Remover tarefa")
    print("4 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        tarefa = input("Nome da tarefa: ")
        tarefas.append(tarefa)
        print(f"Tarefa '{tarefa}' adicionada!")

    elif opcao == "2":
        if len(tarefas) == 0:
            print("Nenhuma tarefa cadastrada.")
        else:
            print("\nSuas tarefas:")
            for i, tarefa in enumerate(tarefas, 1):
                print(f"  {i}. {tarefa}")

    elif opcao == "3":
        if len(tarefas) == 0:
            print("Nenhuma tarefa para remover.")
        else:
            for i, tarefa in enumerate(tarefas, 1):
                print(f"  {i}. {tarefa}")
            num = int(input("Número da tarefa: ")) - 1
            if 0 <= num < len(tarefas):
                removida = tarefas.pop(num)
                print(f"Tarefa '{removida}' removida!")
            else:
                print("Número inválido!")

    elif opcao == "4":
        print("Até logo!")
        break