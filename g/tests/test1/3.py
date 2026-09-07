"""Problem: Keyword Context Extraction

You’re given:

A list of words in order

A keyword

An integer k

For every occurrence of keyword, return a string consisting of:

Up to k words before

The keyword itself

Up to k words after

Function Signature
def extractContext(words: List[str], keyword: str, k: int) -> List[str]

Example
words = ["the", "quick", "brown", "fox", "quick", "runs"]
keyword = "quick"
k = 1

Output:
[
  "the quick brown",
  "fox quick runs"
]

Edge Cases

Keyword at the beginning or end

Multiple consecutive keywords

Large input size

Follow-ups

How would you handle a stream of words?

Can this be done without storing the full list?"""

def extractContext(words: list[str], keyword: str, k: int) -> list[str]:
    result = []
    n = len(words)

    for i in range(n):
        # Check if current word is the keyword
        if words[i] == keyword:
            # Compute window bounds safely
            start = max(0, i - k)
            end = min(n - 1, i + k)

            # Extract words in the window and join into a string
            context = " ".join(words[start:end+1])
            result.append(context)

    return result


words = ["the", "quick", "brown", "fox", "quick", "runs"]
keyword = "quick"
k = 1
print(extractContext(words, keyword, k))