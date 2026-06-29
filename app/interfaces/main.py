from fastapi import FastAPI
from app.interfaces.api.task_controller import router
from app.infra.db.database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API de Biometria",
    description="API para cadastro de usuários e validação biométrica"
)

app.include_router(router)
