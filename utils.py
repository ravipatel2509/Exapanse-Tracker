def calculate_total(expenses):
    """
    Calculates the total amount of all expenses.
    Uses a simple loop to sum the amounts.
    """
    total = 0
    for expense in expenses:
        # accessing text by key since we store them as dicts in the session state usually
        # or we might store objects. Let's handle dicts as that's the requirement "list of dictionaries"
        total += expense['amount']
    return total

def summarize_by_category(expenses):
    """
    Groups expenses by category and sums their amounts.
    Returns a dictionary suitable for plotting.
    """
    summary = {}
    for expense in expenses:
        category = expense['category']
        amount = expense['amount']
        
        if category in summary:
            summary[category] += amount
        else:
            summary[category] = amount
            
    return summary

import json
import os
from datetime import date

# Custom encoder for date objects
class DateEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, date):
            return obj.isoformat()
        return json.JSONEncoder.default(self, obj)

def load_expenses(filepath='expenses.json'):
    """
    Loads expenses from a JSON file.
    Returns a list of dictionaries.
    """
    if not os.path.exists(filepath):
        return []
    
    try:
        with open(filepath, 'r') as f:
            expenses = json.load(f)
            # Convert date strings back to objects if needed, 
            # but Streamlit/App logic might handle strings or objects.
            # For simplicity, keeping them as matching the loaded JSON type (strings usually).
            # If the app expects date objects, we might need conversion.
            # Looking at app.py: Expense(date, ...) -> st.date_input returns date object.
            # expense_obj.to_dict() probably keeps it as date object?
            # JSON will save as string. So we need to convert back to date objects if the app logic relies on it.
            # Let's check if we strictly need to convert back. 
            # Sorting/filtering by date might need it.
            # Let's convert 'date' field back to datetime.date object.
            for e in expenses:
                if 'date' in e and isinstance(e['date'], str):
                    try:
                        e['date'] = date.fromisoformat(e['date'])
                    except ValueError:
                        pass # Keep as string if format fails
            return expenses
    except (json.JSONDecodeError, IOError):
        return []

def save_expenses(expenses, filepath='expenses.json'):
    """
    Saves the list of expenses to a JSON file.
    """
    try:
        with open(filepath, 'w') as f:
            json.dump(expenses, f, cls=DateEncoder, indent=4)
    except IOError as e:
        print(f"Error saving expenses details: {e}")
