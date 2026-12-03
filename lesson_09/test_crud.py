from datetime import date
from sqlalchemy import select

from conftest import Student, Subject, Teacher


#                              STUDENTS


class TestStudentsCreate:
    def test_create_student(self, session, student_factory):
        student = student_factory(
            first_name="Petr",
            last_name="Petrov",
            email="petr.petrov@example.com",
        )

        assert student.id is not None
        assert student.first_name == "Petr"
        assert student.last_name == "Petrov"
        assert student.email == "petr.petrov@example.com"

        found = session.execute(
            select(Student).where(Student.id == student.id)
        ).scalar_one()
        assert found.email == "petr.petrov@example.com"

    def test_create_multiple_students(self, session, student_factory):
        first_student = student_factory(first_name="Anna", last_name="Sidorova")
        second_student = student_factory(first_name="Oleg", last_name="Kuznetsov")

        assert first_student.id != second_student.id
        assert first_student.email != second_student.email

        all_students = session.execute(select(Student)).scalars().all()
        assert len(all_students) >= 2


class TestStudentsUpdate:
    def test_update_student_first_name(self, session, student_factory):
        student = student_factory(first_name="Old", last_name="Name")

        student.first_name = "New"
        session.flush()

        updated = session.execute(
            select(Student).where(Student.id == student.id)
        ).scalar_one()
        assert updated.first_name == "New"

    def test_update_student_email(self, session, student_factory):
        student = student_factory(email="old_email@example.com")
        new_email = "new_email@example.com"

        student.email = new_email
        session.flush()

        updated = session.get(Student, student.id)
        assert updated.email == new_email

    def test_update_student_all_fields(self, session, student_factory):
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


class TestStudentsDelete:
    def test_delete_student(self, session, student_factory):
        student = student_factory()
        student_id = student.id

        session.delete(student)
        session.flush()

        result = session.execute(
            select(Student).where(Student.id == student_id)
        ).scalar_one_or_none()
        assert result is None

    def test_delete_student_does_not_affect_others(self, session, student_factory):
        first_student = student_factory()
        second_student = student_factory()
        first_student_id = first_student.id
        second_student_id = second_student.id

        session.delete(first_student)
        session.flush()

        assert session.get(Student, second_student_id) is not None
        assert session.get(Student, first_student_id) is None

    def test_delete_student_by_id_via_query(self, session, student_factory):
        student = student_factory()
        student_id = student.id

        found = session.execute(
            select(Student).where(Student.id == student_id)
        ).scalar_one()
        session.delete(found)
        session.flush()

        assert session.get(Student, student_id) is None


#                              SUBJECTS


class TestSubjectsCreate:
    def test_create_subject(self, session, subject_factory):
        subject = subject_factory(
            name="Mathematics",
            description="Algebra and geometry",
            teacher="Ivanov I.I.",
        )

        assert subject.id is not None
        assert subject.name == "Mathematics"
        assert subject.description == "Algebra and geometry"
        assert subject.teacher == "Ivanov I.I."

        found = session.execute(
            select(Subject).where(Subject.id == subject.id)
        ).scalar_one()
        assert found.name == "Mathematics"

    def test_create_multiple_subjects(self, session, subject_factory):
        first_subject = subject_factory(name="Physics")
        second_subject = subject_factory(name="Chemistry")

        assert first_subject.id != second_subject.id
        assert first_subject.name != second_subject.name

        all_subjects = session.execute(select(Subject)).scalars().all()
        assert len(all_subjects) >= 2

    def test_create_subject_with_optional_fields_null(self, session, subject_factory):
        subject = subject_factory(description=None, teacher=None)

        assert subject.id is not None
        assert subject.description is None
        assert subject.teacher is None


class TestSubjectsUpdate:
    def test_update_subject_name(self, session, subject_factory):
        subject = subject_factory(name="Old Name")

        subject.name = "New Name"
        session.flush()

        updated = session.execute(
            select(Subject).where(Subject.id == subject.id)
        ).scalar_one()
        assert updated.name == "New Name"

    def test_update_subject_teacher(self, session, subject_factory):
        subject = subject_factory(teacher="Old Teacher")

        subject.teacher = "New Teacher"
        session.flush()

        updated = session.get(Subject, subject.id)
        assert updated.teacher == "New Teacher"

    def test_update_subject_all_fields(self, session, subject_factory):
        subject = subject_factory()

        subject.name = "Informatics"
        subject.description = "Programming basics"
        subject.teacher = "Petrova A.A."
        session.flush()

        updated = session.get(Subject, subject.id)
        assert updated.name == "Informatics"
        assert updated.description == "Programming basics"
        assert updated.teacher == "Petrova A.A."


class TestSubjectsDelete:
    def test_delete_subject(self, session, subject_factory):
        subject = subject_factory()
        subject_id = subject.id

        session.delete(subject)
        session.flush()

        result = session.execute(
            select(Subject).where(Subject.id == subject_id)
        ).scalar_one_or_none()
        assert result is None

    def test_delete_subject_does_not_affect_others(self, session, subject_factory):
        subject_to_delete = subject_factory(name="SubjectToDelete")
        subject_to_keep = subject_factory(name="SubjectToKeep")
        delete_id = subject_to_delete.id
        keep_id = subject_to_keep.id

        session.delete(subject_to_delete)
        session.flush()

        assert session.get(Subject, keep_id) is not None
        assert session.get(Subject, delete_id) is None

    def test_delete_subject_by_id_via_query(self, session, subject_factory):
        subject = subject_factory(name="DeleteViaQuery")
        subject_id = subject.id

        found = session.execute(
            select(Subject).where(Subject.id == subject_id)
        ).scalar_one()
        session.delete(found)
        session.flush()

        assert session.get(Subject, subject_id) is None


#                              TEACHERS


class TestTeachersCreate:
    def test_create_teacher(self, session, teacher_factory):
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

        found = session.execute(
            select(Teacher).where(Teacher.id == teacher.id)
        ).scalar_one()
        assert found.email == "petr.petrov@example.com"

    def test_create_multiple_teachers(self, session, teacher_factory):
        first_teacher = teacher_factory(first_name="Anna", last_name="Sidorova")
        second_teacher = teacher_factory(first_name="Oleg", last_name="Kuznetsov")

        assert first_teacher.id != second_teacher.id
        assert first_teacher.email != second_teacher.email

        all_teachers = session.execute(select(Teacher)).scalars().all()
        assert len(all_teachers) >= 2

    def test_create_teacher_with_optional_fields_null(self, session, teacher_factory):
        teacher = teacher_factory(phone=None, hire_date=None)

        assert teacher.id is not None
        assert teacher.phone is None
        assert teacher.hire_date is None

    def test_create_inactive_teacher(self, session, teacher_factory):
        teacher = teacher_factory(is_active=False)

        assert teacher.is_active is False
        found = session.get(Teacher, teacher.id)
        assert found.is_active is False


class TestTeachersUpdate:
    def test_update_teacher_last_name(self, session, teacher_factory):
        teacher = teacher_factory(last_name="OldLastName")

        teacher.last_name = "NewLastName"
        session.flush()

        updated = session.execute(
            select(Teacher).where(Teacher.id == teacher.id)
        ).scalar_one()
        assert updated.last_name == "NewLastName"

    def test_update_teacher_email(self, session, teacher_factory):
        teacher = teacher_factory(email="old_teacher@example.com")
        new_email = "new_teacher@example.com"

        teacher.email = new_email
        session.flush()

        updated = session.get(Teacher, teacher.id)
        assert updated.email == new_email

    def test_update_teacher_all_fields(self, session, teacher_factory):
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


class TestTeachersDelete:
    def test_delete_teacher(self, session, teacher_factory):
        teacher = teacher_factory()
        teacher_id = teacher.id

        session.delete(teacher)
        session.flush()

        result = session.execute(
            select(Teacher).where(Teacher.id == teacher_id)
        ).scalar_one_or_none()
        assert result is None

    def test_delete_teacher_does_not_affect_others(self, session, teacher_factory):
        first_teacher = teacher_factory()
        second_teacher = teacher_factory()
        first_teacher_id = first_teacher.id
        second_teacher_id = second_teacher.id

        session.delete(first_teacher)
        session.flush()

        assert session.get(Teacher, second_teacher_id) is not None
        assert session.get(Teacher, first_teacher_id) is None

    def test_delete_teacher_by_id_via_query(self, session, teacher_factory):
        teacher = teacher_factory()
        teacher_id = teacher.id

        found = session.execute(
            select(Teacher).where(Teacher.id == teacher_id)
        ).scalar_one()
        session.delete(found)
        session.flush()

        assert session.get(Teacher, teacher_id) is None
