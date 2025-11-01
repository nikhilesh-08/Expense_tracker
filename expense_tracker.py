import json
import os
from datetime import datetime

EXPENSE_FILE = "expenses.json"

def load_expenses():
    """Load expenses from JSON file"""
    if os.path.exists(EXPENSE_FILE):
        with open(EXPENSE_FILE, 'r') as f:
            return json.load(f)
    return []

def save_expenses(expenses):
    """Save expenses to JSON file"""
    with open(EXPENSE_FILE, 'w') as f:
        json.dump(expenses, f, indent=2)

def add_expense(amount, category, description):
    """Add a new expense"""
    try:
        amount = float(amount)
        expenses = load_expenses()
        expense = {
            'id': len(expenses) + 1,
            'amount': amount,
            'category': category,
            'description': description,
            'date': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        expenses.append(expense)
        save_expenses(expenses)
        print(f"✓ Added expense: ${amount:.2f} for {description} ({category})")
    except ValueError:
        print("Error: Amount must be a number")

def list_expenses():
    """List all expenses"""
    expenses = load_expenses()
    if not expenses:
        print("No expenses found. Add one with 'add <amount> <category> <description>'")
        return
    
    print("\n💰 Your Expenses:")
    print("-" * 80)
    for exp in expenses:
        date = exp['date'].split()[0]
        print(f"[{exp['id']}] ${exp['amount']:>8.2f} | {exp['category']:<15} | {exp['description']:<30} | {date}")
    print("-" * 80)

def total_expenses(category=None):
    """Calculate total expenses, optionally by category"""
    expenses = load_expenses()
    if not expenses:
        print("No expenses found")
        return
    
    if category:
        filtered = [e for e in expenses if e['category'].lower() == category.lower()]
        total = sum(e['amount'] for e in filtered)
        print(f"\n💵 Total for '{category}': ${total:.2f}")
    else:
        total = sum(e['amount'] for e in expenses)
        print(f"\n💵 Total expenses: ${total:.2f}")

def category_summary():
    """Show expenses grouped by category"""
    expenses = load_expenses()
    if not expenses:
        print("No expenses found")
        return
    
    categories = {}
    for exp in expenses:
        cat = exp['category']
        if cat not in categories:
            categories[cat] = 0
        categories[cat] += exp['amount']
    
    print("\n📊 Summary by Category:")
    print("-" * 40)
    for cat, amount in sorted(categories.items(), key=lambda x: x[1], reverse=True):
        print(f"{cat:<20} ${amount:>10.2f}")
    print("-" * 40)
    print(f"{'TOTAL':<20} ${sum(categories.values()):>10.2f}")

def delete_expense(expense_id):
    """Delete an expense"""
    expenses = load_expenses()
    for i, exp in enumerate(expenses):
        if exp['id'] == expense_id:
            desc = exp['description']
            amount = exp['amount']
            expenses.pop(i)
            # Reindex
            for j, e in enumerate(expenses):
                e['id'] = j + 1
            save_expenses(expenses)
            print(f"✗ Deleted: ${amount:.2f} for {desc}")
            return
    print(f"Expense with ID {expense_id} not found")

def show_help():
    """Display help message"""
    print("""
💰 Expense Tracker CLI

Commands:
  add <amount> <category> <description>  - Add a new expense
  list                                   - List all expenses
  total [category]                       - Show total (optionally by category)
  summary                                - Show summary by category
  delete <id>                            - Delete an expense
  help                                   - Show this help message
  exit                                   - Exit the application

Examples:
  add 45.50 food Lunch at cafe
  add 120 transport Monthly bus pass
  total food
  delete 1
    """)

def main():
    """Main CLI loop"""
    print("Welcome to Expense Tracker CLI! Type 'help' for commands.")
    
    while True:
        try:
            command = input("\n> ").strip().split(' ', 3)
            
            if not command or command[0] == '':
                continue
            
            action = command[0].lower()
            
            if action == 'exit':
                print("Goodbye!")
                break
            elif action == 'help':
                show_help()
            elif action == 'list':
                list_expenses()
            elif action == 'summary':
                category_summary()
            elif action == 'add':
                if len(command) < 4:
                    print("Usage: add <amount> <category> <description>")
                else:
                    add_expense(command[1], command[2], command[3])
            elif action == 'total':
                if len(command) > 1:
                    total_expenses(command[1])
                else:
                    total_expenses()
            elif action == 'delete':
                if len(command) < 2:
                    print("Usage: delete <id>")
                else:
                    try:
                        delete_expense(int(command[1]))
                    except ValueError:
                        print("Please provide a valid expense ID")
            else:
                print(f"Unknown command: {action}. Type 'help' for commands.")
        
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
