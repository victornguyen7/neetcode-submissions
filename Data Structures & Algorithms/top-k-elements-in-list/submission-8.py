from collections import defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        result = []
        seen = {}

        for num in nums:
            if num not in seen:
                seen[num] = 0
            seen[num] += 1

        for i, value in seen.items():
            if len(result) != k:
                result.append(i)
            else:
                low = 0
                for index in range(k):
                    if seen[result[index]] < seen[result[low]]:
                        low = index
                if value > seen[result[low]]:
                    result[low] = i

        return result