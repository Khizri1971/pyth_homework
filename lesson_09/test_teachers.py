from datetime import date
from sqlalchemy import select
from conftest import Teacher


def test_create_teacher(session, teacher_factory):
    teacher = teacher_factory(
        first_name="Petr",
        last_name="Petrov",
        email="petr.petrov@example.com",
        phone="+7-911-111-11-11",
    )

    assert teacher.id is not None
    assert teacher.first_name == "Petr"
    assert teacher.last_name == "Petrov"
    assert teacher.email == "petr.petrov@example.com"
    assert teacher.phone == "+7-911-111-11-11"
    assert teacher.is_active is True

    # проверяем, что запись действительно есть в БД (в рамках транзакции)
    found = session.execute(
        select(Teacher).where(Teacher.id == teacher.id)
    ).scalar_one()
    assert found.email == "petr.petrov@example.com"


def test_create_multiple_teachers(session, teacher_factory):
    t1 = teacher_factory(first_name="Anna", last_name="Sidorova")
    t2 = teacher_factory(first_name="Oleg", last_name="Kuznetsov")

    assert t1.id != t2.id
    assert t1.email != t2.email

    all_teachers = session.execute(select(Teacher)).scalars().all()
    assert len(all_teachers) >= 2


def test_create_teacher_with_optional_fields_null(session, teacher_factory):
    teacher = teacher_factory(phone=None, hire_date=None)

    assert teacher.id is not None
    assert teacher.phone is None
    assert teacher.hire_date is None


def test_create_inactive_teacher(session, teacher_factory):
    teacher = teacher_factory(is_active=False)

    assert teacher.is_active is False
    found = session.get(Teacher, teacher.id)
    assert found.is_active is False


def test_update_teacher_last_name(session, teacher_factory):
    teacher = teacher_factory(last_name="OldLastName")

    teacher.last_name = "NewLastName"
    session.flush()

    updated = session.execute(
        select(Teacher).where(Teacher.id == teacher.id)
    ).scalar_one()
    assert updated.last_name == "NewLastName"


def test_update_teacher_email(session, teacher_factory):
    teacher = teacher_factory(email="old_teacher@example.com")
    new_email = "new_teacher@example.com"

    teacher.email = new_email
    session.flush()

    updated = session.get(Teacher, teacher.id)
    assert updated.email == new_email


def test_update_teacher_all_fields(session, teacher_factory):
    teacher = teacher_factory()

    teacher.first_name = "Updated"
    teacher.last_name = "Teacher"
    teacher.email = "updated_teacher@example.com"
    teacher.phone = "+7-999-999-99-99"
    teacher.hire_date = date(2020, 9, 1)
    teacher.is_active = False
    session.flush()

    updated = session.get(Teacher, teacher.id)
    assert updated.first_name == "Updated"
    assert updated.last_name == "Teacher"
    assert updated.email == "updated_teacher@example.com"
    assert updated.phone == "+7-999-999-99-99"
    assert updated.hire_date == date(2020, 9, 1)
    assert updated.is_active is False


def test_delete_teacher(session, teacher_factory):
    teacher = teacher_factory()
    teacher_id = teacher.id

    session.delete(teacher)
    session.flush()

    result = session.execute(
        select(Teacher).where(Teacher.id == teacher_id)
    ).scalar_one_or_none()
    assert result is None


def test_delete_teacher_does_not_affect_others(session, teacher_factory):
    t1 = teacher_factory()
    t2 = teacher_factory()
    t1_id, t2_id = t1.id, t2.id

    session.delete(t1)
    session.flush()

    remaining = session.get(Teacher, t2_id)
    assert remaining is not None
    assert remaining.id == t2_id
    assert session.get(Teacher, t1_id) is None


def test_delete_teacher_by_id_via_query(session, teacher_factory):
    teacher = teacher_factory()
    teacher_id = teacher.id

    found = session.execute(
        select(Teacher).where(Teacher.id == teacher_id)
    ).scalar_one()
    session.delete(found)
    session.flush()

    assert session.get(Teacher, teacher_id) is None
