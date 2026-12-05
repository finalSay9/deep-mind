transactions = [
    ["TX001", "John", 500, "SUCCESS"],
    ["TX002", "Mary", 1500, "FAILED"],
    ["TX003", "Peter", 3000, "SUCCESS"],
    ["TX004", "John", 2000, "SUCCESS"],
    ["TX005", "Mary", 800, "SUCCESS"],
    ["TX006", "Peter", 4000, "FAILED"]
]

all_transactions = [
    trans for rows in transactions 
    for trans in rows if "FAILED" in rows
    ]

success = [
    successful for rows in transactions
    for successful in rows if "John" in rows
]

print(all_transactions)
print(success)

