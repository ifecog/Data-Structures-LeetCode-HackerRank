"""We can use run-length encoding (i.e., RLE) to encode a sequence of integers. In a run-length encoded array of even length encoding (0-indexed), for all even i, encoding[i] tells us the number of times that the non-negative integer value encoding[i + 1] is repeated in the sequence.

For example, the sequence arr = [8,8,8,5,5] can be encoded to be encoding = [3,8,2,5]. encoding = [3,8,0,9,2,5] and encoding = [2,8,1,8,2,5] are also valid RLE of arr.
Given a run-length encoded array, design an iterator that iterates through it.

Implement the RLEIterator class:

RLEIterator(int[] encoded) Initializes the object with the encoded array encoded.
int next(int n) Exhausts the next n elements and returns the last element exhausted in this way. If there is no element left to exhaust, return -1 instead."""

class RLEIterator:
    def __init__(self, encoding: list[int]):
        self.encoding = encoding
        self.index = 0
        
    
    def next(self, n: int) -> int:
        while self.index < len(self.encoding):
            if self.encoding[self.index] >= n:
                # Consume n elements from the current sum
                self.encoding[self.index] -= n
                
                return self.encoding[self.index + 1]
            
            else:
                # Move the next run, reducing n accordingly
                n -= self.encoding[self.index]
                self.index += 2
        
        return -1
    
# Example usage
encoding = [3, 8, 0, 9, 2, 5]
rle_iterator = RLEIterator(encoding)
print(rle_iterator.next(2))  # Exhausts 2 elements, returns 8
print(rle_iterator.next(1))  # Exhausts 1 element, returns 8
print(rle_iterator.next(1))  # Exhausts 1 element, returns 5
print(rle_iterator.next(2))  # No elements left, returns -1