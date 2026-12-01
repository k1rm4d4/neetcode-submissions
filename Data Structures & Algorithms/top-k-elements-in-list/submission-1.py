class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
            # print(Counter(nums))
        c = Counter(nums)
        sc = sorted(c.items(), key=lambda x: x[1], reverse=True)
        # print(sc)
        topk = sc[:k]
        # print(topk)
        res = [ item[0] for item in topk]
        # print(res)
        return res