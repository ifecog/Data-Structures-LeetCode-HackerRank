"""Given a list of accounts where each element accounts[i] is a list of strings, where the first element accounts[i][0] is a name, and the rest of the elements are emails representing emails of the account.

Now, we would like to merge these accounts. Two accounts definitely belong to the same person if there is some common email to both accounts. Note that even if two accounts have the same name, they may belong to different people as people could have the same name. A person can have any number of accounts initially, but all of their accounts definitely have the same name.

After merging the accounts, return the accounts in the following format: the first element of each account is the name, and the rest of the elements are emails in sorted order. The accounts themselves can be returned in any order."""

from collections import defaultdict


def accountsMerge(accounts: list[list[str]]) -> list[list[str]]:
    parent = {}
    
    # Find with path compression
    def find(x):
        if parent[x] != x:
            parent[x] = find(parent[x])
        return parent[x]
    
    # Union 2 emails
    def union(x, y):
        px, py = find(x), find(y)
        parent[py] = px
        
    email_to_name = {}
    
    # 1. Initialize DSU and union emails in the same account
    for account in accounts:
        name = account[0]
        first_email = account[1]
        
        for email in account[1:]:
            if email not in parent:
                parent[email] = email
            email_to_name[email] = name
            union(first_email, email)
            
    # 2. Group emails by root parents
    groups = defaultdict(list)
    for email in parent:
        root = find(email)
        groups[root].append(email)
    
    # 3. Build the result
    result = []
    for root, emails in groups.items():
        name = email_to_name[root]
        result.append([name] + sorted(emails))
    
    return result
    
    
accounts = [
    ["neet","neet@gmail.com","neet_dsa@gmail.com"],
    ["alice","alice@gmail.com"],
    ["neet","bob@gmail.com","neet@gmail.com"],
    ["neet","neetcode@gmail.com"]
]
print(accountsMerge(accounts))