from enum import Enum

class StatusEmprestimo(Enum):

    ATIVO = "ativo"
    DEVOLVIDO = "devolvido"
    ATRASADO = "atrasado"