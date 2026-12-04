from sqlalchemy import select
from conftest import Student


def test_create_student(session, student_factory):
    student = student_factory(
        first_name="Petr",
        last_name="Petrov",
        email="petr.petrov@example.com",
    )

    assert student.id is not None
    assert student.first_name == "Petr"
    assert student.last_name == "Petrov"
    assert student.email == "petr.petrov@example.com"

    # проверяем, что запись действительно есть в БД (в рамках транзакции)
    found = session.execute(
        select(Student).where(Student.id == student.id)
    ).scalar_one()
    assert found.email == "petr.petrov@example.com"


def test_create_multiple_students(session, student_factory):
    s1 = student_factory(first_name="Anna", last_name="Sidorova")
    s2 = student_factory(first_name="Oleg", last_name="Kuznetsov")

    assert s1.id != s2.id
    assert s1.email != s2.email

    total = session.execute(select(Student)).scalars().all()
    assert len(total) >= 2


def test_update_student_first_name(session, student_factory):
    student = student_factory(first_name="Old", last_name="Name")

    student.first_name = "New"
    session.flush()

    updated = session.execute(
        select(Student).where(Student.id == student.id)
    ).scalar_one()
    assert updated.first_name == "New"


def test_update_student_email(session, student_factory):
    student = student_factory(email="old_email@example.com")
    new_email = "new_email@example.com"

    student.email = new_email
    session.flush()

    updated = session.execute(
        select(Student).where(Student.id == student.id)
    ).scalar_one()
    assert updated.email == new_email


def test_update_student_all_fields(session, student_factory):
    from datetime import date

    student = student_factory()
    student.first_name = "Updated"
    student.last_name = "Student"
    student.email = "updated_student@example.com"
    student.birth_date = date(2000, 1, 1)
    session.flush()

    updated = session.get(Student, student.id)
    assert updated.first_name == "Updated"
    assert updated.last_name == "Student"
    assert updated.email == "updated_student@example.com"
    assert updated.birth_date == date(2000, 1, 1)


def test_delete_student(session, student_factory):
    student = student_factory()
    student_id = student.id

    session.delete(student)
    session.flush()

    result = session.execute(
        select(Student).where(Student.id == student_id)
    ).scalar_one_or_none()
    assert result is None


def test_delete_student_does_not_affect_others(session, student_factory):
    s1 = student_factory()
    s2 = student_factory()
    s1_id, s2_id = s1.id, s2.id

    session.delete(s1)
    session.flush()

    remaining = session.get(Student, s2_id)
    assert remaining is not None
    assert remaining.id == s2_id
    assert session.get(Student, s1_id) is None
