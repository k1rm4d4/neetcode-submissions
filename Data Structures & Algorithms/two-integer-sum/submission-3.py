class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        comp = {}
        for i in range(len(nums)):
            if nums[i] in comp:
                if i < comp[nums[i]]:
                    return [i, comp[nums[i]]]
                else:
                    return [comp[nums[i]], i]
            else:
                comp[target-nums[i]] = i