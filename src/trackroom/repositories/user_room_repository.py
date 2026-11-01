from src.trackroom.database.database import get_connection
from src.trackroom.models.User_room import User_room

def who_lives(room_id: int):
    conn = get_connection()
    curs = conn.cursor()

    curs.execute("""
        SELECT * FROM User_room
        WHERE room_id = ?
    """, (room_id,))

    rows = curs.fetchall()
    conn.close()

    return [User_room(*r) for r in rows]

def where_lives(user_id):
    conn = get_connection()
    curs = conn.cursor()
    
    curs.execute("""
        SELECT * FROM User_room
        WHERE user_id = ?
    """, (user_id,))
    
    rows = curs.fetchone()
    conn.close()

    return User_room(*rows) if rows else None