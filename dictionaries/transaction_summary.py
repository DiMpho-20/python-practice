def transaction_summary(transactions):
    
    transaction={}
    for t in transactions:
        category = t["category"]
        amount = t["amount"]
        if category in transaction:
            transaction[category]+=amount
        else: 
            transaction[category]=amount
    
    return transaction


transactions = [
    {"category": "food", "amount": 150},
    {"category": "transport", "amount": 50},
    {"category": "food", "amount": 200},
    {"category": "entertainment", "amount": 300},
    {"category": "transport", "amount": 80},
    {"category": "food", "amount": 120}
]

print(transaction_summary(transactions))