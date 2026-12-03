class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)

        lprd = []
        # [1, 1, 2, 6]
        for i in range(n):
            computed = 1 if i==0 else lprd[i-1] * nums[i-1]
            lprd.append(computed)
        # print(lprd)

        rprd = [1]*n
        # [24, 12, 4, 1]
        for i in range(n-1, -1, -1): # [3,2,1,0]
            computed = 1 if i==n-1 else rprd[i+1] * nums[i+1]
            rprd[i] = computed
        # print(rprd)

        res = [1] * n
        for i in range(n):
            computed = lprd[i] * rprd[i]
            res[i] = computed
        return res