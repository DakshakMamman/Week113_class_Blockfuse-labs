#  Task 3: Expense Tracker
def record_expenses(expenses, **items):
    """
    Record multiple expenses in a temporary expense dictionary.
    
    Parameters:
    expenses: Existing dictionary to store expenses.
    items: Key-value pairs of expenses (e.g., food=2500, transport=1500)
    
    Example:
        expenses = {}
        record_expenses(expenses, food=2500, transport=1500, books=3000)
        print(expenses["food"])  # should return 2500 
    """
    for category, amount in items.items():
        expenses[category] = amount
expenses = {}
record_expenses(expenses, food=2500, transport=1500, books=3000)

print(expenses["food"])       

