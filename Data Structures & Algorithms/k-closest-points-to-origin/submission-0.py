class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        hp = []
        heapq.heapify(hp)
        for p1, p2 in points:
            heapq.heappush(hp,[(p1*p1 + p2*p2), [p1,p2]])
        res = []
        for i in range(k):
            pp = heapq.heappop(hp)
            res.append(pp[1])
        return res
