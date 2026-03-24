class MountainArray:
   def get(self, index: int) -> int: 
       pass
   def length(self) -> int: 
       pass

class Solution:
    def findInMountainArray(self, target: int, mountain_arr: 'MountainArray') -> int:
        n = mountain_arr.length()
        
        # 1. Find the peak index
        left, right = 0, n - 1
        peak = 0
        while left < right:
            mid = (left + right) // 2
            if mountain_arr.get(mid) < mountain_arr.get(mid + 1):
                left = mid + 1
            else:
                right = mid
        peak = left
        
        # 2. Binary search on the increasing (left) side
        res = self.binarySearch(mountain_arr, target, 0, peak, True)
        if res != -1:
            return res
            
        # 3. Binary search on the decreasing (right) side
        return self.binarySearch(mountain_arr, target, peak + 1, n - 1, False)

    def binarySearch(self, arr, target, left, right, is_increasing):
        while left <= right:
            mid = (left + right) // 2
            val = arr.get(mid)
            if val == target:
                return mid
            
            if is_increasing:
                if val < target:
                    left = mid + 1
                else:
                    right = mid - 1
            else:
                if val > target:
                    left = mid + 1
                else:
                    right = mid - 1
        return -1

mountainArr = [1,2,3,4,5,3,1], target = 3
sol = Solution()
print(sol.findInMountainArray(mountainArr))

