import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.infra.db.models import Base, UserModel
from app.domain.taskupdate import UserCreate
from app.infra.db.repositories import UserRepository

@pytest.fixture
def db_session():
    engine = create_engine('sqlite:///:memory:')
    Base.metadata.create_all(bind=engine)
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    db = SessionLocal()
    yield db
    db.close()

@pytest.fixture
def repo(db_session):
    return UserRepository(db_session)

def test_create_user(repo):
    user = UserCreate(name="João", document="123456789")
    created = repo.create(user)
    assert created.id is not None
    assert created.name == "João"
    assert created.status == "PENDING"


def test_create_user_duplicate_document(repo):
    repo.create(UserCreate(name="João", document="123456789"))
    with pytest.raises(ValueError):
        repo.create(UserCreate(name="Maria", document="123456789"))


def test_get_all_users(repo):
    repo.create(UserCreate(name="João", document="123456789"))
    users = repo.get_all()
    assert len(users) == 1
    assert users[0].document == "123456789"


def test_get_by_id(repo):
    created = repo.create(UserCreate(name="João", document="123456789"))
    found = repo.get_by_id(created.id)
    assert found is not None
    assert found.id == created.id


def test_validate_user(repo):
    created = repo.create(UserCreate(name="João", document="123456789"))
    validated = repo.validate(created.id)
    assert validated.status == "APPROVED"


def test_validate_user_already_validated(repo):
    created = repo.create(UserCreate(name="João", document="123456789"))
    repo.validate(created.id)
    with pytest.raises(ValueError):
        repo.validate(created.id)


def test_validate_nonexistent_user(repo):
    result = repo.validate("nonexistent-id")
    assert result is None
