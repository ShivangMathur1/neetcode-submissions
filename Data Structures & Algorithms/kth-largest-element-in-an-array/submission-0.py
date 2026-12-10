class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heap = []
        visited = set()

        for i in nums:
            if i not in visited:
                heapq.heappush(heap, i)
            if len(heap) > k:
                heapq.heappop(heap)
        
        return heap[0]