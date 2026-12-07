
import sqlite3
from datetime import datetime

DB_PATH = "data/student_progress.db"


def create_progress_table():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS quiz_results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_name TEXT,
            topic TEXT,
            score INTEGER,
            total_questions INTEGER,
            percentage REAL,
            quiz_date TEXT
        )
    """)

    conn.commit()
    conn.close()


def save_quiz_result(
    student_name,
    topic,
    score,
    total_questions
):
    percentage = (score / total_questions) * 100

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO quiz_results (
            student_name,
            topic,
            score,
            total_questions,
            percentage,
            quiz_date
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        student_name,
        topic,
        score,
        total_questions,
        percentage,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    conn.commit()
    conn.close()


def get_student_progress(student_name):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT topic, score, total_questions, percentage, quiz_date
        FROM quiz_results
        WHERE student_name = ?
        ORDER BY id DESC
    """, (student_name,))

    results = cursor.fetchall()
    conn.close()

    return results

def get_weak_topics(student_name):

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT topic, AVG(percentage) AS average_score
        FROM quiz_results
        WHERE student_name = ?
        GROUP BY topic
        HAVING AVG(percentage) < 60
        ORDER BY average_score ASC
    """, (student_name,))

    results = cursor.fetchall()
    conn.close()

    return results

def get_revision_recommendations(student_name):

    weak_topics = get_weak_topics(student_name)

    recommendations = []

    for topic, average_score in weak_topics:
        recommendations.append({
            "topic": topic,
            "average_score": round(average_score, 2),
            "recommendation": (
                f"Revise textbook content related to {topic}"
            )
        })

    return recommendations

def get_performance_summary(student_name):

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            COUNT(*),
            AVG(percentage),
            MAX(percentage)
        FROM quiz_results
        WHERE student_name = ?
    """, (student_name,))

    result = cursor.fetchone()
    conn.close()

    return result
