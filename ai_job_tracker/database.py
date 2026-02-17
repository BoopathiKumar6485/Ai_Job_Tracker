import sqlite3

DB_NAME = "candidates.db"

def create_table():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS candidates (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        age INTEGER,
        qualification TEXT,
        level TEXT,
        interview_status TEXT,
        rejection_reason TEXT
    )
    """)

    conn.commit()
    conn.close()


def add_candidate(name, age, qualification, level, status, reason):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()

    c.execute("""
    INSERT INTO candidates (name, age, qualification, level, interview_status, rejection_reason)
    VALUES (?, ?, ?, ?, ?, ?)
    """, (name, age, qualification, level, status, reason))

    conn.commit()
    conn.close()


def get_all_candidates():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()

    c.execute("SELECT * FROM candidates")
    data = c.fetchall()

    conn.close()
    return data


def delete_candidate(candidate_id):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()

    c.execute("DELETE FROM candidates WHERE id=?", (candidate_id,))
    conn.commit()
    conn.close()


def update_candidate(candidate_id, name, age, qualification, level, status, reason):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()

    c.execute("""
    UPDATE candidates
    SET name=?, age=?, qualification=?, level=?, interview_status=?, rejection_reason=?
    WHERE id=?
    """, (name, age, qualification, level, status, reason, candidate_id))

    conn.commit()
    conn.close()