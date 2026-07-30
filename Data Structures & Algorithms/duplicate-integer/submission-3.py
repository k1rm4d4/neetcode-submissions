class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        c = Counter(nums)
        for counts in c.values():
            if counts > 1:
                return True
        return False