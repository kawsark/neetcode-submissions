class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1
        mid = 0

        # Find pivot
        while l <= r:
            mid = l + ((r - l) // 2)
            if nums[mid] == target:
                return mid

            print(f"{nums[l]}|{nums[mid]}|{nums[r]}")
            if nums[l] <= nums[mid]: # Check the sorted portion
                if target >= nums[l] and target < nums[mid]:
                    r = mid - 1
                else:
                    l = mid + 1
            else: # Check the pivot portion
                if target > nums[mid] and target <= nums[r]:
                    l = mid + 1
                else:
                    r = mid - 1
        
        return -1
        



        