class Solution:
    def isPalindrome(self, s: str) -> bool:
        s_char = []

        for c in s.lower():
            if c.isalnum():
                s_char.append(c)

        for i in range(len(s_char) // 2):
            if s_char[i] != s_char[len(s_char)-1-i]:
                return False
        
        return True
