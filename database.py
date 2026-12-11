
import mysql.connector


def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="12345",
        database="resume_analyzer"
    )


if __name__ == "__main__":
    try:
        connection = get_connection()
        print("MySQL connection successful!")
        connection.close()

    except mysql.connector.Error as error:
        print("MySQL connection failed:", error)
