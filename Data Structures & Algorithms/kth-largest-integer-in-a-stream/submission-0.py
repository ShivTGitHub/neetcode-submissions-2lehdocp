class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        nums.sort()
        self.arr = nums
        self.kth = k


    def add(self, val: int) -> int:
        self.arr.append(val)
        self.arr.sort()
        return self.arr[-self.kth]



        
