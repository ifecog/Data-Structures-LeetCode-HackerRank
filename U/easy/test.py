from collections import defaultdict, deque


def minTransfers(transactions):
    # Calculatee eeach person's balance
    balances = defaultdict(int)
    for x, y, z in transactions:
        balances[x] -= z
        balances[y] += z
    
    # Get all non-zero balances from the transaction list
    debts = [balance for balance in balances.values() if balance != 0]
    
    def backtrack(start):
        while start < len(debts) and debts[start] == 0:
            start += 1
        if start == len(debts):
            return 0
        
        min_txns = float('inf')
        
        for i in range(start + 1, len(debts)):
            if debts[start] * debts[i] < 0:
                debts[i] += debts[start]
                
                min_txns = min(min_txns, 1 + backtrack(start + 1))
                        
        return min_txns
    
    return backtrack(0)



def wordPatternMatch(pattern: str, s: str) -> bool:
    char_to_str = {}
    used_str = set()

    def backtrack(i, j):
        # Both pattern and string consumed
        if i == len(pattern) and j == len(s):
            return True
        
        # One consumed but not the other
        if i == len(pattern) or j == len(s):
            return False

        ch = pattern[i]

        # Case 1: character already mapped
        if ch in char_to_str:
            mapped = char_to_str[ch]
            if not s.startswith(mapped, j):
                return False
            return backtrack(i + 1, j + len(mapped))

        # Case 2: try new mappings
        for k in range(j + 1, len(s) + 1):
            candidate = s[j:k]
            if candidate in used_str:
                continue

            char_to_str[ch] = candidate
            used_str.add(candidate)

            if backtrack(i + 1, k):
                return True

            # backtrack
            del char_to_str[ch]
            used_str.remove(candidate)

        return False

    return backtrack(0, 0)



def wordPattern(pattern, s):
    word = s.split()
    if len(pattern) != len(word):
        return False
    
    ch_to_word = {}
    word_to_ch = {}
    
    for ch, word in zip(pattern, word):
        if ch in ch_to_word:
            if ch_to_word[ch] != word:
                return False
        else:
            if word in word_to_ch:
                return False
            
            ch_to_word[ch] = word
            word_to_ch[word] = ch
    
    return True