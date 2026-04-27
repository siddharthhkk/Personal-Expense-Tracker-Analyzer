"""
Personal Expense Tracker & Analyzer
Tracks daily expenses, categorizes them, and provides insightful analytics.
"""

import json
import uuid
from datetime import datetime
from pathlib import Path


DATA_FILE = Path(__file__).parent / "expenses.json"


def initialize_data():
    """Initialize the expenses data file if it doesn't exist."""
    if not DATA_FILE.exists():
        with open(DATA_FILE, "w") as f:
            json.dump([], f)


def add_expense(category: str, amount: float, description: str = "") -> dict:
    if amount <= 0:
        raise ValueError("Amount must be positive")
    if not category or not isinstance(category, str):
        raise ValueError("Category must be a non-empty string")
    
    initialize_data()
    
    expense = {
        "id": str(uuid.uuid4()),
        "category": category.strip(),
        "amount": round(amount, 2),
        "description": description.strip(),
        "date": datetime.now().isoformat()
    }
    
    with open(DATA_FILE, "r") as f:
        expenses = json.load(f)
    
    expenses.append(expense)
    
    with open(DATA_FILE, "w") as f:
        json.dump(expenses, f, indent=2)
    
    return expense


def calculate_total(category: str = None) -> float:
    initialize_data()
    
    with open(DATA_FILE, "r") as f:
        expenses = json.load(f)
    
    if category is None:
        return round(sum(e["amount"] for e in expenses), 2)
    else:
        return round(sum(e["amount"] for e in expenses if e["category"].lower() == category.lower()), 2)


def get_spending_by_category() -> dict:
    initialize_data()
    
    with open(DATA_FILE, "r") as f:
        expenses = json.load(f)
    
    spending = {}
    for expense in expenses:
        category = expense["category"]
        spending[category] = spending.get(category, 0) + expense["amount"]
    
    return {k: round(v, 2) for k, v in sorted(spending.items())}


def identify_highest_expense() -> dict:
    initialize_data()
    
    with open(DATA_FILE, "r") as f:
        expenses = json.load(f)
    
    if not expenses:
        return {}
    
    return max(expenses, key=lambda x: x["amount"])


def get_monthly_summary(year: int = None, month: int = None) -> dict:
    now = datetime.now()
    year = year or now.year
    month = month or now.month
    
    initialize_data()
    
    with open(DATA_FILE, "r") as f:
        expenses = json.load(f)
    
    monthly_expenses = []
    for expense in expenses:
        expense_date = datetime.fromisoformat(expense["date"])
        if expense_date.year == year and expense_date.month == month:
            monthly_expenses.append(expense)
    
    total = round(sum(e["amount"] for e in monthly_expenses), 2)
    by_category = {}
    for expense in monthly_expenses:
        cat = expense["category"]
        by_category[cat] = by_category.get(cat, 0) + expense["amount"]
    
    return {
        "year": year,
        "month": month,
        "total": total,
        "by_category": {k: round(v, 2) for k, v in sorted(by_category.items())},
        "expense_count": len(monthly_expenses)
    }


def get_all_expenses() -> list:
    initialize_data()
    
    with open(DATA_FILE, "r") as f:
        expenses = json.load(f)
    
    return expenses


def delete_expense(expense_id: str) -> bool:
    initialize_data()
    
    with open(DATA_FILE, "r") as f:
        expenses = json.load(f)
    
    original_count = len(expenses)
    expenses = [e for e in expenses if e["id"] != expense_id]
    
    with open(DATA_FILE, "w") as f:
        json.dump(expenses, f, indent=2)
    
    return len(expenses) < original_count


def main():
    print("=" * 50)
    print("  Personal Expense Tracker & Analyzer")
    print("=" * 50)
    
    while True:
        print("\nOptions:")
        print("1. Add expense")
        print("2. View all expenses")
        print("3. View spending by category")
        print("4. View total spending")
        print("5. View monthly summary")
        print("6. Find highest expense")
        print("7. Exit")
        
        choice = input("\nEnter your choice (1-7): ").strip()
        
        if choice == "1":
            try:
                category = input("Category (e.g., Food, Transport, Entertainment): ").strip()
                amount = float(input("Amount: "))
                description = input("Description (optional): ").strip()
                expense = add_expense(category, amount, description)
                print(f"✓ Expense added: {category} - ${amount:.2f}")
            except ValueError as e:
                print(f"✗ Error: {e}")
        
        elif choice == "2":
            expenses = get_all_expenses()
            if not expenses:
                print("No expenses recorded yet.")
            else:
                print("\nAll Expenses:")
                for exp in expenses:
                    date = datetime.fromisoformat(exp["date"]).strftime("%Y-%m-%d %H:%M")
                    desc = f" ({exp['description']})" if exp['description'] else ""
                    print(f"  {exp['category']:15} ${exp['amount']:8.2f}  {date}{desc}")
        
        elif choice == "3":
            spending = get_spending_by_category()
            if not spending:
                print("No expenses recorded yet.")
            else:
                print("\nSpending by Category:")
                for category, total in spending.items():
                    print(f"  {category:20} ${total:8.2f}")
        
        elif choice == "4":
            total = calculate_total()
            print(f"\nTotal Spending: ${total:.2f}")
        
        elif choice == "5":
            try:
                month = int(input("Month (1-12): "))
                year = int(input("Year (YYYY): "))
                summary = get_monthly_summary(year, month)
                print(f"\nSummary for {summary['month']}/{summary['year']}:")
                print(f"  Total: ${summary['total']:.2f}")
                print(f"  Expenses: {summary['expense_count']}")
                if summary['by_category']:
                    print("  By Category:")
                    for cat, amt in summary['by_category'].items():
                        print(f"    {cat:18} ${amt:8.2f}")
            except ValueError:
                print("✗ Invalid input")
        
        elif choice == "6":
            highest = identify_highest_expense()
            if highest:
                date = datetime.fromisoformat(highest["date"]).strftime("%Y-%m-%d")
                print(f"\nHighest Expense: {highest['category']} - ${highest['amount']:.2f} on {date}")
            else:
                print("No expenses recorded yet.")
        
        elif choice == "7":
            print("Goodbye!")
            break
        
        else:
            print("✗ Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
