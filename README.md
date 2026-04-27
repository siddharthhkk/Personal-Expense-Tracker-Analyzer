# Personal Expense Tracker & Analyzer

#### Video Demo:  <URL HERE>


#### Description:
A comprehensive Python application for tracking daily expenses, categorizing spending, and generating financial insights.

## Features

- **Add Expenses**: Record expenses with category, amount, date, and optional description
- **View All Expenses**: Display complete history of all recorded expenses
- **Calculate Totals**: Get total spending overall or by specific category
- **Spending Breakdown**: Analyze expenses broken down by category
- **Identify Highest Expense**: Quickly find your most expensive single purchase
- **Monthly Summary**: Get detailed spending reports for any month
- **Delete Expenses**: Remove incorrect or duplicate entries
- **Interactive CLI**: User-friendly command-line interface

## Project Structure

```
project/
├── project.py          # Main application with all core functions
├── test_project.py     # Comprehensive pytest test suite
├── requirements.txt    # Project dependencies
├── expenses.json       # Data file (created automatically)
└── README.md           # This file
```

## Installation

1. Navigate to the project directory:
```bash
cd project
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Run Interactive Application

```bash
python project.py
```

This launches an interactive menu where you can:
- Add new expenses
- View expense history
- Analyze spending patterns
- Generate reports


## Functions

### Core Functions

1. **add_expense(category, amount, description="")**
   - Adds a new expense record
   - Returns: expense dictionary with id, category, amount, description, and date

2. **calculate_total(category=None)**
   - Calculates total spending
   - If category specified, returns total for that category only
   - Returns: float (total amount)

3. **get_spending_by_category()**
   - Breaks down total spending by category
   - Returns: dictionary with categories as keys and totals as values

4. **identify_highest_expense()**
   - Finds the single largest expense
   - Returns: expense dictionary or empty dict if no expenses exist

5. **get_monthly_summary(year=None, month=None)**
   - Generates summary for a specific month
   - Returns: dictionary with total, by_category breakdown, and expense_count

### Additional Functions

- **get_all_expenses()**: Retrieve all expense records
- **delete_expense(expense_id)**: Remove an expense by ID
- **initialize_data()**: Initialize the data file

## Testing

Run the test suite using pytest:

```bash
pytest test_project.py -v
```

The test suite includes:
- **TestAddExpense**: 7 tests for expense creation
- **TestCalculateTotal**: 6 tests for total calculations
- **TestGetSpendingByCategory**: 4 tests for category breakdown
- **TestIdentifyHighestExpense**: 4 tests for finding maximum expense
- **TestGetMonthlySummary**: 4 tests for monthly reports
- **TestDeleteExpense**: 3 tests for expense deletion
- **TestGetAllExpenses**: 2 tests for retrieving all expenses
- **TestIntegration**: 1 comprehensive integration test

**Total: 31 comprehensive tests**


## Future Enhancements

Possible improvements for future versions:
- CSV export/import functionality
- Budget setting and alerts
- Data visualization with charts
- Recurring expense templates
- Multi-user support
- Database backend (SQLite/PostgreSQL)
- Web interface with Flask/Django
