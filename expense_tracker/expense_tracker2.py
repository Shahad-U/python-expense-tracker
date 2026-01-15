import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

FILE = "C:\HACA\expense_tracker\expenses2.csv"

def load_data():
    try:
        return pd.read_csv(FILE)
    except FileNotFoundError:
        return pd.DataFrame(columns=["Date","Category", "Amount"])
    
def save_data(df):
 df.to_csv(FILE, index=False)

 # Add expense
def add_expense():
    df = load_data()
    date = input("Enter date (YYYY-MM-DD): ")
    
    category = input("Enter category: ")
    amount = float(input("Enter amount: "))

    new_row = {"Date": date,"Category":category, "Amount": amount}
    df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
    save_data(df)
    print("Expense added")

    
# Average expense
def average_expense():
    df = load_data()
    avg = np.mean(df["Amount"])
    print("Average Expense:", avg)

# Monthly report
def monthly_report():
    df = load_data()
    df["Date"] = pd.to_datetime(df["Date"])
    df["Month"] = df["Date"].dt.strftime("%Y-%m")

    report = df.groupby("Month")["Amount"].sum()
    print("\nMonthly Expense Report:")
    print(report)


# Category-wise report
def category_report():
    df = load_data()
    report = df.groupby("Category")["Amount"].sum()
    print("\nCategory-wise Expense Report:")
    print(report)

    report.plot(kind="pie", autopct="%1.1f%%")
    plt.title("Category-wise Expense Distribution")
    plt.ylabel("")   
    plt.show()

    # Visualization
def visualize():
    df = load_data()
    df["Date"] = pd.to_datetime(df["Date"])
    df["Month"] = df["Date"].dt.strftime("%Y-%m")

    monthly = df.groupby("Month")["Amount"].sum()
    monthly.plot(kind="bar")
    plt.title("Monthly Expenses Trend")
    plt.xlabel("Month")
    plt.ylabel("Amount")
    # plt.grid(True)
    plt.show()
# Menu
while True:
    print("""
1. Add Expense
2. Average Expense 
3. Monthly Report
4. Category Report
5. Show Graph
6. Exit
    """)

    choice = input("Enter choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        average_expense()

    elif choice == "3":
        monthly_report()

    elif choice == "4":
        category_report()

    elif choice == "5":
        visualize()

    elif choice == "6":
        break   

    else:
        print("Invalid choice")




