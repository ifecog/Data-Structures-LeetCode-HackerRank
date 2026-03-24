"""Sample Input
array = ["bomb", "book", "g","gift", "go", "goal", "goat", "gum","xray","yellow","zebra"]
prefix = "go"
Sample Output
3
Problem Statement
Given the sorted array and prefix, return the number of elements in the array that start with the prefix value. I started by giving a linear approach which takes O(n * k) time complexity (n - length of array, k - length of prefix)."""


def numOfElements(arr, prefix):
    n = len(arr)
    
    def lower_bound(target):
        left, right = 0, n
        while left < right:
            mid = (left + right) // 2
        
            if arr[mid] < target:
                left = mid + 1
            else:
                right = mid

        return left
    
    left_index = lower_bound(prefix)
    right_index = lower_bound(prefix + '{')
    
    """We use  + '{' because in ASCII, '{' comes immediately after 'z' """
    
    return arr[left_index:right_index]
    return right_index - left_index
        

array = ["bomb", "book", "g","gift", "go", "goal", "goat", "gum","xray","yellow","zebra"]
prefix = "go"
print(numOfElements(array, prefix))