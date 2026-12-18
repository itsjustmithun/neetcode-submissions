class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
    # using sorting
        # count = []
        # freq = {}
        # for n in nums:
        #     freq[n] = 1 + freq.get(n, 0)

        # # for n, cnt in freq.items():
        # #     count.append([cnt, n])
        # # count.sort()

        # # res = []
        # # while len(res) < k:
        # #     res.append(count.pop()[1])
        # return res

    # using bucket sort
        count = {}
        freq = [[] for i in range(len(nums) + 1)]
        # freq = [[],[],[],[],[],[],[]]

        for n in nums:
            count[n] = 1 + count.get(n, 0)
            # [1,1,1,2,2,3] 
            # 1 -> 3, 2 -> 2, 3 -> 1
        for n, cnt in count.items():
            freq[cnt].append(n)
            # freq = [[],[3],[2],[1],[],[],[]]
        
        res = []
        for i in range(len(freq) - 1, 0, -1):
            for n in freq[i]:
                res.append(n)
                if len(res) == k:
                    return res
        