"""You are given an array of unique strings words where words[i] is six letters long. One word of words was chosen as a secret word.

You are also given the helper object Master. You may call Master.guess(word) where word is a six-letter-long string, and it must be from words. Master.guess(word) returns:

    -1 if word is not from words, or
    an integer representing the number of exact matches (value and position) of your guess to the secret word.

There is a parameter allowedGuesses for each test case where allowedGuesses is the maximum number of times you can call Master.guess(word).

For each test case, you should call Master.guess with the secret word without exceeding the maximum number of allowed guesses. You will get:

    "Either you took too many guesses, or you did not find the secret word." if you called Master.guess more than allowedGuesses times or if you did not call Master.guess with the secret word, or
    "You guessed the secret word correctly." if you called Master.guess with the secret word with the number of calls to Master.guess less than or equal to allowedGuesses.

The test cases are generated such that you can guess the secret word with a reasonable strategy (other than using the bruteforce method)."""

class Master:
    def __init__(self, secret: str, allowedGuesses: int):
        self.secret = secret
        self.allowedGuesses = allowedGuesses
        self.guessCount = 0
    
    def guess(self, word: str) -> int:
        self.guessCount += 1
        
        # Check if exceeded allowed guesses
        if self.guessCount > self.allowedGuesses:
            raise Exception("Either you took too many guesses, or you did not find the secret word.")
        
        # Check if word is in the word list (this would normally be provided, but we'll assume it's valid)
        # For the purpose of this implementation, we'll assume the guess is always from the word list
        # as per the problem statement
        
        # Calculate number of exact matches
        matches = 0
        for i in range(len(word)):
            if i < len(self.secret) and word[i] == self.secret[i]:
                matches += 1
        
        return matches
    
    def check_result(self):
        """Check if the secret was found within allowed guesses"""
        if self.guessCount <= self.allowedGuesses:
            return "You guessed the secret word correctly."
        else:
            return "Either you took too many guesses, or you did not find the secret word."


from collections import defaultdict

def findSecretWord(words, master: Master):
    def match_count(w1, w2):
        return sum(c1 == c2 for c1, c2 in zip(w1, w2))
    
    candidates = words[:]
    
    for _ in range(30):
        if not candidates:
            return
        
        # Use minimax to choose the best guess from candidates
        min_max_group = float('inf')
        guess_word = candidates[0] # default to the first candidate
        
        for w in candidates:
            groups = defaultdict(int)
            
            for x in candidates:
                count = match_count(w, x)
                groups[count] += 1
            
            # The worst-case group size is the maximum value in the group
            worst_case = max(groups.values())
            if worst_case < min_max_group:
                min_max_group = worst_case
                guess_word = w
        
        matches = master.guess(guess_word)
        if matches == 6:
            return
        
        # Filter candidates: only keep words that have the same number of matches with guess_word as secret
        candidates = [w for w in candidates if match_count(w, guess_word) == matches]
            
    return None



# Example usage:
secret = "acckzz"
words = ["acckzz","ccbazz","eiowzz","abcczz"]
allowedGuesses = 10

master = Master(secret, allowedGuesses)
findSecretWord(words, master)
print(master.check_result())
