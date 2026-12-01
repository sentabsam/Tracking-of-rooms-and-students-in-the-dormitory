from src.trackroom.database.database import get_connection
from src.trackroom.models.User import User
def _map(row) -> User:
    return User(*row)
def create(name, surname, gender, user_role, login, password_hash, inhabited, patronymic):
    conn = get_connection()
    curs = conn.cursor()

    curs.execute("""
        INSERT INTO User(name, surname, gender, user_role, login, password_hash, inhabited, patronymic)
        VALUES(?, ?, ?, ?, ?, ?, ?, ?)
    """, (name, surname, gender, user_role, login, password_hash, inhabited, patronymic))
    conn.commit()
    conn.close()

def get_by_login(login: str):
    conn = get_connection()
    curs = conn.cursor()

    curs.execute("""
        SELECT * FROM User
        WHERE login = ?
    """, (login,))

    row = curs.fetchone()
    conn.close()

    return _map(row) if row else None

def get_by_id(id: int):
    conn = get_connection()
    curs = conn.cursor()

    curs.execute("""
        SELECT * FROM User
        WHERE user_id = ?
    """, (id,))

    row = curs.fetchone()
    conn.close()

    return _map(row) if row else None

def get_all():
    conn = get_connection()
    curs = conn.cursor()

    curs.execute("""
        SELECT * FROM User 
        ORDER BY surname, name
    """)

    row = curs.fetchall()
    conn.close()

    return [User(*r) for r in row]

def get_by_room(room_id: int):
    conn = get_connection()
    curs = conn.cursor()

    curs.execute("""
        SELECT User.*
        FROM User
        JOIN User_room ON User_room.user_id = User.user_id
        WHERE User_room.room_id = ?
        ORDER BY User.surname, User.name
    """, (room_id,))

    rows = curs.fetchall()
    conn.close()

    return [_map(r) for r in rows]