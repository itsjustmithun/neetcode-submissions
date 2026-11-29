class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = []
        freq = {}
        for n in nums:
            freq[n] = 1 + freq.get(n, 0)

        for n, cnt in freq.items():
            count.append([cnt, n])
        count.sort()

        res = []
        while len(res) < k:
            res.append(count.pop()[1])
        return res

        