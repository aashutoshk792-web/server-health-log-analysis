import mysql.connector

def get_connection():

    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="MYsql@123",
        database="server_health"
    )

    return conn