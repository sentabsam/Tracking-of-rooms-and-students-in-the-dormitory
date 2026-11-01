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

def populate_by_id(user_id):
    conn = get_connection()
    curs = conn.cursor()

    curs.execute("""
        UPDATE User
        SET inhabited = 1
        WHERE user_id = ?
    """, (user_id,))

    conn.commit()
    conn.close()
    
    if curs.rowcount == 1: return "student populated"
    return "failed to populate student"

def evict_by_id(user_id):
    conn = get_connection()
    curs = conn.cursor()
    
    curs.execute("""
        UPDATE User
        SET inhabited = 0
        WHERE user_id = ?
    """, (user_id,))

    conn.commit()
    conn.close()
    if curs.rowcount == 1: return "student evicted"
    return "failed to evict student"