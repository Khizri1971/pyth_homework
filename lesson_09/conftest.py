import uuid
import pytest
from sqlalchemy import (
    create_engine, Column, Integer, String, Text, Date, Boolean,
)
from sqlalchemy.engine import URL
from sqlalchemy.orm import declarative_base, sessionmaker

DB_USER = "Khizri"
DB_PASSWORD = "Hizri1971"
DB_HOST = "localhost"
DB_PORT = 5432
DB_NAME = "mydatabase"

DATABASE_URL = URL.create(
    drivername="postgresql+psycopg2",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=DB_PORT,
    database=DB_NAME,
)

Base = declarative_base()


# ----------------------------- МОДЕЛИ -----------------------------

class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, autoincrement=True)
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    email = Column(String(255), nullable=False, unique=True)
    birth_date = Column(Date, nullable=True)


class Subject(Base):
    __tablename__ = "subjects"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(150), nullable=False, unique=True)
    description = Column(Text, nullable=True)
    teacher = Column(String(150), nullable=True)


class Teacher(Base):
    __tablename__ = "teachers"

    id = Column(Integer, primary_key=True, autoincrement=True)
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    email = Column(String(255), nullable=False, unique=True)
    phone = Column(String(30), nullable=True)
    hire_date = Column(Date, nullable=True)
    is_active = Column(Boolean, nullable=False, default=True)


# ----------------------------- ФИКСТУРЫ -----------------------------

@pytest.fixture(scope="session")
def engine():
    eng = create_engine(DATABASE_URL, future=True)
    Base.metadata.create_all(eng)
    yield eng
    eng.dispose()


@pytest.fixture(scope="function")
def session(engine):
    connection = engine.connect()
    transaction = connection.begin()
    session_local = sessionmaker(bind=connection, future=True)
    db_session = session_local()

    try:
        yield db_session
    finally:
        db_session.close()
        transaction.rollback()
        connection.close()


@pytest.fixture
def student_factory(session):
    created_students = []

    def _create(**kwargs):
        suffix = uuid.uuid4().hex[:8]
        data = {
            "first_name": "Ivan",
            "last_name": "Ivanov",
            "email": f"student_{suffix}@example.com",
            "birth_date": None,
        }
        data.update(kwargs)
        student = Student(**data)
        session.add(student)
        session.flush()
        created_students.append(student)
        return student

    yield _create

    for created_student in created_students:
        session.delete(created_student)
    session.flush()


@pytest.fixture
def subject_factory(session):
    created_subjects = []

    def _create(**kwargs):
        suffix = uuid.uuid4().hex[:8]
        data = {
            "name": f"Subject_{suffix}",
            "description": "Test subject",
            "teacher": "Test Teacher",
        }
        data.update(kwargs)
        subject = Subject(**data)
        session.add(subject)
        session.flush()
        created_subjects.append(subject)
        return subject

    yield _create

    for created_subject in created_subjects:
        session.delete(created_subject)
    session.flush()


@pytest.fixture
def teacher_factory(session):
    created_teachers = []

    def _create(**kwargs):
        suffix = uuid.uuid4().hex[:8]
        data = {
            "first_name": "Ivan",
            "last_name": "Ivanov",
            "email": f"teacher_{suffix}@example.com",
            "phone": "+7-900-000-00-00",
            "hire_date": None,
            "is_active": True,
        }
        data.update(kwargs)
        teacher = Teacher(**data)
        session.add(teacher)
        session.flush()
        created_teachers.append(teacher)
        return teacher

    yield _create

    for created_teacher in created_teachers:
        session.delete(created_teacher)
    session.flush()
