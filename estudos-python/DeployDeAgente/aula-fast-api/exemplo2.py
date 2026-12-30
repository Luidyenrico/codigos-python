# Conta corrente bancaria simples usando FastAPI
from fastapi import FastAPI
import uvicorn
from pydantic import BaseModel, Field

# Inicializa a FastAPI
app = FastAPI(
    title="API de Conta Corrente Bancária",
    description="Uma API simples para gerenciar contas correntes bancárias.",
    version="1.0.0")

# Adicionar clientes
db_clientes = {
    1: {"nome": "Luidy", "saldo": 1000.0},
    2: {"nome": "Enrico", "saldo": 2500.0},
    3: {"nome": "Fernando", "saldo": 300.0},
    4: {"nome": "Maria", "saldo": 5000.0},
    5: {"nome": "João", "saldo": 150.0},
    6: {"nome": "Ana", "saldo": 750.0},
}

# criar uma classe para as movimentações (saque e deposito) 
class Movimentacao(BaseModel):
    cliente: str = Field(..., description="Nome do cliente")
    valor: float = Field(..., gt=0, description="Valor da movimentação deve ser maior que zero")

# criar um endpoint HOME (raiz)
@app.get("/")
def read_root():
    return {"message": "Bem-vindo à API de Conta Corrente Bancária!"}

# criar um endpoint para consultar saldo
@app.post("/saldo/{cliente_nome}")
def consultar_saldo(cliente_nome: str):
    cliente_id = None
    for id, info in db_clientes.items():
        if info["nome"] == cliente_nome:
            cliente_id = id
            break
    if cliente_id is None:
        return {"error": "Cliente não encontrado"}
    return {"message": f"Saldo do cliente {db_clientes[cliente_id]['nome']} é {db_clientes[cliente_id]['saldo']}"}

# criar um endpoint para realizar saques
@app.post("/saque")
def realizar_saque(movimentacao: Movimentacao):
    cliente_id = None
    for id, info in db_clientes.items():
        if info["nome"] == movimentacao.cliente:
            cliente_id = id
            break
    if cliente_id is None:
        return {"error": "Cliente não encontrado"}
    if db_clientes[cliente_id]["saldo"] < movimentacao.valor:
        return {"error": "Saldo insuficiente"}
    db_clientes[cliente_id]["saldo"] -= movimentacao.valor
    return {"message": f"Saque de {movimentacao.valor} realizado para o cliente {movimentacao.cliente}. Novo saldo: {db_clientes[cliente_id]['saldo']}"}


# criar um endpoint para realizar deposito

# RUN -----------------------
if __name__ == "__main__":
    uvicorn.run("exemplo2:app", host="0.0.0.0", port=8000, reload=True)