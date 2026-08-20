class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # [2,6,8,7,5], t = 9
        def twosum(nums, target, ignore) -> tuple[int, int] | None:
            p1, p2 = i + 1, len(nums) - 1
            res = []
            while p1 < p2:
                c = nums[p1] + nums[p2]
                if c == target:
                    res.append([p1, p2])
                    p1 += 1
                    p2 -= 1
                if c < target:
                    p1 += 1
                elif c > target:
                    p2 -= 1
            return res if res else None
        
        res = set()
        snums  = sorted(nums)
        for i in range(len(snums)):
            # store it sorted!
            ctarget = (-1) * snums[i]
            found = twosum(snums, ctarget, i)
            if found:
                for f in found:
                # trip = found + [nums[i]]
                    # if i in f:
                    #     continue
                    trip = [snums[k] for k in f] + [snums[i]]
                    # print(trip)
                    strip = tuple(sorted(trip))
                    if strip not in res:
                        res.add(strip)

        return [list(r) for r in res]