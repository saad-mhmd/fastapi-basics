from sqlalchemy import create_engine, text
from sqlalchemy.pool import StaticPool
from sqlalchemy.orm import sessionmaker
from ..database import Base
from ..main import app
from fastapi.testclient import TestClient
import pytest
from ..models import Users, Todos
from ..routers.auth import bcrypt_context


SQLALCHEMY_DATABASE_URL = "postgresql://postgres:testtest@localhost/ToDoApplicationDatabase_test"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    poolclass=StaticPool,
)

TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


def override_get_current_user():
    return {"username": "saad_test", "id": 1, "user_role": "admin"}


client = TestClient(app)

@pytest.fixture()
def test_user():
    user = Users(
        id=1,
        username="saad_test",
        email="saad_test@email.com",
        first_name="first_test",
        last_name="last_test",
        hashed_password=bcrypt_context.hash("fake_hash"),
        is_active=True,
        role="admin",
        phone_number="123123123",
    )
    db = TestingSessionLocal()
    db.add(user)
    db.commit()
    yield user
    with engine.connect() as connection:
        connection.execute(text("DELETE FROM users;"))
        connection.commit()

@pytest.fixture()
def test_todo(test_user):
    todo = Todos(
        id=1,
        title="Learn to Code",
        description="Need to learn everyday",
        priority=5,
        complete=False,
        owner_id=test_user.id
    )
    db = TestingSessionLocal()
    db.add(todo)
    db.commit()
    yield todo
    with engine.connect() as connection:
        connection.execute(text("DELETE FROM todos;"))
        connection.commit()