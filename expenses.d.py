import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
def init_db():
    conn = sqlite3.connect('expenses.db')
    cursor = conn.cursor()
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY,
        description TEXT NOT NULL,
        category TEXT NOT NULL,
        amount REAL NOT NULL,
        date TEXT NOT NULL
    )
    ''')
    conn.commit()
    conn.close()

# Function to add a new expense
def add_expense(description, category, amount, date):
    conn = sqlite3.connect('expenses.db')
    cursor = conn.cursor()
    cursor.execute('''
    INSERT INTO expenses (description, category, amount, date)
    VALUES (?, ?, ?, ?)
    ''', (description, category, amount, date))
    conn.commit()
    conn.close()

# Function to view all expense
def view_expenses():
    conn = sqlite3.connect('expenses.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM expenses')
    rows = cursor.fetchall()
    conn.close()

    if rows:
        print("\nID | Description | Category | Amount | Date")
        for row in rows:
            print(f"{row[0]} | {row[1]} | {row[2]} | {row[3]:.2f} | {row[4]}")
    else:
        print("No expenses recorded yet!")

def generate_report():
    conn = sqlite3.connect('expenses.db')
    df = pd.read_sql_query('SELECT * FROM expenses', conn)
    conn.close()

    if df.empty:
        print("No data to generate a report.")
        return

    category_expenses = df.groupby('category')['amount'].sum().reset_index()

    print("\nCategory-wise Expenses:")
    print(category_expenses)

    plt.figure(figsize=(6, 6))
    plt.pie(category_expenses['amount'], labels=category_expenses['category'], autopct='%1.1f%%', startangle=90)
    plt.title('Expense Distribution by Category')
    plt.axis('equal')  # Equal aspect ratio ensures that pie chart is circular.
    plt.show()
def main():
    init_db()
    while True:
        print("\n----- Expense Tracker -----")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Generate Expense Report")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            description = input("Enter expense description: ")
            category = input("Enter expense category: ")
            amount = float(input("Enter expense amount: "))
            date = input("Enter date (YYYY-MM-DD): ")
            add_expense(description, category, amount, date)
            print("Expense added successfully!")

        elif choice == '2':
            view_expenses()

        elif choice == '3':
            generate_report()

        elif choice == '4':
            print("Goodbye!")
            break

        else:
            print("Invalid choice, please try again.")

if __name__ == "__main__":
    main()
