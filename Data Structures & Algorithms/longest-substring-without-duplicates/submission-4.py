class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # put each char into a hashset, if it not moving on and plus one, if it already there, return the total

        seen = set()
        l = 0
        res = 0
        for char in s:
            while char in seen:
                seen.remove(s[l])
                l += 1
            seen.add(char)
            res = max(res, len(seen))
        return res