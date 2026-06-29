from fastapi import APIRouter, HTTPException
from typing import List
from app.domain.task import User
from app.domain.taskupdate import UserCreate
from app.usecases.task_usecase import UserUseCase
from app.infra.db.repositories import UserRepository

router = APIRouter()
usecase = UserUseCase(UserRepository())

@router.post("/users", response_model=User, summary="Criar usuário", description="Cria um novo usuário para validação de biometria")
def create_user(user_create: UserCreate):
    try:
        return usecase.create_user(user_create)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

@router.get("/users", response_model=List[User], summary="Listar usuários", description="Retorna uma lista de todos os usuários cadastrados")
def get_users():
    return usecase.get_users()

@router.get("/users/{user_id}", response_model=User, summary="Buscar usuário por ID", description="Retorna um usuário pelo seu ID")
def get_user_by_id(user_id: str):
    user = usecase.get_user_by_id(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")
    return user

@router.post("/users/{user_id}/validate", response_model=User, summary="Validar biometria", description="Valida a biometria de um usuário")
def validate_user(user_id: str):
    try:
        user = usecase.validate_user(user_id)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    if not user:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")
    return user

