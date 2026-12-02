class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # original sorted in asc
        # all elements are unique

        left = 0
        right = len(nums) - 1

        # use rotate in min array first to find pivot
        while left < right:
            mid = (right + left) // 2

            # if there is a upward trend (mid is still a candidate)
            if nums[mid] < nums[right]:
                right = mid
                
            # if there is a downward trend, mid is no longer a candidate
            elif nums[mid] > nums[right]:
                left = mid + 1
            
        pivot = right

        if pivot > 0:

            # now the array is split into two: 0 to pivot and pivot to end
            if nums[0] <= target <= nums[pivot - 1]:
                left = 0
                right = pivot -1

            elif nums[pivot] <= target <= nums[len(nums) - 1]:
                left = pivot
                right = len(nums) - 1

        else:
            left = 0
            right = len(nums) - 1

        # binary search the array
        while left <= right:
            mid = (right + left) // 2

            if nums[mid] < target:
                left = mid + 1
                
            elif nums[mid] > target:
                right = mid - 1
            
            else:
                return mid
        
        return -1