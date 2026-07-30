class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        nfreq = Counter(nums)
        # print(nfreq)
        nfreq_pairs = list(nfreq.items())
        # print(nfreq_pairs)
        nfreq_pairs.sort(key=lambda x: x[1], reverse=True)
        # print(nfreq_pairs)
        idx=0
        res = []
        while idx < k:
            # print(f"Adding..{nfreq_pairs[idx][0]}")
            res.append(nfreq_pairs[idx][0]) 
            idx += 1
        return res