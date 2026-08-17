class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nset = set(nums)

        maxl = 0
        for n in nums:
            c = n
            cl = 1
            if c - 1 in nset:
                continue

            while c + 1 in nset:
                cl += 1
                c += 1
            if cl > maxl:
                maxl = cl

        return maxl
