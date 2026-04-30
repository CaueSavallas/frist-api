from fastapi import FastAPI
from models import banco_de_dados, Usuario

app = FastAPI()

@app.get("/")
async def users():
    usuarios = []
    for usuario in banco_de_dados: 
        usuarios.append({"id": usuario.id, "nome": usuario.nome, "email": usuario.email, "idade": usuario.idade})
    return usuarios

@app.get("/usuarios/{usuario_id}")
async def read_usuario(usuario_id: int):
    usuario = next((u for u in banco_de_dados if u.id == usuario_id), None)
    if not usuario:
        return {"error": "Usuário não encontrado"}
    return usuario

@app.post("/usuarios/")
async def create_usuario(usuario: Usuario):
    banco_de_dados.append(usuario)
    return {"message": "Usuário criado com sucesso", "usuario": usuario}


@app.put("/usuarios/{usuario_id}")
async def update_usuario(usuario_id: int, usuario: Usuario):
    for i, u in enumerate(banco_de_dados):
        if u.id == usuario_id:
            banco_de_dados[i] = usuario
            return {"message": "Usuário atualizado com sucesso", "usuario": usuario}
    return {"error": "Usuário não encontrado"}


@app.delete("/usuarios/{usuario_id}")
async def delete_usuario(usuario_id: int):   
    for i, u in enumerate(banco_de_dados):
        if u.id == usuario_id:
            del banco_de_dados[i]
            return {"message": "Usuário deletado com sucesso"}
    return {"error": "Usuário não encontrado"}