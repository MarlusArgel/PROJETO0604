from typing import List, Optional
from domain.models import Aluno, Curso
from repositories.repositories import aluno_repo, curso_repo



def criar_aluno_service(nome: str, email: str) -> Aluno:
    return aluno_repo.save(nome, email)

def listar_alunos_service() -> List[Aluno]:
    return aluno_repo.list_all()

def criar_curso_service(codigo: int, titulo: str, preco: float, tipo: int, desconto_percentual: float = 0) -> Curso:
    curso = Curso(codigo=codigo, titulo=titulo, preco=preco, tipo=tipo, desconto_percentual=desconto_percentual)
    return curso_repo.save(curso)

def listar_cursos_service() -> List[Curso]:
    return curso_repo.list_all()

def buscar_curso_service(codigo: int) -> Optional[Curso]:
    return curso_repo.find_by_codigo(codigo)

def atualizar_preco_service(codigo: int, novo_preco: float) -> Optional[Curso]:
    return curso_repo.update_preco(codigo, novo_preco)
