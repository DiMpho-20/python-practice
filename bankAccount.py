class BankAccount:
    #deposit, withdraw, and transaction history
    def __init__(self,owner,balance=0):
        self._balance=balance
        self.owner=owner
        self.transactions=[]
        

    def deposit(self,amount):
        self._balance+=amount
        self.transactions.append(f'Deposited {amount}')
        return self._balance
    
    def withdraw(self,amount):
        if amount>self._balance:
            return f' Insufficient funds'
        
        self._balance-=amount
        self.transactions.append(f'Withdrew {amount}')
        return self._balance
    
    def transaction_history(self):
        return self.transactions
    
acc = BankAccount("Dineo")
acc.deposit(500)
acc.withdraw(200)
print(acc.transaction_history())
print(acc._balance) 