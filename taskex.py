import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="taskssqls",
    password="@madhan023",
    database="pdbc"
)

print("Connection successful")