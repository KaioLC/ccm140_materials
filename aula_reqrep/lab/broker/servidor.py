import zmq


def responder(mensagem, tarefas):
    operacao = mensagem.get("operacao")

    if operacao == "adicionar":
        descricao = mensagem.get("descricao", "").strip()
        if not descricao:
            return {"sucesso": False, "mensagem": "A descricao nao pode ser vazia."}

        tarefa = {"id": tarefas["proximo_id"], "descricao": descricao}
        tarefas["itens"].append(tarefa)
        tarefas["proximo_id"] += 1
        return {"sucesso": True, "mensagem": f"Tarefa {tarefa['id']} adicionada."}

    if operacao == "remover":
        tarefa_id = mensagem.get("id")
        for indice, tarefa in enumerate(tarefas["itens"]):
            if tarefa["id"] == tarefa_id:
                tarefas["itens"].pop(indice)
                return {"sucesso": True, "mensagem": f"Tarefa {tarefa_id} removida."}
        return {"sucesso": False, "mensagem": "Tarefa nao encontrada."}

    if operacao == "listar":
        return {"sucesso": True, "tarefas": tarefas["itens"]}

    return {"sucesso": False, "mensagem": "Operacao desconhecida."}


context = zmq.Context()
socket = context.socket(zmq.REP)
socket.connect("tcp://broker:5556")
tarefas = {"itens": [], "proximo_id": 1}

while True:
    mensagem = socket.recv_json()
    resposta = responder(mensagem, tarefas)
    print(f"Operacao recebida: {mensagem.get('operacao')}", flush=True)
    socket.send_json(resposta)

