import os
import pymysql
from dotenv import load_dotenv

# Load database settings from .env file
load_dotenv()


def get_database_connection():

    try:

        connection = pymysql.connect(
            host=os.getenv("DB_HOST", "localhost"),
            user=os.getenv("DB_USER", "root"),
            password=os.getenv("DB_PASSWORD", ""),
            database=os.getenv("DB_NAME", "travel_booking"),
            port=int(os.getenv("DB_PORT", "3306")),
            cursorclass=pymysql.cursors.DictCursor,
            charset="utf8mb4"
        )

        print("Database connected successfully!")

        return connection

    except pymysql.MySQLError as error:

        print("Database connection failed:", error)

        return None