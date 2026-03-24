"""Given a string s of lower and upper case English letters.

A good string is a string which doesn't have two adjacent characters s[i] and s[i + 1] where:

0 <= i <= s.length - 2
s[i] is a lower-case letter and s[i + 1] is the same letter but in upper-case or vice-versa.
To make the string good, you can choose two adjacent characters that make the string bad and remove them. You can keep doing this until the string becomes good.

Return the string after making it good. The answer is guaranteed to be unique under the given constraints.

Notice that an empty string is also good."""

def makeGood1(s):
    stack = []
    
    for ch in s:
        if not stack or abs(ord(ch) - ord(stack[-1])) != 32:
            stack.append(ch)
        else:
            stack.pop()
    
    return ''.join(stack)


def makeGood(s: str) -> str:
    res = list(s)
    write = 0
    
    for read in range(len(s)):
        if write > 0 and abs(ord(res[read]) - ord(res[write-1])) == 32:
            write -= 1
        else:
            res[write] = res[read]
            write += 1
    
    return ''.join(res[:write])

s = "leEeetcode"
print(makeGood1(s))

import unittest

class TestMakeGood(unittest.TestCase):
    def test_cases(self):
        test_cases = [
            ("leEeetcode", "leetcode", "Basic case"),
            ("abBAc", "c", "Cascading removal"),
            ("", "", "Empty string")
        ]
        
        for s, expected, desc in test_cases:
            with self.subTest(msg=desc):
                self.assertEqual(makeGood(s), expected)

if __name__ == "__main__":
    unittest.main()