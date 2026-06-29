import pytest
from app.domain.taskupdate import UserCreate
from app.usecases.task_usecase import UserUseCase

class FakeUserRepository:
    def __init__(self):
        self.users = {}

    def get_all(self):
        return list(self.users.values())

    def get_by_id(self, user_id):
        return self.users.get(user_id)

    def create(self, user_create):
        user = type('User', (), {
            'id': str(len(self.users) + 1),
            'name': user_create.name,
            'document': user_create.document,
            'status': 'PENDING',
            'created_at': None
        })()
        self.users[user.id] = user
        return user

    def validate(self, user_id):
        user = self.users.get(user_id)
        if not user:
            return None
        if user.status != 'PENDING':
            raise ValueError('Usuário já validado')
        user.status = 'APPROVED'
        return user

@pytest.fixture
def usecase():
    repo = FakeUserRepository()
    return UserUseCase(repo)


def test_create_user(usecase):
    created = usecase.create_user(UserCreate(name="João", document="123456789"))
    assert created.name == "João"
    assert created.status == "PENDING"


def test_get_users(usecase):
    usecase.create_user(UserCreate(name="João", document="123456789"))
    users = usecase.get_users()
    assert len(users) == 1


def test_get_user_by_id(usecase):
    created = usecase.create_user(UserCreate(name="João", document="123456789"))
    found = usecase.get_user_by_id(created.id)
    assert found is not None
    assert found.id == created.id


def test_validate_user(usecase):
    created = usecase.create_user(UserCreate(name="João", document="123456789"))
    validated = usecase.validate_user(created.id)
    assert validated.status == "APPROVED"


def test_validate_user_already_validated(usecase):
    created = usecase.create_user(UserCreate(name="João", document="123456789"))
    usecase.validate_user(created.id)
    with pytest.raises(ValueError):
        usecase.validate_user(created.id)


def test_validate_nonexistent_user(usecase):
    result = usecase.validate_user("nonexistent-id")
    assert result is None
