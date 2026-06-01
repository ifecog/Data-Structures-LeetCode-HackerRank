"""You are given an array books where books[i] = [thicknessi, heighti] indicates the thickness and height of the ith book. You are also given an integer shelfWidth.

We want to place these books in order onto bookcase shelves that have a total width shelfWidth.

We choose some of the books to place on this shelf such that the sum of their thickness is less than or equal to shelfWidth, then build another level of the shelf of the bookcase so that the total height of the bookcase has increased by the maximum height of the books we just put down. We repeat this process until there are no more books to place.

Note that at each step of the above process, the order of the books we place is the same order as the given sequence of books.

For example, if we have an ordered list of 5 books, we might place the first and second book onto the first shelf, the third book on the second shelf, and the fourth and fifth book on the last shelf.
Return the minimum possible height that the total bookshelf can be after placing shelves in this manner.

dp[i] = dp[j] + max_height
"""

# dp[i] is the minimum possible height to arrange the first i books

def minHeightShelves(books, shelfWidth):
    n = len(books)
    dp = [float('inf')] * (n + 1)
    dp[0] = 0  # Base case: no books → 0 height

    for i in range(1, n + 1):
        width, max_height = 0, 0

        # Try placing books j to i-1 on the same shelf
        for j in range(i - 1, -1, -1):
            width += books[j][0]  # Add thickness of book j

            if width > shelfWidth:
                break  # Shelf too full, stop here

            max_height = max(max_height, books[j][1])
            dp[i] = min(dp[i], dp[j] + max_height)

    return dp[n]

        
# Example usage
books = [[1, 3], [2, 4], [3, 2]]
shelf_width = 6
print("Minimum possible bookshelf height:", minHeightShelves(books, shelf_width))