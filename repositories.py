from typing import List, Optional
from domain.models import Aluno, Curso


class AlunoRepository:
    def __init__(self):
        self._alunos: List[Aluno] = []
        self._proximo_id = 1

    def save(self, nome: str, email: str) -> Aluno:

        aluno = Aluno(id=self._proximo_id, nome=nome, email=email)
        self._alunos.append(aluno)
        self._proximo_id += 1
        return aluno

    def list_all(self) -> List[Aluno]:
        return self._alunos

class CursoRepository:
    def __init__(self):
        self._cursos: List[Curso] = []

    def save(self, curso: Curso) -> Curso:
        self._cursos.append(curso)
        return curso

    def list_all(self) -> List[Curso]:
        return self._cursos

    def find_by_codigo(self, codigo: int) -> Optional[Curso]:
        for curso in self._cursos:
            if curso.codigo == codigo:
                return curso
        return None

    def update_preco(self, codigo: int, novo_preco: float) -> Optional[Curso]:
        curso = self.find_by_codigo(codigo)
        if curso:
            curso.preco = novo_preco
            return curso
        return None

aluno_repo = AlunoRepository()
curso_repo = CursoRepository()
