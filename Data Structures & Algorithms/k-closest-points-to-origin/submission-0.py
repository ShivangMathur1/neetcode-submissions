class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        
        for i, j in points:
            magnitude = math.sqrt(i * i + j * j)
            heapq.heappush(heap, (-magnitude, i, j))
            if len(heap) > k:
                heapq.heappop(heap)
        
        return [[i, j] for magnitude, i, j in heap]