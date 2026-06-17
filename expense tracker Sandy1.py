import csv
import os
from datetime import datetime
import pandas as pd
import matplotlib.pyplot as plt

FILE_NAME = "expenses.csv"

# Create CSV file if it doesn't exist
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Category", "Amount", "Description"])


# Add Expense
def add_expense():
    date = datetime.now().strftime("%Y-%m-%d")
    category = input("Enter Category (Food/Travel/Shopping/Bills/Others): ")
    amount = float(input("Enter Amount: "))
    description = input("Enter Description: ")

    with open(FILE_NAME, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])

    print("\nExpense Added Successfully!\n")


# View Expenses
def view_expenses():
    df = pd.read_csv(FILE_NAME)

    if df.empty:
        print("No expenses found.")
    else:
        print("\nExpense Records")
        print(df)


# Search Expense
def search_expense():
    category = input("Enter Category to Search: ")

    df = pd.read_csv(FILE_NAME)

    result = df[df["Category"].str.lower() == category.lower()]

    if result.empty:
        print("No records found.")
    else:
        print(result)


# Delete Expense
def delete_expense():
    df = pd.read_csv(FILE_NAME)

    if df.empty:
        print("No records available.")
        return

    print(df)

    row = int(input("\nEnter Row Number to Delete: "))

    if row >= 0 and row < len(df):
        df = df.drop(row)
        df.to_csv(FILE_NAME, index=False)
        print("Expense Deleted Successfully.")
    else:
        print("Invalid Row Number.")


# Monthly Summary
def monthly_summary():
    df = pd.read_csv(FILE_NAME)

    if df.empty:
        print("No records available.")
        return

    total = df["Amount"].sum()

    print("\nTotal Expense = ₹", total)

    category_total = df.groupby("Category")["Amount"].sum()

    print("\nCategory Wise Expenses")
    print(category_total)


# Bar Chart
def show_bar_chart():
    df = pd.read_csv(FILE_NAME)

    if df.empty:
        print("No data available.")
        return

    category_total = df.groupby("Category")["Amount"].sum()

    plt.figure(figsize=(8, 5))
    category_total.plot(kind='bar')
    plt.title("Category Wise Expense")
    plt.xlabel("Category")
    plt.ylabel("Amount")
    plt.grid(True)
    plt.show()


# Pie Chart
def show_pie_chart():
    df = pd.read_csv(FILE_NAME)

    if df.empty:
        print("No data available.")
        return

    category_total = df.groupby("Category")["Amount"].sum()

    plt.figure(figsize=(7, 7))
    plt.pie(
        category_total,
        labels=category_total.index,
        autopct="%1.1f%%"
    )

    plt.title("Expense Distribution")
    plt.show()


# Main Menu
while True:

    print("\n==============================")
    print(" EXPENSE TRACKER SYSTEM ")
    print("==============================")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Search Expense")
    print("4. Delete Expense")
    print("5. Monthly Summary")
    print("6. Bar Chart")
    print("7. Pie Chart")
    print("8. Exit")

    choice = input("\nEnter Choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        search_expense()

    elif choice == "4":
        delete_expense()

    elif choice == "5":
        monthly_summary()

    elif choice == "6":
        show_bar_chart()

    elif choice == "7":
        show_pie_chart()

    elif choice == "8":
        print("Thank You!")
        break

    else:
        print("Invalid Choice! Try Again.")


        