"""A group of friends went on holiday and sometimes lent each other money. For example, Alice paid for Bill's lunch for $10. Then later Chris gave Alice $5 for a taxi ride. We can model each transaction as a tuple (x, y, z) which means person x gave person y $z. Assuming Alice, Bill, and Chris are person 0, 1, and 2 respectively (0, 1, 2 are the person's ID), the transactions can be represented as [[0, 1, 10], [2, 0, 5]].

Given a list of transactions between a group of people, return the minimum number of transactions required to settle the debt.

Note:

    A transaction will be given as a tuple (x, y, z). Note that x ≠ y and z > 0.
    Person's IDs may not be linear, e.g. we could have the persons 0, 1, 2 or we could also have the persons 0, 2, 6.
"""

from collections import defaultdict

def minTransfers(transactions):
    # 1. Calculate each person's net balance
    balances = defaultdict(int)
    for x, y, z in transactions:
        balances[x] -= z
        balances[y] += z

    # 2. Get all non-zero balances from the transactions list
    debts = [balance for balance in balances.values() if balance != 0]
    
    # 3. Backtrack function to find the minimal number of transactions
    def backtrack(start):
        # Skip already settled debts
        while start < len(debts) and debts[start] == 0:
            start += 1
        
        if start == len(debts):
            return 0
        
        min_transactions = float('inf')
        for i in range(start + 1, len(debts)):
            if debts[i] * debts[start] < 0:
                # Settle as much as possible
                debts[i] += debts[start]
                
                # Recurse to settle remaining debts
                min_transactions = min(min_transactions, 1 + backtrack(start + 1))
                
                # Backtrack
                debts[i] -= debts[start]
                
        return min_transactions
    
    return backtrack(0)

# Example usage
txn = [[0,1,10], [1,0,1], [1,2,5], [2,0,5]]
print(minTransfers(txn))
    