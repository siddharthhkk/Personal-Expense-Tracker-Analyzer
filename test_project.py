"""
Pytest tests for the Personal Expense Tracker
"""

import pytest
import json
from pathlib import Path
from datetime import datetime
import project


# Fixture to manage test data file
@pytest.fixture(autouse=True)
def clean_test_data():
    """Clean up test data before and after each test."""
    test_file = Path(project.__file__).parent / "expenses.json"
    if test_file.exists():
        test_file.unlink()
    
    yield
    
    if test_file.exists():
        test_file.unlink()


class TestAddExpense:
    """Tests for the add_expense function."""
    
    def test_add_expense_valid(self):
        """Test adding a valid expense."""
        expense = project.add_expense("Food", 25.50, "Lunch")
        assert expense["category"] == "Food"
        assert expense["amount"] == 25.50
        assert expense["description"] == "Lunch"
        assert "id" in expense
        assert "date" in expense
    
    def test_add_expense_multiple(self):
        """Test adding multiple expenses."""
        project.add_expense("Food", 10.0)
        project.add_expense("Transport", 5.0)
        project.add_expense("Entertainment", 20.0)
        
        expenses = project.get_all_expenses()
        assert len(expenses) == 3
    
    def test_add_expense_negative_amount(self):
        """Test that negative amounts raise an error."""
        with pytest.raises(ValueError):
            project.add_expense("Food", -10.0)
    
    def test_add_expense_zero_amount(self):
        """Test that zero amount raises an error."""
        with pytest.raises(ValueError):
            project.add_expense("Food", 0)
    
    def test_add_expense_invalid_category(self):
        """Test that invalid categories raise an error."""
        with pytest.raises(ValueError):
            project.add_expense("", 10.0)
        
        with pytest.raises(ValueError):
            project.add_expense(None, 10.0)
    
    def test_add_expense_rounding(self):
        """Test that amounts are properly rounded to 2 decimal places."""
        expense = project.add_expense("Food", 10.125)
        assert expense["amount"] == 10.12
    
    def test_add_expense_default_description(self):
        """Test adding expense without description."""
        expense = project.add_expense("Food", 15.0)
        assert expense["description"] == ""


class TestCalculateTotal:
    """Tests for the calculate_total function."""
    
    def test_calculate_total_empty(self):
        """Test total calculation on empty expenses."""
        total = project.calculate_total()
        assert total == 0
    
    def test_calculate_total_all(self):
        """Test calculating total of all expenses."""
        project.add_expense("Food", 10.0)
        project.add_expense("Transport", 5.0)
        project.add_expense("Entertainment", 20.0)
        
        total = project.calculate_total()
        assert total == 35.0
    
    def test_calculate_total_by_category(self):
        """Test calculating total by specific category."""
        project.add_expense("Food", 10.0)
        project.add_expense("Food", 15.0)
        project.add_expense("Transport", 5.0)
        
        food_total = project.calculate_total("Food")
        assert food_total == 25.0
        
        transport_total = project.calculate_total("Transport")
        assert transport_total == 5.0
    
    def test_calculate_total_category_case_insensitive(self):
        """Test that category filtering is case-insensitive."""
        project.add_expense("Food", 10.0)
        project.add_expense("food", 5.0)
        
        total = project.calculate_total("FOOD")
        assert total == 15.0
    
    def test_calculate_total_nonexistent_category(self):
        """Test total for a category with no expenses."""
        project.add_expense("Food", 10.0)
        
        total = project.calculate_total("Nonexistent")
        assert total == 0
    
    def test_calculate_total_rounding(self):
        """Test that total is properly rounded."""
        project.add_expense("Food", 10.11)
        project.add_expense("Food", 10.22)
        project.add_expense("Food", 10.33)
        
        total = project.calculate_total("Food")
        assert total == 30.66


class TestGetSpendingByCategory:
    """Tests for the get_spending_by_category function."""
    
    def test_spending_by_category_empty(self):
        """Test spending breakdown on empty expenses."""
        spending = project.get_spending_by_category()
        assert spending == {}
    
    def test_spending_by_category_single(self):
        """Test spending breakdown with single category."""
        project.add_expense("Food", 25.0)
        spending = project.get_spending_by_category()
        assert spending == {"Food": 25.0}
    
    def test_spending_by_category_multiple(self):
        """Test spending breakdown with multiple categories."""
        project.add_expense("Food", 10.0)
        project.add_expense("Transport", 5.0)
        project.add_expense("Food", 15.0)
        project.add_expense("Entertainment", 20.0)
        
        spending = project.get_spending_by_category()
        assert spending["Food"] == 25.0
        assert spending["Transport"] == 5.0
        assert spending["Entertainment"] == 20.0
    
    def test_spending_by_category_sorted(self):
        """Test that categories are sorted alphabetically."""
        project.add_expense("Zebra", 10.0)
        project.add_expense("Apple", 5.0)
        project.add_expense("Banana", 15.0)
        
        spending = project.get_spending_by_category()
        categories = list(spending.keys())
        assert categories == ["Apple", "Banana", "Zebra"]


class TestIdentifyHighestExpense:
    """Tests for the identify_highest_expense function."""
    
    def test_highest_expense_empty(self):
        """Test finding highest expense when none exist."""
        highest = project.identify_highest_expense()
        assert highest == {}
    
    def test_highest_expense_single(self):
        """Test finding highest expense with one expense."""
        project.add_expense("Food", 50.0, "Dinner")
        highest = project.identify_highest_expense()
        assert highest["amount"] == 50.0
        assert highest["category"] == "Food"
    
    def test_highest_expense_multiple(self):
        """Test finding highest expense with multiple expenses."""
        project.add_expense("Food", 10.0)
        project.add_expense("Transport", 5.0)
        project.add_expense("Entertainment", 100.0)
        project.add_expense("Food", 30.0)
        
        highest = project.identify_highest_expense()
        assert highest["amount"] == 100.0
        assert highest["category"] == "Entertainment"
    
    def test_highest_expense_ties(self):
        """Test finding highest expense when there are ties (returns first one)."""
        exp1 = project.add_expense("Food", 50.0)
        project.add_expense("Transport", 50.0)
        
        highest = project.identify_highest_expense()
        assert highest["amount"] == 50.0


class TestGetMonthlySummary:
    """Tests for the get_monthly_summary function."""
    
    def test_monthly_summary_current_month_empty(self):
        """Test monthly summary for current month with no expenses."""
        summary = project.get_monthly_summary()
        assert summary["total"] == 0
        assert summary["expense_count"] == 0
        assert summary["by_category"] == {}
    
    def test_monthly_summary_current_month(self):
        """Test monthly summary for current month with expenses."""
        project.add_expense("Food", 10.0)
        project.add_expense("Transport", 5.0)
        project.add_expense("Food", 15.0)
        
        summary = project.get_monthly_summary()
        assert summary["total"] == 30.0
        assert summary["expense_count"] == 3
        assert summary["by_category"]["Food"] == 25.0
        assert summary["by_category"]["Transport"] == 5.0
    
    def test_monthly_summary_specific_month(self):
        """Test getting summary for a specific month."""
        project.add_expense("Food", 10.0)
        project.add_expense("Transport", 5.0)
        
        summary = project.get_monthly_summary(2026, 4)
        assert summary["year"] == 2026
        assert summary["month"] == 4
        assert summary["total"] == 15.0
    
    def test_monthly_summary_nonexistent_month(self):
        """Test monthly summary for month with no expenses."""
        project.add_expense("Food", 10.0)
        
        summary = project.get_monthly_summary(2020, 1)
        assert summary["total"] == 0
        assert summary["expense_count"] == 0


class TestDeleteExpense:
    """Tests for the delete_expense function."""
    
    def test_delete_expense_success(self):
        """Test successful deletion of an expense."""
        exp = project.add_expense("Food", 10.0)
        assert len(project.get_all_expenses()) == 1
        
        deleted = project.delete_expense(exp["id"])
        assert deleted is True
        assert len(project.get_all_expenses()) == 0
    
    def test_delete_expense_not_found(self):
        """Test deletion of non-existent expense."""
        project.add_expense("Food", 10.0)
        
        deleted = project.delete_expense(99999)
        assert deleted is False
        assert len(project.get_all_expenses()) == 1
    
    def test_delete_expense_from_multiple(self):
        """Test deletion of one expense from multiple."""
        exp1 = project.add_expense("Food", 10.0)
        exp2 = project.add_expense("Transport", 5.0)
        exp3 = project.add_expense("Entertainment", 20.0)
        
        initial = project.get_all_expenses()
        assert len(initial) == 3
        
        project.delete_expense(exp2["id"])
        
        remaining = project.get_all_expenses()
        assert len(remaining) == 2
        assert all(e["category"] != "Transport" for e in remaining)


class TestGetAllExpenses:
    """Tests for the get_all_expenses function."""
    
    def test_get_all_expenses_empty(self):
        """Test getting all expenses when none exist."""
        expenses = project.get_all_expenses()
        assert expenses == []
    
    def test_get_all_expenses_multiple(self):
        """Test getting all expenses."""
        project.add_expense("Food", 10.0)
        project.add_expense("Transport", 5.0)
        project.add_expense("Entertainment", 20.0)
        
        expenses = project.get_all_expenses()
        assert len(expenses) == 3


class TestIntegration:
    """Integration tests combining multiple functions."""
    
    def test_complete_workflow(self):
        """Test a complete workflow of adding and analyzing expenses."""
        # Add expenses
        project.add_expense("Food", 25.0, "Breakfast")
        project.add_expense("Transport", 10.0, "Bus fare")
        project.add_expense("Food", 30.0, "Dinner")
        project.add_expense("Entertainment", 50.0, "Movie")
        project.add_expense("Transport", 15.0, "Uber")
        
        # Verify totals
        assert project.calculate_total() == 130.0
        assert project.calculate_total("Food") == 55.0
        assert project.calculate_total("Transport") == 25.0
        
        # Verify breakdown
        spending = project.get_spending_by_category()
        assert len(spending) == 3
        
        # Verify monthly summary
        summary = project.get_monthly_summary()
        assert summary["total"] == 130.0
        assert summary["expense_count"] == 5
        
        # Verify highest expense
        highest = project.identify_highest_expense()
        assert highest["amount"] == 50.0
