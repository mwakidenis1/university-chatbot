"""Optional MySQL access for chatbot knowledge entries."""

import logging
import os

import mysql.connector
from mysql.connector import Error

logger = logging.getLogger(__name__)

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")
DB_NAME = os.getenv("DB_NAME", "university_chatbot")
DB_PORT = int(os.getenv("DB_PORT", "3306"))


def get_knowledge_entries():
    """Return configured MySQL entries, or an empty list if MySQL is unavailable.

    Expected table: chatbot_knowledge(question, answer, keywords).
    """
    connection = None
    cursor = None
    try:
        connection = mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME,
            port=DB_PORT,
            connection_timeout=2,
        )
        cursor = connection.cursor(dictionary=True)
        cursor.execute(
            "SELECT question, answer, keywords FROM chatbot_knowledge"
        )
        return cursor.fetchall()
    except Error as error:
        logger.warning("MySQL knowledge lookup unavailable; using local data: %s", error)
        return []
    finally:
        if cursor is not None:
            cursor.close()
        if connection is not None and connection.is_connected():
            connection.close()
