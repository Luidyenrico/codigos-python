from models.livro import Livro

class RepositorioMemoria:

    def __init__(self):
        self.livros = {}

    def salvar(self, livro: Livro) -> None:
        self.livros[livro.id] = livro

    def buscar(self, id: str) -> Livro | None:
        return self.livros.get(id)