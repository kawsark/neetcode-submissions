class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numsset = set(nums)
        res = 0
        for n in numsset:
            if (n - 1) in numsset: # Possible continuation
                continue 
            else: # Possible start
                cl = 1
                cn = n
                while (cn + 1) in numsset:
                    cn += 1
                    cl += 1
                res = max(res,cl)
        
        return res
                
        

        