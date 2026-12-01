class TimeMap:

    def __init__(self):
        self.time_map = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        nums = self.time_map.get(key,[])
        nums.append((timestamp, value))
        self.time_map[key] = nums

    def get(self, key: str, timestamp: int) -> str:
        nums = self.time_map.get(key,[])
        l, r, = 0, len(nums) - 1
        mid = 0
        res = ""
        
        while l <= r:
            mid = l + (r - l) // 2
            if nums[mid][0] == timestamp:
                return nums[mid][1]
            
            if timestamp < nums[mid][0]:
                r = mid - 1
            else:
                l = mid + 1
                res = nums[mid][1]
        
        return res 
        
