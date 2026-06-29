from typing import List, Optional
from app.domain.task import User
from app.domain.taskupdate import UserCreate
from app.infra.db.repositories import UserRepository

class UserUseCase:
    def __init__(self, repository: UserRepository):
        self.repository = repository

    def get_users(self) -> List[User]:
        return self.repository.get_all()

    def get_user_by_id(self, user_id: str) -> Optional[User]:
        return self.repository.get_by_id(user_id)

    def create_user(self, user_create: UserCreate) -> User:
        return self.repository.create(user_create)

    def validate_user(self, user_id: str) -> Optional[User]:
        return self.repository.validate(user_id)
