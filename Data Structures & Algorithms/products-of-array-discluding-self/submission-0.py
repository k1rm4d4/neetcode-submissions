class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # [1, 1, 2, 8]
        # [48,24,6,1]
        # [6,4,2,1] --> [1, 6, 24, 48]
        # [48, 24, 12,8]
        n = len(nums)
        rnums = nums[::-1]
        # print(rnums)
        prel = self.get_prepost(nums)
        # print(prel)
        postl = self.get_prepost(rnums, True)
        # print(postl)
        res = []
        for idx in range(len(prel)):
            res.append(prel[idx] * postl[idx])
        return res


    def get_prepost(self, nums, post=False):
        n = len(nums)
        pre = []
        for idx in range(n):
            if idx -1 < 0:
                pre.append(1)
            else:
                pre.append(nums[idx - 1] * pre[-1])
        # print(pre)
        return pre if not post else pre[::-1]

                
