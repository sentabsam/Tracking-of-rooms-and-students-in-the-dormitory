from src.trackroom.database.database import get_connection
from src.trackroom.models.User_role import User_role

def get_all():
    conn = get_connection()
    curs = conn.cursor()

    curs.execute("""
        SELECT * FROM User_role
        ORDER BY user_role_id
    """)
    rows = curs.fetchall()
    conn.close()
    return [User_role(user_role_id = row[0], name = row[1]) for row in rows]

def get_by_id(user_role_id : int):
    conn = get_connection()
    curs = conn.cursor()

    curs.execute("""
        SELECT * FROM User_role
        WHERE user_role_id = ?
    """, (user_role_id,))
    row = curs.fetchone()
    conn.close()
    if not row: return None
    return User_role(
        user_role_id = row[0],
        name = row[1]
    )