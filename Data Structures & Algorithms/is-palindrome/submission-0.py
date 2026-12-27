class Solution:
    def isPalindrome(self, s: str) -> bool:
        alpanum_str = ''.join(c for c in s if c.isalnum()).lower()
        if alpanum_str == alpanum_str[::-1]:
            return True
        else:
            return False
