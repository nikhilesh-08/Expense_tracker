# Expense Tracker CLI

A simple command-line expense tracker in Python.

## Installation

Requires Python 3.6+. No external dependencies needed.

## Usage

Run the app:
```bash
python expense_tracker.py
```

### Commands

- `add <amount> <category> <description>` - Add a new expense
- `list` - Show all expenses
- `total [category]` - Show total expenses (optionally by category)
- `summary` - Show expenses grouped by category
- `delete <id>` - Remove an expense
- `help` - Show help
- `exit` - Exit

### Example

```
> add 45.50 food Lunch at cafe
✓ Added expense: $45.50 for Lunch at cafe (food)

> add 120 transport Monthly bus pass
✓ Added expense: $120.00 for Monthly bus pass (transport)

> list
💰 Your Expenses:
--------------------------------------------------------------------------------
[1]  $ 45.50 | food            | Lunch at cafe                  | 2025-11-01
[2] $120.00 | transport        | Monthly bus pass               | 2025-11-01
--------------------------------------------------------------------------------

> total food
💵 Total for 'food': $45.50

> summary
📊 Summary by Category:
----------------------------------------
transport            $    120.00
food                 $     45.50
----------------------------------------
TOTAL                $    165.50

> exit
Goodbye!
```

## Storage

Expenses are saved to `expenses.json` in the same directory.
