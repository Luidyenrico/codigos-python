from fastapi import FastAPI
import uvicorn

app = FastAPI(
    title="Meu Primeiro App com FastAPI",
    description="Este é um exemplo simples de uma aplicação FastAPI.",
    version="1.0.0",
    contact={
        "name": "Luidy lindo gostoso",
        "email": "luidy.efc",
        "url": "https://luidyenrico.com.br"
    }
)

@app.get("/")
def read_root():
    return {"Hello": "Woooooooooooooooorld"}

@app.get("/items/{item_id}")
def read_item(item_id: str):
    return {"message": f"Você está acessando o item com ID: {item_id}"}

@app.get("/users/{user_id}/items/{item_id}")
def read_user_item(user_id: str, item_id: str):
    return {"message": f"Usuário {user_id} está acessando o item {item_id}"}

if __name__ == "__main__":
    uvicorn.run("exemplo1:app", host="0.0.0.0", port=8000, reload=True)