from repositories.protocol import RepositorioLivros
from models.livro import Livro
from models.emprestimo import Emprestimo
from models.membro import Membro
from models.enums import StatusEmprestimo
from services.transacao import TransacaoEmprestimo
import uuid

class Biblioteca: 
    def __init__(self, repositorio: RepositorioLivros):
        self.repositorio = repositorio
        self.emprestimos = {}

    def cadastrar_livro(self, livro: Livro) -> None:
        self.repositorio.salvar(livro)

    def consultar_livro(self, id: str) -> Livro | None:
        return self.repositorio.buscar(id)

    def emprestar_livro(self, id_livro: str, membro: Membro) -> Emprestimo | None:
        if livro := self.repositorio.buscar(id_livro):
            if livro.disponivel:
                with TransacaoEmprestimo(livro):
                    livro.disponivel = False
                    emprestimo = Emprestimo(id=str(uuid.uuid4()),livro=livro, membro=membro)
                    self.emprestimos[emprestimo.id] = emprestimo
                    return emprestimo
        return None

    def devolver_livro(self, id_emprestimo: str) -> bool:
        if emprestimo := self.emprestimos.get(id_emprestimo):
            if emprestimo.status == StatusEmprestimo.ATIVO:
                emprestimo.livro.disponivel = True
                emprestimo.status = StatusEmprestimo.DEVOLVIDO            
                return True
        return False


