import mysql.connector

connection=mysql.connector.connect(
    host='localhost',
    user='root',
    password='Shikhar@0408',
    database='expense_db'
)
cursor=connection.cursor()
cursor.execute("""
    Create Table if not exists expenses(
    id INT AUTO_INCREMENT PRIMARY KEY,
    Category VARCHAR(50),
    Amount Float,
    Date DATE,
    description VARCHAR(200)
    )
        
""")
connection.commit()
print("Expense table created successfully.")