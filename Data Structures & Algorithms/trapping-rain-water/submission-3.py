class Solution:
    def trap(self, height: List[int]) -> int:
        l = 0
        r = len(height) - 1
        left = height[l]
        right = height[r]
        res = 0
        while l < r:
            left = max(left, height[l])
            right = max(right, height[r])

            if left < right:
                res += left - height[l]
                l += 1
            else:
                res += right - height[r]
                r -= 1
        return res
