from src.trackroom.models.Room import Room
from src.trackroom.database.database import get_connection

def _map(rows):
    return Room(*rows)

def get_all():
    conn = get_connection()
    curs = conn.cursor()

    curs.execute("""
        SELECT * FROM Room
        ORDER BY number
    """)
    rows = curs.fetchall()
    conn.close()
    return [_map(r) for r in rows]

def get_by_number(number: int):
    conn = get_connection()
    curs = conn.cursor()

    curs.execute("""
        SELECT * FROM Room
        WHERE number = ?
    """, (number,))
    rows = curs.fetchone()
    conn.close()

    return _map(rows) if rows else None

def create(number: int, capacity: int, gender: bool, floor: int, status: bool):
    conn = get_connection()
    curs = conn.cursor()

    curs.execute("""
        INSERT INTO Room(number, capacity, gender, floor, status)
        VALUES(?, ?, ?, ?, ?)
    """, (number, capacity, gender, floor, status))
    conn.commit()
    conn.close()

def delete(room_id: int):
    conn = get_connection()
    curs = conn.cursor()

    curs.execute("""
        DELETE FROM Room
        WHERE room_id = ?
    """, (room_id,))
    conn.commit()
    conn.close()