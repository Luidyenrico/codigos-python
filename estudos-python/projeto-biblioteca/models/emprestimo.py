from dataclasses import dataclass
from models.livro import Livro
from models.membro import Membro
from models.enums import StatusEmprestimo

@dataclass
class Emprestimo():

    id: str
    livro: Livro
    membro: Membro
    status: StatusEmprestimo = StatusEmprestimo.ATIVO