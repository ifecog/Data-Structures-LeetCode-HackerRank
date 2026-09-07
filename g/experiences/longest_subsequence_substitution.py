"""Given an array of integers, find the longest non-decreasing contiguous subsequence you can achieve by performing at most one substitution — replacing all occurrences of a single value with any integer of your choice.
Return the length of the longest such subsequence."""

def longest_nondecreasing_with_substitution(nums: list[int]) -> int:
    if not nums:
        return 0
    n = len(nums)

    def longest_run(arr: list[int]) -> int:
        max_len = curr_len = 1
        for i in range(1, len(arr)):
            if arr[i] >= arr[i - 1]:  # FIX: >= not > for non-decreasing
                curr_len += 1
                max_len = max(max_len, curr_len)
            else:
                curr_len = 1
        return max_len

    best = longest_run(nums)

    unique_values = set(nums)
    for v in unique_values:
        candidates = set()

        for i in range(n):
            if nums[i] == v:
                if i > 0 and nums[i - 1] != v:
                    candidates.add(nums[i - 1])   # left neighbor
                if i < n - 1 and nums[i + 1] != v:
                    candidates.add(nums[i + 1])   # right neighbor

        candidates.add(v)  # try no substitution

        for replacement in candidates:
            substituted = [replacement if x == v else x for x in nums]
            best = max(best, longest_run(substituted))

    return best


# Tests
print(longest_nondecreasing_with_substitution([1, 7, 7, 2, 3, 7, 6, -20]))  # 4
# print(longest_nondecreasing_with_substitution([1, 1, 1, 1]))                  # 4 (all same)
# print(longest_nondecreasing_with_substitution([5, 4, 3, 2, 1]))               # 2 (replace any)
# print(longest_nondecreasing_with_substitution([1]))                            # 1 (single element)
# print(longest_nondecreasing_with_substitution([]))                             # 0 (empty)
# print(longest_nondecreasing_with_substitution([1, 2, 2, 3, 3]))               # 5 (already sorted)