class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # water storeage depend on
        # lowest_height in pair * distance of pair
        max_water = 0

        p1, p2 = 0, len(heights) - 1
        while p1 < p2:
            cwater = (p2-p1) * min(heights[p2], heights[p1])
            # print(cwater, max_water)
            if cwater > max_water: 
                max_water = cwater
            if heights[p1] < heights[p2]:
                p1 += 1
            elif heights[p1] > heights[p2]:
                p2 -= 1
            else: # hp1 = hp2
                p1 += 1
                p2 -= 1
        return max_water


        