"""You are given a nested list of integers nestedList. Each element is either an integer or a list whose elements may also be integers or other lists.

The depth of an integer is the number of lists that it is inside of. For example, the nested list [1,[2,2],[[3],2],1] has each integer's value set to its depth. Let maxDepth be the maximum depth of any integer.

The weight of an integer is maxDepth - (the depth of the integer) + 1.

Return the sum of each integer in nestedList multiplied by its weight."""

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


class Solution:
    def __init__(self, nestedList: list[NestedInteger]):
        def getMaxDepth(nestedList, depth):
            max_depth = depth
            
            for el in nestedList:
                if not el.isInteger():
                    max_depth = max(
                        max_depth,
                        getMaxDepth(el.getList(), depth+1)
                    )
            
            return max_depth
        
        max_depth = getMaxDepth(nestedList, 1)
        
        def dfs(nestedList, depth):
            total = 0
            
            for el in nestedList:
                if el.isInteger():
                    total += el.getInteger() * (max_depth - depth + 1)
                else:
                    total += dfs(el.getList(), depth + 1)
            
            return total
        
        return dfs(nestedList, 1)