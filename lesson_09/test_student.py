import random

from sqlalchemy import text

from db_connection import engine

LEVEL = "3 курс"
NEW_LEVEL = "4 курс"
EDUCATION_FORM = "очная"
SUBJECT_ID = 1  # предмет: 1 = English


def unique_user_id():
    return random.randint(1000000, 9999999)


def delete_student(user_id):
    with engine.begin() as conn:
        conn.execute(
            text("DELETE FROM student WHERE user_id = :user_id"),
            {"user_id": user_id},
        )


def create_student(user_id):
    with engine.begin() as conn:
        conn.execute(
            text(
                "INSERT INTO student (user_id, level, education_form,"
                " subject_id)"
                " VALUES (:user_id, :level, :education_form, :subject_id)"
            ),
            {
                "user_id": user_id,
                "level": LEVEL,
                "education_form": EDUCATION_FORM,
                "subject_id": SUBJECT_ID,
            },
        )


def get_level(user_id):
    with engine.connect() as conn:
        return conn.execute(
            text("SELECT level FROM student WHERE user_id = :user_id"),
            {"user_id": user_id},
        ).scalar_one_or_none()


def test_add_student():
    user_id = unique_user_id()
    delete_student(user_id)
    try:
        create_student(user_id)
        assert get_level(user_id) == LEVEL
    finally:
        delete_student(user_id)


def test_update_student():
    user_id = unique_user_id()
    delete_student(user_id)
    try:
        create_student(user_id)
        with engine.begin() as conn:
            conn.execute(
                text(
                    "UPDATE student SET level = :level"
                    " WHERE user_id = :user_id"
                ),
                {"level": NEW_LEVEL, "user_id": user_id},
            )
        assert get_level(user_id) == NEW_LEVEL
    finally:
        delete_student(user_id)


def test_delete_student():
    user_id = unique_user_id()
    delete_student(user_id)
    try:
        create_student(user_id)
        delete_student(user_id)
        assert get_level(user_id) is None
    finally:
        delete_student(user_id)
