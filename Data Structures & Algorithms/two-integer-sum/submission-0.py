class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        smap = {}
        for idx in range(len(nums)):
            s = target - nums[idx]
            if nums[idx] in smap:
                return sorted([idx, smap[nums[idx]]])
            smap[s] = idx

