from src.trackroom.models.Request import Request
from src.trackroom.database.database import get_connection

def _map(rows):
    return Request(*rows)

def create_in(user_id: int, description: str):
    conn = get_connection()
    curs = conn.cursor()

    curs.execute("""
        INSERT INTO Request(user_id, type, description, status)
        VALUES(?, ?, ?, ?)
    """, (user_id, 1, description, 0))

    conn.commit()
    conn.close()
    return "Заявка создана"

def create_out(user_id: int, description: str):
    conn = get_connection()
    curs = conn.cursor()

    curs.execute("""
        INSERT INTO Request(user_id, type, description, status)
        VALUES(?, ?, ?, ?)
    """, (user_id, 0, description, 0))

    conn.commit()
    conn.close()
    return "Заявка создана"

def get_by_id(request_id: int):
    conn = get_connection()
    curs = conn.cursor()
    
    curs.execute("""
        SELECT * FROM Request
        WHERE request_id = ?
    """, (request_id,))
    
    row = curs.fetchone()
    conn.close()
    
    return _map(row) if row else None

def get_by_user(user_id: int):
    conn = get_connection()
    curs = conn.cursor()
    
    curs.execute("""
        SELECT * FROM Request
        WHERE user_id = ?
    """, (user_id,))

    rows = curs.fetchall()
    conn.close()

    return [Request(*row) for row in rows]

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
    return "Заявка удалена"

def get_new():
    conn = get_connection()
    curs = conn.cursor()

    curs.execute("""
        SELECT * FROM Request
        WHERE status = 0
    """)
    rows = curs.fetchall()
    conn.close()
    return [_map(r) for r in rows]

def decly(request_id: int):
    conn = get_connection()
    curs = conn.cursor()

    curs.execute("""
        UPDATE Request
        SET status = 2
        WHERE request_id = ?
    """, (request_id,))
    conn.commit()
    conn.close()
    return "Заявка отклонена"

def accept(request_id: int):
    conn = get_connection()
    curs = conn.cursor()

    curs.execute("""
        UPDATE Request
        SET status = 1
        WHERE request_id = ?
    """, (request_id,))

    conn.commit()
    conn.close()
    return "Заявка принята"

def my_req(user_id: int):
    conn = get_connection()
    curs = conn.cursor()

    curs.execute("""
        SELECT * FROM Request
        WHERE user_id = ?
    """, (user_id,))

    row = curs.fetchall()
    conn.close()

    return [Request(*r) for r in row]