class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for val in strs:
            res += str(len(val))
            res += "#"
            res += val
        return res
    def decode(self, s: str) -> List[str]:
        res = []
        while len(s) != 0:
            index = s.find("#")
            length = int(s[:index])
            substr = s[index + 1: index + length + 1]
            res.append(substr)
            s = s[index + length + 1:]
        return res
        
