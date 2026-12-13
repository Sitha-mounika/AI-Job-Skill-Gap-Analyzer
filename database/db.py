
import sqlite3
import json
from datetime import datetime

DATABASE_NAME = "job_analyzer.db"


def get_connection():
    return sqlite3.connect(DATABASE_NAME)


def initialize_database():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS analysis_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            job_title TEXT,
            match_percentage REAL,
            matched_skills TEXT,
            missing_skills TEXT,
            analysis_date TEXT
        )
    """)

    connection.commit()
    connection.close()


def save_analysis(
    job_title,
    match_percentage,
    matched_skills,
    missing_skills
):

    connection = get_connection()
    cursor = connection.cursor()

    analysis_date = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    cursor.execute("""
        INSERT INTO analysis_history (
            job_title,
            match_percentage,
            matched_skills,
            missing_skills,
            analysis_date
        )
        VALUES (?, ?, ?, ?, ?)
    """, (
        job_title,
        match_percentage,
        json.dumps(matched_skills),
        json.dumps(missing_skills),
        analysis_date
    ))

    connection.commit()
    connection.close()


def get_recent_analyses(limit=10):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            id,
            job_title,
            match_percentage,
            matched_skills,
            missing_skills,
            analysis_date
        FROM analysis_history
        ORDER BY id DESC
        LIMIT ?
    """, (limit,))

    records = cursor.fetchall()
    connection.close()

    columns = [
        "ID",
        "Job Title",
        "Match Percentage",
        "Matched Skills",
        "Missing Skills",
        "Analysis Date"
    ]

    return [
        dict(zip(columns, record))
        for record in records
    ]
