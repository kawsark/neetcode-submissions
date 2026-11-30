class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        if len(nums) == 1:
            return nums
        
        l, r = 0, len(nums)
        mid = l + (r - l) // 2

        left = self.sortArray(nums[l:mid])
        right = self.sortArray(nums[mid:r])

        return self.merge(left,right)
    

    def merge(self, left, right) -> List[int]:
        i, l, r = 0, 0, 0
        res = [None] * (len(left) + len(right))

        while l < len(left) and r < len(right):
            if left[l] < right[r]:
                next = left[l]
                l += 1
            else:
                next = right[r]
                r += 1
            res[i] = next
            i += 1
        
        ext = left
        e = l
        if r < len(right):
            ext = right
            e = r
        
        while i < len(res):
            res[i] = ext[e]
            i += 1
            e += 1
        
        return res

            

            



        