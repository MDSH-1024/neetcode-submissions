class Solution:
    def search(self, nums: List[int], target: int) -> int:
        #finding a min
        
        left = 0
        right = len(nums) - 1
        
        

        min_index = 0

        while left <= right:
            mid = left + (right - left)//2

            if nums[mid] > nums[right]:
                left = mid + 1
            elif nums[mid] < nums[right]:
                right = mid
            else:
                min_index = mid
                break
        

        #finding target

        if target > nums[-1]:
            left = 0
            right = min_index - 1
        elif target < nums[-1]:
            left = min_index
            right = len(nums) - 1
        else:
            return len(nums) - 1
        
        while left <= right:
            mid = left + (right - left)//2

            if target > nums[mid]:
                left = mid + 1
            elif target < nums[mid]:
                right = mid - 1
            elif target == nums[mid]:
                return mid
        
        return -1
              
        