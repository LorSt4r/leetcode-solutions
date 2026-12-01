class Solution:
    def maxArea(self, height: list[int]) -> int:
        l = 0
        r = len(height) - 1
        maxArea = (r - l) * min(height[l],height[r])
        while l < r:
            if height[l] <= height[r]:
                l += 1
                maxArea = max(maxArea,(r - l) * min(height[l],height[r]))
            else:
                r -= 1
                maxArea = max(maxArea,(r - l) * min(height[l],height[r]))
        return maxArea