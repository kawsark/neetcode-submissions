class Solution:
    def search(self, nums: List[int], target: int) -> bool:
        l, r = 0, len(nums) - 1
        mid = l
        while l <= r:
            mid = l + (r - l) // 2
            if nums[mid] == target:
                return True
            
            if nums[l] < nums[mid]: # left is sorted
                if target < nums[mid] and target >= nums[l]:
                    r = mid - 1
                else:
                    l = mid + 1
            
            elif nums[l] > nums[mid]: # right is sorted
                if target > nums[mid] and target <= nums[r]:
                    l = mid + 1
                else:
                    r = mid - 1

            elif nums[l] == nums[mid]: # Unsure
                    l = l + 1
        
        return False



        