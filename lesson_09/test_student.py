
from sqlalchemy import text

from lesson_09.db import engine


def test_insert():
    user_id = 987654321

    connection = engine.connect()
    transaction = connection.begin()

    try:
        sql = text(
            "INSERT INTO student "
            "(user_id, level, education_form, subject_id) "
            "VALUES (:user_id, :level, :education_form, :subject_id)"
        )
        connection.execute(sql, {
            "user_id": user_id,
            "level": "Beginner",
            "education_form": "Online",
            "subject_id": None
        })

        sql = text(
            "SELECT * FROM student WHERE user_id = :user_id"
        )
        rows = connection.execute(
            sql, {"user_id": user_id}
        ).mappings().all()

        assert len(rows) == 1
        assert rows[0]["level"] == "Beginner"

    finally:
        sql = text("DELETE FROM student WHERE user_id = :user_id")
        connection.execute(sql, {"user_id": user_id})
        transaction.commit()
        connection.close()


def test_update():
    user_id = 987654322

    connection = engine.connect()
    transaction = connection.begin()

    try:
        sql = text(
            "INSERT INTO student "
            "(user_id, level, education_form) "
            "VALUES (:user_id, :level, :education_form)"
        )
        connection.execute(sql, {
            "user_id": user_id,
            "level": "Beginner",
            "education_form": "Online"
        })

        sql = text(
            "UPDATE student SET level = :level "
            "WHERE user_id = :user_id"
        )
        connection.execute(sql, {
            "level": "Advanced",
            "user_id": user_id
        })

        sql = text(
            "SELECT * FROM student WHERE user_id = :user_id"
        )
        rows = connection.execute(
            sql, {"user_id": user_id}
        ).mappings().all()

        assert len(rows) == 1
        assert rows[0]["level"] == "Advanced"

    finally:
        sql = text("DELETE FROM student WHERE user_id = :user_id")
        connection.execute(sql, {"user_id": user_id})
        transaction.commit()
        connection.close()


def test_delete():
    user_id = 987654323

    connection = engine.connect()
    transaction = connection.begin()

    try:
        sql = text(
            "INSERT INTO student "
            "(user_id, level, education_form) "
            "VALUES (:user_id, :level, :education_form)"
        )
        connection.execute(sql, {
            "user_id": user_id,
            "level": "Beginner",
            "education_form": "Online"
        })

        sql = text(
            "DELETE FROM student WHERE user_id = :user_id"
        )
        connection.execute(sql, {"user_id": user_id})

        sql = text(
            "SELECT * FROM student WHERE user_id = :user_id"
        )
        rows = connection.execute(
            sql, {"user_id": user_id}
        ).mappings().all()

        assert len(rows) == 0

    finally:
        sql = text("DELETE FROM student WHERE user_id = :user_id")
        connection.execute(sql, {"user_id": user_id})
        transaction.commit()
        connection.close()
        