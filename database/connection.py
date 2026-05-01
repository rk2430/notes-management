import mysql.connector as SQLC
import os
from dotenv import load_dotenv

load_dotenv()

def get_database_connection():
    """Create and return a database connection with error handling."""
    try:
        connection = SQLC.connect(
            host=os.getenv('DB_HOST', 'localhost'),
            user=os.getenv('DB_USER', 'root'),
            password=os.getenv('DB_PASSWORD'),
            database=os.getenv('DB_NAME', 'notes_management3234')
        )
        return connection
    except SQLC.Error as err:
        if err.errno == SQLC.errorcode.ER_ACCESS_DENIED_ERROR:
            print("Something is wrong with your user name or password")
        elif err.errno == SQLC.errorcode.ER_BAD_DB_ERROR:
            print("Database does not exist")
        else:
            print(err)
        return None

# Only create connection when needed
database_config = None
cursor = None

# # creating database
# create_database_query = "CREATE DATABASE IF NOT EXISTS ANIMALS;"
# # 3. execute() function is used to execute the sql queries
# cursor.execute(create_database_query)
# print("Database created successfully")

# # selecting database
# cursor.execute("USE ANIMALS;")

# # CREATING TABLE
# animal_table_query = """
#                     CREATE TABLE ANIMAL(
#                     NAME VARCHAR(30),
#                     AGE INT
#                     );"""
# cursor.execute(animal_table_query)
# print(cursor)
# print("Table created successfully")