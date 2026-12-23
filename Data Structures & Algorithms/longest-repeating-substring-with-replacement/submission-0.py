
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        i = 0
        best = 0

        for j in range(len(s)):
            char = s[j]

            if char in count:
                count[char] += 1
            else:
                count[char] = 1

            most_common = max(count.values())
            window = j - i + 1
            replacement_window = window - most_common

            while replacement_window > k:
                char = s[i]
                count[char] -= 1
                i += 1

                most_common = max(count.values())
                window = j - i + 1
                replacement_window = window - most_common

            if window > best:
                best = window

        return best
