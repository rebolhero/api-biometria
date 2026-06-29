from typing import List, Optional
from sqlalchemy.orm import Session
from app.domain.task import User
from app.domain.taskupdate import UserCreate
from app.infra.db.models import UserModel
from app.infra.db.database import SessionLocal
import uuid

class UserRepository:
    def __init__(self, db_session: Session = None):
        self.db = db_session or SessionLocal()

    def _to_domain(self, user_model: UserModel) -> User:
        return User(
            id=user_model.id,
            name=user_model.name,
            document=user_model.document,
            status=user_model.status,
            created_at=user_model.created_at
        )

    def get_all(self) -> List[User]:
        db_users = self.db.query(UserModel).all()
        return [self._to_domain(user) for user in db_users]

    def get_by_id(self, user_id: str) -> Optional[User]:
        user_model = self.db.query(UserModel).filter(UserModel.id == user_id).first()
        if user_model:
            return self._to_domain(user_model)
        return None

    def get_by_document(self, document: str) -> Optional[User]:
        user_model = self.db.query(UserModel).filter(UserModel.document == document).first()
        if user_model:
            return self._to_domain(user_model)
        return None

    def create(self, user_create: UserCreate) -> User:
        if self.get_by_document(user_create.document):
            raise ValueError("Documento já cadastrado")

        user_id = str(uuid.uuid4())
        db_user = UserModel(
            id=user_id,
            name=user_create.name,
            document=user_create.document,
            status="PENDING"
        )
        self.db.add(db_user)
        self.db.commit()
        self.db.refresh(db_user)
        return self._to_domain(db_user)

    def validate(self, user_id: str) -> Optional[User]:
        user_model = self.db.query(UserModel).filter(UserModel.id == user_id).first()
        if not user_model:
            return None

        if user_model.status != "PENDING":
            raise ValueError("Usuário já validado")

        user_model.status = "APPROVED"
        self.db.commit()
        self.db.refresh(user_model)
        return self._to_domain(user_model)
