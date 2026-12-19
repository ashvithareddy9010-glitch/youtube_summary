
import sqlite3
import os
import uuid
import json
from datetime import datetime


# DATABASE LOCATION

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATABASE_DIR = os.path.join(BASE_DIR, "database")

os.makedirs(DATABASE_DIR, exist_ok=True)

DATABASE_PATH = os.path.join(DATABASE_DIR, "chat_history.db")


# DATABASE CONNECTION

def get_connection():

    return sqlite3.connect(DATABASE_PATH)


# CREATE DATABASE TABLES

def init_db():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chats (
            chat_id TEXT PRIMARY KEY,
            title TEXT NOT NULL,
            video_url TEXT,
            created_at TEXT,
            updated_at TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            message_id INTEGER PRIMARY KEY AUTOINCREMENT,
            chat_id TEXT NOT NULL,
            role TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at TEXT,
            FOREIGN KEY (chat_id) REFERENCES chats(chat_id)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS video_results (
            chat_id TEXT PRIMARY KEY,
            video_id TEXT,
            summary TEXT,
            keypoints TEXT,
            timestamps TEXT,
            FOREIGN KEY (chat_id) REFERENCES chats(chat_id)
        )
    """)

    connection.commit()
    connection.close()


# CREATE NEW CHAT

def create_chat(title="New Chat", video_url=""):

    chat_id = str(uuid.uuid4())

    current_time = datetime.now().isoformat(timespec="seconds")

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO chats (
            chat_id, title, video_url, created_at, updated_at
        )
        VALUES (?, ?, ?, ?, ?)
    """, (
        chat_id,
        title,
        video_url,
        current_time,
        current_time
    ))

    connection.commit()
    connection.close()

    return chat_id


# GET ALL CHAT HISTORY

def get_chats():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT chat_id, title, video_url, created_at, updated_at
        FROM chats
        ORDER BY updated_at DESC
    """)

    chats = cursor.fetchall()

    connection.close()

    return chats


# SAVE USER OR AI MESSAGE

def save_message(chat_id, role, content):

    if role not in ["user", "assistant"]:
        raise ValueError("Invalid message role.")

    current_time = datetime.now().isoformat(timespec="seconds")

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO messages (
            chat_id, role, content, created_at
        )
        VALUES (?, ?, ?, ?)
    """, (
        chat_id,
        role,
        content,
        current_time
    ))

    cursor.execute("""
        UPDATE chats
        SET updated_at = ?
        WHERE chat_id = ?
    """, (current_time, chat_id))

    connection.commit()
    connection.close()


# GET MESSAGES FROM A CHAT

def get_messages(chat_id):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT role, content, created_at
        FROM messages
        WHERE chat_id = ?
        ORDER BY message_id ASC
    """, (chat_id,))

    messages = cursor.fetchall()

    connection.close()

    return messages


# UPDATE CHAT TITLE

def update_chat_title(chat_id, title):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE chats
        SET title = ?
        WHERE chat_id = ?
    """, (title, chat_id))

    connection.commit()
    connection.close()


# UPDATE VIDEO URL

def update_video_url(chat_id, video_url):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE chats
        SET video_url = ?
        WHERE chat_id = ?
    """, (video_url, chat_id))

    connection.commit()
    connection.close()


# SAVE VIDEO SUMMARY, KEY POINTS AND TIMESTAMPS

def save_video_results(
    chat_id,
    video_id,
    summary,
    keypoints,
    timestamps
):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT OR REPLACE INTO video_results (
            chat_id, video_id, summary, keypoints, timestamps
        )
        VALUES (?, ?, ?, ?, ?)
    """, (
        chat_id,
        video_id,
        summary,
        keypoints,
        json.dumps(timestamps)
    ))

    connection.commit()
    connection.close()


# GET SAVED VIDEO RESULTS

def get_video_results(chat_id):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT video_id, summary, keypoints, timestamps
        FROM video_results
        WHERE chat_id = ?
    """, (chat_id,))

    result = cursor.fetchone()

    connection.close()

    if result is None:
        return None

    return {
        "video_id": result[0],
        "summary": result[1],
        "keypoints": result[2],
        "timestamps": json.loads(result[3])
    }


# DELETE A CHAT AND ITS DATA

def delete_chat(chat_id):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM messages
        WHERE chat_id = ?
    """, (chat_id,))

    cursor.execute("""
        DELETE FROM video_results
        WHERE chat_id = ?
    """, (chat_id,))

    cursor.execute("""
        DELETE FROM chats
        WHERE chat_id = ?
    """, (chat_id,))

    connection.commit()
    connection.close()
