class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1
        mid = l
        res = (l, nums[l]) # (idx, val)

        # Find pivot
        while l <= r:
            if nums[l] < nums[r]: # Sorted subarray 
                if nums[l] < res[1]:
                    res = (l, nums[l])
                break

            mid = l + ((r - l) // 2)
            #print(f"{nums[l]}|{nums[mid]}|{nums[r]}")
            if nums[l] <= nums[mid]:
                l = mid + 1
            else:
                r = mid - 1
            
            if nums[mid] < res[1]:
                res = (mid,nums[mid])
        
        if target <= nums[-1]: # Pick right subarray
            l = res[0]
            r = len(nums) - 1
        else: # Pick left subarray
            l = 0
            r = res[0]

        # Standard Binary search
        while l <= r:
            mid = l + ((r - l) // 2)
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                l = mid + 1
            else:
                r = mid - 1
        
        return -1
        



        