from typing import Protocol
from models.livro import Livro

class RepositorioLivros(Protocol):
    def salvar(self, livro: Livro) -> None:
        ...

    def buscar(self, id: str) -> Livro:
        ...
