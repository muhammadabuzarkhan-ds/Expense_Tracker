raw_data = [
    ("2024-01-05", "Groceries", 45.20),
    ("2024-01-10", "Rent", 1200.00),
    ("2024-01-15", "Entertainment", 75.50),
    ("2024-01-20", "Utilities", 150.00),
    ("2024-01-25", "Groceries", 60.00),
    ("2024-02-01", "Rent", 1200.00),
    ("2024-02-05", "Groceries", 55.30),
    ("2024-02-10", "Entertainment", 90.00),
    ("2024-02-15", "Utilities", 160.00),
    ("2024-02-20", "Groceries", 70.00),
    ("2024-02-25", "Entertainment", 120.00),
    ("2024-03-01", "Rent", 1200.00),
    ("2024-03-05", "Groceries", 65.00),
    ("2024-03-10", "Utilities", 155.00),
    ("2024-03-15", "Entertainment", 80.00)]


# find the unique categories in the data using a set comprehension.
def unique_categories(raw_data):
    unique ={ca  for i in raw_data for ca in [i[1]]}
    return unique

def to_listofdictioaries(raw_data):
    lod =[{"date": d,"category":c,"amount": a} for d, c, a in raw_data]
    return lod

def total_spend(raw_data):
    total ={c:sum(a for d, cat, a in raw_data if cat == c) for d, c, a in raw_data}
    return total 

def count_transactions(raw_data):
    from collections import Counter
    counts = Counter(c for d, c, a in raw_data)
    return counts

def group_by_month(raw_data):
    grouped = {}
    for d, c, a in raw_data:
        month = d[:7]  # Extract YYYY-MM
        if month not in grouped:
            grouped[month] = []
        grouped[month].append({"date": d, "category": c, "amount": a})
    return grouped

def big_expenses(raw_data, threshold=50):    
     return ({"date": d, "category": ca, "amount": a} for d, ca, a in raw_data if a > threshold)   


#A function to print the report
def print_report(raw_data): 

    print("Unique Categories:")
    print(unique_categories(raw_data))
    print("\nTotal Spend per Category:")
    for category, total in total_spend(raw_data).items():
        print(f"{category}: ${total:.2f}")
    print("\nTransaction Count per Category:")
    for category, count in count_transactions(raw_data).items():
        print(f"{category}: {count} transactions")
    print("\nTransactions Grouped by Month:")
    for month, transactions in group_by_month(raw_data).items():
        print(f"{month}: {len(transactions)} transactions")
    print("\nBig Expenses (over $50):")
    for expense in big_expenses(raw_data):
        print(expense)  


print_report(raw_data)



