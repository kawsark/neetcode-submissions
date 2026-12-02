class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [None] * (len(nums) + 1)
        prefix[0] = 1
        res = [None] * (len(nums) + 1)

        for i in range(1,len(prefix)):
            prefix[i] = prefix[i-1] * nums[i-1]
        
        p = 1
        for i in range(len(prefix) -1, 0, -1):
            res[i] = prefix[i-1] * p
            prefix[i] = nums[i-1] * p
            p = prefix[i]
        
        return res[1:]
