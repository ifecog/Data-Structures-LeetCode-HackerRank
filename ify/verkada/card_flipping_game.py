"""You are given two 0-indexed integer arrays fronts and backs of length n, where the ith card has the positive integer fronts[i] printed on the front and backs[i] printed on the back. Initially, each card is placed on a table such that the front number is facing up and the other is facing down. You may flip over any number of cards (possibly zero).

After flipping the cards, an integer is considered good if it is facing down on some card and not facing up on any card.

Return the minimum possible good integer after flipping the cards. If there are no good integers, return 0."""

def flipgame(fronts, backs):
    banned = {x for i, x in enumerate(fronts) if x == backs[i]}
    candidates = [x for x in fronts + backs if x not in banned]
    print(candidates)
    return min(candidates) if candidates else 0


# Example usage
fronts = [1,2,4,4,7]
backs = [1,3,4,1,3]
print(flipgame(fronts, backs))