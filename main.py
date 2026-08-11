from fastapi import FastAPI, status, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from schemas.usuario import UsuarioResponse, UsuarioCreate, UsuarioUpdate
from database import get_db, Base, engine
from models.usuario import Usuario

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.post(
    "/usuarios",
    response_model=UsuarioResponse,
    status_code=status.HTTP_201_CREATED
)
def criar_usuario(
    usuario_enviado: UsuarioCreate,
    db: Session = Depends(get_db)
):
    db_usuario = db.query(Usuario).filter(
        Usuario.email == usuario_enviado.email
    ).first()

    if db_usuario:
        raise HTTPException(
            status_code=400,
            detail="Já existe um usuário com esse email!"
        )

    novo_usuario = Usuario(
        **usuario_enviado.model_dump()
        )
    db.add(novo_usuario)
    db.commit
    db.refresh(novo_usuario)

    return novo_usuario

@app.get(
    "/usuarios",
    response_model=List[UsuarioResponse]
)
def listar_usuarios(db: Session = Depends(get_db)):
    return db.query(Usuario).all()

@app.get(
    "/usuarios/{id}",
    response_model=UsuarioResponse
)
def buscar_usuario(
    id: int,
    db: Session = Depends(get_db)
):
    usuario = db.query(Usuario).filter(
        Usuario.id == id
    ).first()

    if not usuario:
        raise HTTPException(
            status_code=404,
            detail="Usuario não encontrado!"
        )
    return usuario

@app.put(
    "/usuarios/{id}",
    response_model=UsuarioResponse
)
def atualizar_usuario(
    id: int,
    usuario_enviado: UsuarioUpdate,
    db: Session = Depends(get_db)
):
    usuario = db.query(Usuario).filter(
        Usuario.id == id
    ).first()

    if not usuario:
        raise HTTPException(
            status_code = 404,
            detail='Usuario não encontrado!'
        )
    
    usuario_atualizado = usuario_enviado.model_dump(
        exclude_unset=True
    )

    for chave, valor in usuario_atualizado.items():
        setattr(usuario, chave, valor)

    db.commit()
    db.refresh(usuario)

    return usuario

@app.delete(
    "/usuarios/{id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def deletar_usuario(
    id: int,
    db: Session = Depends(get_db)
):
    usuario = db.query(Usuario).filter(
        Usuario.id == id
    ).first()

    if not usuario:
        raise HTTPException(
            status_code = 404,
            detail='Usuario não encontrado!'
        )
    db.delete(usuario)
    db.commit()
    
    return None