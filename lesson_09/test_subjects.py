from sqlalchemy import select
from conftest import Subject


def test_create_subject(session, subject_factory):
    subject = subject_factory(
        name="Mathematics",
        description="Algebra and geometry",
        teacher="Ivanov I.I.",
    )

    assert subject.id is not None
    assert subject.name == "Mathematics"
    assert subject.description == "Algebra and geometry"
    assert subject.teacher == "Ivanov I.I."

    # проверяем, что запись действительно есть в БД (в рамках транзакции)
    found = session.execute(
        select(Subject).where(Subject.id == subject.id)
    ).scalar_one()
    assert found.name == "Mathematics"


def test_create_multiple_subjects(session, subject_factory):
    s1 = subject_factory(name="Physics")
    s2 = subject_factory(name="Chemistry")

    assert s1.id != s2.id
    assert s1.name != s2.name

    all_subjects = session.execute(select(Subject)).scalars().all()
    assert len(all_subjects) >= 2


def test_create_subject_with_optional_fields_null(session, subject_factory):
    subject = subject_factory(description=None, teacher=None)

    assert subject.id is not None
    assert subject.description is None
    assert subject.teacher is None


def test_update_subject_name(session, subject_factory):
    subject = subject_factory(name="Old Name")

    subject.name = "New Name"
    session.flush()

    updated = session.execute(
        select(Subject).where(Subject.id == subject.id)
    ).scalar_one()
    assert updated.name == "New Name"


def test_update_subject_teacher(session, subject_factory):
    subject = subject_factory(teacher="Old Teacher")

    subject.teacher = "New Teacher"
    session.flush()

    updated = session.get(Subject, subject.id)
    assert updated.teacher == "New Teacher"


def test_update_subject_all_fields(session, subject_factory):
    subject = subject_factory()

    subject.name = "Informatics"
    subject.description = "Programming basics"
    subject.teacher = "Petrova A.A."
    session.flush()

    updated = session.get(Subject, subject.id)
    assert updated.name == "Informatics"
    assert updated.description == "Programming basics"
    assert updated.teacher == "Petrova A.A."


def test_delete_subject(session, subject_factory):
    subject = subject_factory()
    subject_id = subject.id

    session.delete(subject)
    session.flush()

    result = session.execute(
        select(Subject).where(Subject.id == subject_id)
    ).scalar_one_or_none()
    assert result is None


def test_delete_subject_does_not_affect_others(session, subject_factory):
    s1 = subject_factory(name="SubjectToDelete")
    s2 = subject_factory(name="SubjectToKeep")
    s1_id, s2_id = s1.id, s2.id

    session.delete(s1)
    session.flush()

    remaining = session.get(Subject, s2_id)
    assert remaining is not None
    assert remaining.id == s2_id
    assert session.get(Subject, s1_id) is None


def test_delete_subject_by_id_via_query(session, subject_factory):
    subject = subject_factory(name="DeleteViaQuery")
    subject_id = subject.id

    found = session.execute(
        select(Subject).where(Subject.id == subject_id)
    ).scalar_one()
    session.delete(found)
    session.flush()

    assert session.get(Subject, subject_id) is None
