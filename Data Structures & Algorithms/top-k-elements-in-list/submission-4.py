class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        numsmap = {}
        for n in nums:
            if n not in numsmap:
                numsmap[n] = 0
            numsmap[n] += 1
        
        min_heap = []
        for key in numsmap:
            freq = numsmap[key]
            min_heap.append([freq, key])
        
        min_heap.sort()
        res = []
        for idx in range(k):
            res.append(min_heap[len(min_heap)-idx-1][1])

        return res
            


        