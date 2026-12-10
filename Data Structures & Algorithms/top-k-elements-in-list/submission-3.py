class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        buckets = [[] for i in range(len(nums) + 1)]
        freq = defaultdict(int)
        for i in nums:
            freq[i] += 1
        for key in freq:
            buckets[freq[key]].append(key)

        ans = []
        for i in range(len(nums), -1, -1):
            a = (k - len(ans))
            if a <= 0:
                return ans
            ans.extend(buckets[i][:a])
        return ans