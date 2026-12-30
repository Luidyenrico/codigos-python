from models.livro import Livro

class TransacaoEmprestimo:

    def __init__(self, livro: Livro):
        self.livro = livro
        self.estado_anterior = livro.disponivel


    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        if exc_type is not None:
            self.livro.disponivel = self.estado_anterior