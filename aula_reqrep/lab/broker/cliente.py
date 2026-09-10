import zmq


def enviar(socket, operacao, **dados):
    socket.send_json({"operacao": operacao, **dados})
    return socket.recv_json()


def exibir_tarefas(tarefas):
    if not tarefas:
        print("Nenhuma tarefa cadastrada.")
        return

    for tarefa in tarefas:
        print(f"{tarefa['id']}. {tarefa['descricao']}")


context = zmq.Context()
socket = context.socket(zmq.REQ)
socket.connect("tcp://broker:5555")

try:
    while True:
        print("\n1 - Adicionar tarefa")
        print("2 - Remover tarefa")
        print("3 - Listar tarefas")
        print("0 - Sair")
        opcao = input("Escolha uma opcao: ").strip()

        if opcao == "1":
            descricao = input("Descricao da tarefa: ").strip()
            if not descricao:
                print("A descricao nao pode ser vazia.")
                continue
            resposta = enviar(socket, "adicionar", descricao=descricao)
            print(resposta["mensagem"])
        elif opcao == "2":
            try:
                tarefa_id = int(input("ID da tarefa: ").strip())
            except ValueError:
                print("Informe um ID numerico.")
                continue
            resposta = enviar(socket, "remover", id=tarefa_id)
            print(resposta["mensagem"])
        elif opcao == "3":
            resposta = enviar(socket, "listar")
            exibir_tarefas(resposta["tarefas"])
        elif opcao == "0":
            print("Cliente encerrado.")
            break
        else:
            print("Opcao invalida.")
finally:
    socket.close()
    context.term()
