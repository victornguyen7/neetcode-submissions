class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l = 0
        r = len(numbers) - 1
        res = []
        while l < len(numbers):
            s = numbers[l] + numbers[r]
            if s == target and l != r:
                res.append(l + 1)
                res.append(r + 1)
                break
            elif s < target and l != r:
                l += 1
            elif s > target and l != r:
                r -= 1
            elif r == l:
                l += 1
                r = len(numbers) - 1
        return res