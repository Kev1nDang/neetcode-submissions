class Solution:
    def isPalindrome(self, s: str) -> bool:
        one_string = ""
        for char in s:
            if (char.isalpha() or char.isdigit()):
                one_string += char.lower()

        return one_string == one_string[::-1]
        