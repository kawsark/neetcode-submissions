class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums.sort()
        #print(f"{nums}")
        l, r = 0, 0
        res = 0
        while r < len(nums):
            newres = 1
            while r < len(nums) and (nums[r] == (nums[r-1] + 1) or nums[r] == nums[r-1]):
                if nums[r] == (nums[r-1]+1):
                    newres += 1
                r += 1
            res = max(res,newres)
            l = r
            r += 1
        
        return res
        

        