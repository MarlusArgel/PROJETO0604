from fastapi import APIRouter, HTTPException
from typing import List

from schemas.schemas import AlunoCreate, AlunoResponse, CursoCreate, CursoResponse, PrecoUpdate
from services import services

router = APIRouter()

@router.post("/alunos", response_model=AlunoResponse)
def post_aluno(aluno: AlunoCreate):
    return services.criar_aluno_service(aluno.nome, aluno.email)

@router.get("/alunos", response_model=List[AlunoResponse])
def get_alunos():
    return services.listar_alunos_service()

@router.post("/cursos", response_model=CursoResponse)
def post_curso(curso: CursoCreate):
    novo_curso = services.criar_curso_service(
        codigo=curso.codigo,
        titulo=curso.titulo,
        preco=curso.preco,
        tipo=curso.tipo,
        desconto_percentual=curso.desconto_percentual
    )
    return {
        **novo_curso.__dict__,
        "preco_final": novo_curso.preco_final()
    }

@router.get("/cursos", response_model=List[CursoResponse])
def get_cursos():
    cursos = services.listar_cursos_service()
    return [
        {**c.__dict__, "preco_final": c.preco_final()}
        for c in cursos
    ]

@router.get("/cursos/{codigo}", response_model=CursoResponse)
def get_curso(codigo: int):
    curso = services.buscar_curso_service(codigo)
    if not curso:
        raise HTTPException(status_code=404, detail="Curso não encontrado")
    return {
        **curso.__dict__,
        "preco_final": curso.preco_final()
    }

@router.put("/cursos/{codigo}/preco", response_model=CursoResponse)
def put_preco(codigo: int, preco_data: PrecoUpdate):
    curso = services.atualizar_preco_service(codigo, preco_data.novo_preco)
    if not curso:
        raise HTTPException(status_code=404, detail="Curso não encontrado")
    return {
        **curso.__dict__,
        "preco_final": curso.preco_final()
    }

@router.get("/cursos/{codigo}/preco-final")
def get_preco_final(codigo: int):
    curso = services.buscar_curso_service(codigo)
    if not curso:
        raise HTTPException(status_code=404, detail="Curso não encontrado")
    return {"preco_final": curso.preco_final()}

@router.get("/cursos/{codigo}/detalhado")
def get_curso_detalhado(codigo: int):
    curso = services.buscar_curso_service(codigo)
    if not curso:
        raise HTTPException(status_code=404, detail="Curso não encontrado")
    
    tipo_formatado = "Gratuito" if curso.tipo == 1 else "Pago"
    
    return {
        "dados_do_curso": {
            "codigo": curso.codigo,
            "titulo": curso.titulo
        },
        "preco_original": curso.preco,
        "preco_final_calculado": curso.preco_final(),
        "tipo_do_curso_formatado": tipo_formatado
    }
