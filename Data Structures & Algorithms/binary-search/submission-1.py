class Solution:
    def search(self, nums: List[int], target: int) -> int:
        a = 0
        b = len(nums) - 1

        while a <= b:
            m = (a + b )// 2
            # print(a, b, m)
            if nums[m] == target:
                return m
            elif nums[m] > target:
                b = m - 1
            else:
                a = m + 1
        return -1