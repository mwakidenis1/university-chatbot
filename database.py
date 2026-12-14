
from importlib import import_module
import os


def create_connection():
    password = os.environ.get("DB_PASSWORD")
    if not password:
        print("Database connection failed: set the DB_PASSWORD environment variable.")
        return None

    try:
        connector = import_module("mysql.connector")
        connection = connector.connect(
            host=os.environ.get("DB_HOST", "localhost"),
            user=os.environ.get("DB_USER", "root"),
            password=password,
            database=os.environ.get("DB_NAME", "university_chatbot")
        )

        if connection.is_connected():
            print("Successfully connected to university_chatbot!")
            return connection

    except ImportError as e:
        print("MySQL Connector/Python is not installed in this environment:", e)
    except Exception as e:
        print("Database connection failed:", e)

    return None


if __name__ == "__main__":
    connection = create_connection()

    if connection:
        connection.close()
        print("Database connection closed.")
