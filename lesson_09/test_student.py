
from sqlalchemy import text

from lesson_09.db import engine


def test_insert():
    user_id = 987654321

    with engine.begin() as connection:
        try:
            connection.execute(
                text("""
                    INSERT INTO student
                    (user_id, level, education_form, subject_id)
                    VALUES (:user_id, :level, :education_form, :subject_id)
                """),
                {
                    "user_id": user_id,
                    "level": "Beginner",
                    "education_form": "Online",
                    "subject_id": None
                }
            )

            result = connection.execute(
                text("""
                    SELECT level FROM student
                    WHERE user_id = :user_id
                """),
                {"user_id": user_id}
            ).scalar_one()

            assert result == "Beginner"
        finally:
            connection.execute(
                text("DELETE FROM student WHERE user_id = :user_id"),
                {"user_id": user_id}
            )


def test_update():
    user_id = 987654322

    with engine.begin() as connection:
        try:
            connection.execute(
                text("""
                    INSERT INTO student
                    (user_id, level, education_form, subject_id)
                    VALUES (:user_id, :level, :education_form, :subject_id)
                """),
                {
                    "user_id": user_id,
                    "level": "Beginner",
                    "education_form": "Online",
                    "subject_id": None
                }
            )

            connection.execute(
                text("""
                    UPDATE student
                    SET level = :level
                    WHERE user_id = :user_id
                """),
                {"level": "Advanced", "user_id": user_id}
            )

            result = connection.execute(
                text("""
                    SELECT level FROM student
                    WHERE user_id = :user_id
                """),
                {"user_id": user_id}
            ).scalar_one()

            assert result == "Advanced"
        finally:
            connection.execute(
                text("DELETE FROM student WHERE user_id = :user_id"),
                {"user_id": user_id}
            )


def test_delete():
    user_id = 987654323

    with engine.begin() as connection:
        try:
            connection.execute(
                text("""
                    INSERT INTO student
                    (user_id, level, education_form, subject_id)
                    VALUES (:user_id, :level, :education_form, :subject_id)
                """),
                {
                    "user_id": user_id,
                    "level": "Beginner",
                    "education_form": "Online",
                    "subject_id": None
                }
            )

            connection.execute(
                text("DELETE FROM student WHERE user_id = :user_id"),
                {"user_id": user_id}
            )

            result = connection.execute(
                text("""
                    SELECT COUNT(*) FROM student
                    WHERE user_id = :user_id
                """),
                {"user_id": user_id}
            ).scalar_one()

            assert result == 0
        finally:
            connection.execute(
                text("DELETE FROM student WHERE user_id = :user_id"),
                {"user_id": user_id}
            )
