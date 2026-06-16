import mysql.connector
from datetime import date

connection=mysql.connector.connect(
    host='localhost',
    user='root',
    password='Shikhar@0408',
    database='expense_db'
)
cursor=connection.cursor()

def add_expense():
    category=input("Enter category (Food/Travel/Shopping/Bills/Other): ")
    amount=float(input("Enter amount: "))
    description=input("Enter description: ")
    today=date.today()

    cursor.execute("""
            INSERT INTO expenses (category, amount, date, description)
            VALUES (%s, %s, %s, %s)
        """, (category, amount, today, description))

    connection.commit()
    print(f"Expense of ₹{amount} added under {category}!")


def view_expenses():
    cursor.execute("SELECT * FROM expenses")
    expenses = cursor.fetchall()

    if len(expenses) == 0:
        print("No expenses found!")
    else:
        print("\n--- All Expenses ---")
        for expense in expenses:
            print(
                f"ID: {expense[0]} | Category: {expense[1]} | Amount: ₹{expense[2]} | Date: {expense[3]} | Note: {expense[4]}")


def monthly_summary():
    cursor.execute("SELECT category, SUM(amount) FROM expenses GROUP BY category")
    results = cursor.fetchall()

    if len(results) == 0:
        print("No expenses to summarize!")
    else:
        print("\n--- Category-wise Summary ---")
        total = 0
        for row in results:
            category = row[0]
            amount_spent = row[1]
            total += amount_spent
            print(f"{category}: ₹{amount_spent}")
        print(f"\nTotal Spent: ₹{total}")


def highest_expense():
    cursor.execute("SELECT * FROM expenses ORDER BY amount DESC LIMIT 1")
    result = cursor.fetchone()

    if result is None:
        print("No expenses found!")
    else:
        print(f"\nHighest Expense: ₹{result[2]} on {result[1]} ({result[4]})")


def main():
    while True:
        print("\n--- Expense Tracker ---")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Monthly Summary")
        print("4. Highest Expense")
        print("5. Exit")

        choice = input("Enter choice (1/2/3/4/5): ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            monthly_summary()
        elif choice == "4":
            highest_expense()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")
main()
