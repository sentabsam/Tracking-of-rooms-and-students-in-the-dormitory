from src.trackroom.models.Request import Request
from src.trackroom.database.database import get_connection

def _map(rows):
    return Request(*rows)

def create(user_id: int, description: str):
    conn = get_connection()
    curs = conn.cursor()

    curs.execute("""
        INSERT INTO Request
        VALUES(?, ?)
    """, (user_id, description))

    conn.commit()
    conn.close()

def get_by_id(request_id: int):
    conn = get_connection()
    curs = conn.cursor()
    
    curs.execute("""
        SELECT * FROM Request
        WHERE request_id = ?
    """, (request_id))
    
    row = curs.fetchone()
    conn.close()
    
    return _map(row) if row else None if row else None

def get_by_user(user_id: int):
    conn = get_connection()
    curs = conn.cursor()
    
    curs.execute("""
        SELECT * FROM Request
        WHERE user_id = ?
    """, (user_id,))

    rows = curs.fetchone()
    conn.close()

    return Request(*rows) if rows else None

def get_all():
    conn = get_connection()
    curs = conn.cursor()

    curs.execute("""
        SELECT * FROM Request
        ORDER BY request_id
    """)

    row = curs.fetchall()
    conn.close()

    return [_map(r) for r in row]

def delete(request_id: int):
    conn = get_connection()
    curs = conn.cursor()

    curs.execute("""
        DELETE FROM Request
        WHERE request_id = ?
    """, (request_id,))
    conn.commit()
    conn.close()

    