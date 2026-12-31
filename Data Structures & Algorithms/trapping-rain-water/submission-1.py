class Solution:
    def trap(self, height: List[int]) -> int:
        l = 0
        r = len(height) - 1
        left = 0
        right = 0
        res = 0
        while l < r:
            left = max(left, height[l])
            right = max(right, height[r])

            if left < right:
                res += left - height[l]
                l += 1
            elif right < left:
                res += right - height[r]
                r -= 1
            elif left == right:
                res += left - height[l]
                l += 1
        return res
