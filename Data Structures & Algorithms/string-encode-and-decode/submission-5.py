class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""
        for word in strs:
            result += word + "~"
        return result

    def decode(self, s: str) -> List[str]:
        result = []
        start = 0
        end = 0
        for char in s:
            if char == "~":
                result.append(s[start:end])
                start = end+1
            end+=1
        return result

                