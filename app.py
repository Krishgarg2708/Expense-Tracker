# Expense Tracker Project
# Author: Krish Garg

import pandas as pd
import os

# File to store expenses
FILE_NAME = "expenses.csv"

# Create file if it doesn't exist
if not os.path.exists(FILE_NAME):
    df = pd.DataFrame(columns=["Date", "Category", "Description", "Amount"])
    df.to_csv(FILE_NAME, index=False)

# Load data
df = pd.read_csv(FILE_NAME)

while True:
    print("\nExpense Tracker Menu")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Summary by Category")
    print("4. Monthly Expense Summary")
    print("5. Delete an Expense")
    print("6. Exit")

    choice = input("\nEnter your choice (1-6): ")

    if choice == '1':
        # Add Expense
        date = input("Enter date (YYYY-MM-DD): ")
        category = input("Enter category (Food, Travel, Shopping, etc.): ")
        description = input("Enter description: ")
        try:
            amount = float(input("Enter amount: "))
        except ValueError:
            print("Invalid amount. Please enter a number.")
            continue

        new_entry = pd.DataFrame([[date, category, description, amount]],
                                 columns=["Date", "Category", "Description", "Amount"])
        df = pd.concat([df, new_entry], ignore_index=True)
        df.to_csv(FILE_NAME, index=False)
        print("Expense added successfully.")

    elif choice == '2':
        # View All Expenses
        if df.empty:
            print("No expenses found.")
        else:
            print("\nAll Recorded Expenses:\n")
            print(df.to_string(index=False))

    elif choice == '3':
        # Summary by Category
        if df.empty:
            print("No data to analyze.")
        else:
            summary = df.groupby('Category')['Amount'].sum().reset_index()
            print("\nExpense Summary by Category:\n")
            print(summary.to_string(index=False))

    elif choice == '4':
        # Monthly Expense Summary
        if df.empty:
            print("No data available.")
        else:
            df['Month'] = pd.to_datetime(df['Date'], errors='coerce').dt.to_period('M')
            monthly_summary = df.groupby('Month')['Amount'].sum().reset_index()
            print("\nMonthly Expense Summary:\n")
            print(monthly_summary.to_string(index=False))

    elif choice == '5':
        # Delete an Expense
        if df.empty:
            print("No expenses to delete.")
        else:
            print("\nCurrent Expenses:\n")
            print(df.reset_index().rename(columns={'index': 'ID'}).to_string(index=False))
            try:
                delete_id = int(input("Enter the ID of the expense to delete: "))
                df = df.drop(delete_id).reset_index(drop=True)
                df.to_csv(FILE_NAME, index=False)
                print("Expense deleted successfully.")
            except:
                print("Invalid ID entered.")

    elif choice == '6':
        print("Exiting Expense Tracker. Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")
