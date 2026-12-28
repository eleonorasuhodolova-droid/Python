import pytest
from models import Student, get_session


@pytest.fixture
def session():
    """Фикстура для создания сессии БД."""
    sess = get_session()
    yield sess
    sess.close()


def test_add_student(session):
    """Тест добавления студента."""
    # Создаём нового студента
    new_student = Student(name="Иван Иванов", age=20)
    session.add(new_student)
    session.commit()

    # Проверяем, что студент добавился
    added_student = (
        session.query(Student)
        .filter_by(name="Иван Иванов")
        .first()
    )
    assert added_student is not None
    assert added_student.name == "Иван Иванов"
    assert added_student.age == 20

    # Удаляем созданные данные
    session.delete(added_student)
    session.commit()


def test_update_student(session):
    """Тест изменения студента."""
    # Сначала добавляем студента
    student = Student(name="Пётр Петров", age=19)
    session.add(student)
    session.commit()

    # Обновляем данные
    student.name = "Пётр Сидоров"
    student.age = 21
    session.commit()

    # Проверяем обновление
    updated_student = session.query(Student).filter_by(id=student.id).first()
    assert updated_student.name == "Пётр Сидоров"
    assert updated_student.age == 21

    # Удаляем созданные данные
    session.delete(updated_student)
    session.commit()


def test_delete_student(session):
    """Тест удаления студента."""
    # Добавляем студента для удаления
    student_to_delete = Student(name="Алексей Алексеев", age=22)
    session.add(student_to_delete)
    session.commit()

    # Сохраняем ID перед удалением
    student_id = student_to_delete.id

    # Удаляем студента
    session.delete(student_to_delete)
    session.commit()

    # Проверяем отсутствие студента в БД
    deleted_student = session.query(Student).filter_by(id=student_id).first()
    assert deleted_student is None

