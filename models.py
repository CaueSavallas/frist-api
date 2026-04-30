from pydantic import BaseModel

class Usuario(BaseModel):
    id: int
    nome: str
    email: str
    idade: int

banco_de_dados = [
    Usuario(id=1, nome="João", email="joao@example.com", idade=30),
    Usuario(id=2, nome="Maria", email="maria@example.com", idade=25)
    ]