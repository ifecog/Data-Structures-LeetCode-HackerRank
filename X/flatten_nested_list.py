"""You are given a nested list of integers nestedList. Each element is either an integer or a list whose elements may also be integers or other lists. Implement an iterator to flatten it.

Implement the NestedIterator class:

    NestedIterator(List<NestedInteger> nestedList) Initializes the iterator with the nested list nestedList.
    int next() Returns the next integer in the nested list.
    boolean hasNext() Returns true if there are still some integers in the nested list and false otherwise.

Your code will be tested with the following pseudocode:

initialize iterator with nestedList
res = []
while iterator.hasNext()
    append iterator.next() to the end of res
return res

If res matches the expected flattened list, then your code will be judged as correct."""

class NestedInteger:
    def __init__(self, value):
        if isinstance(value, int):
            self._integer = value
            self._list = None
        else:
            self._integer = None
            self._list = [NestedInteger(x) for x in value]

    def isInteger(self) -> bool:
        return self._integer is not None

    def getInteger(self) -> int:
        return self._integer

    def getList(self) -> ['NestedInteger']:
        return self._list


class NestedIterator:
    def __init__(self, nestedList):
        # Initialize the stack in reverse for correct order processing
        self.stack = nestedList[::-1]
        
    def next(self):
        # Assumes hasNext is called before next
        return self.stack.pop().getInteger()
    
    def hasNext(self):
        # Flatten until we find an integer on top of the stack
        while self.stack:
            top = self.stack[-1]
            if top.isInteger():
                return True
            self.stack.pop()
            self.stack.extend(top.getList()[::-1])
        return False


# Example usage:
nestedList = [NestedInteger([1, 1]), NestedInteger(2), NestedInteger([1, 1])]
i = NestedIterator(nestedList)
res = []
while i.hasNext():
    res.append(i.next())
print(res)  # Output: [1, 1, 2, 1, 1]
