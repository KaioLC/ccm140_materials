from fastapi import FastAPI
from pydantic   import BaseModel    

app = FastAPI()

counter = 0

#@app.get("/")
#async def root():
#    return {"message": "hello world"}

@app.get("/count")
def get_count():
    global counter
    counter += 1
    return counter


# imprime Hello, world
@app.get("/hello")
def hello_world():
    return "Hello, world"


# imprime Hello, nome colocado no endpoint
@app.get("/hello/{name}")
def hello(name):
    return f"Hello, {name}"


# imprime hello e o parameter definido (World)
@app.get("/hello/")
def hello(parameter = "World"):
    return f"Hello, {parameter}"

class Pessoa(BaseModel):
    nome: str
    sobrenome: str
    idade: int

@app.post("/pessoa/")
def criar_pessoa(pessoa: Pessoa):
    return pessoa


####### ------------------------------- ######


tarefas = list()

class Tarefa(BaseModel):
    tarefa: str
    prioridade: int
    feito: bool

# o endpoint "/" retorna as tarefas (get)
@app.get("/")
def root():
    return tarefas


# o endpoint retorna a função especifica da posição escolhida (get)
@app.get("/tarefa/{pos}")
def get_tarefa(pos: int):
    return tarefas[pos]

# adiciona tarefas (post)
@app.post("/adicionar/")
def criar_tarefa(tarefa: Tarefa):
    tarefa.feito = False
    tarefas.append(tarefa)
    return len(tarefas)

# atualiza a tarefa para feita
@app.put("/feito/{pos}")
def marcar_feito(pos: int):
    tarefas[pos].feito = True
    return tarefas[pos]


# exclui a tarefa
@app.delete("/deletar/{pos}")
def deletar_tarefa(pos: int):
    tarefa = tarefas.pop(pos)
    return tarefa