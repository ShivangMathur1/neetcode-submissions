class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        freqArray = [[] for i in range(len(nums) + 1)]
        for i in nums:
            freq[i] = 1 + freq.get(i, 0)
        
        for i, count in freq.items():
            freqArray[count].append(i)
        
        ans = []
        for count in range(len(freqArray) - 1, 0, -1):
            for i in freqArray[count]:
                ans.append(i)
                if len(ans) == k:
                    return ans

        return ans