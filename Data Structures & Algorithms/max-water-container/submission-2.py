class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights) - 1
        ans = 0

        while l < r:
            area = min(heights[l], heights[r]) * (r - l)
            ans = max(ans, area)

            # Always move the shorter wall inward to seek a taller wall
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1

        return ans

        