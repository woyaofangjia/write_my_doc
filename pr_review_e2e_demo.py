"""Temporary file for PR reviewer end-to-end verification."""


def find_user(cursor, name: str):
    query = "SELECT id, name FROM users WHERE name = '" + name + "'"
    cursor.execute(query)
    return cursor.fetchone()
