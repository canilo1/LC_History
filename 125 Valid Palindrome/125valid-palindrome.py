class Solution(object):
    def isPalindrome(self, s):
        clean_text = ''.join(char for char in s if char.isalnum()).lower()
        print(clean_text)
        print(s,s[::-1])
        return clean_text == clean_text[::-1]
        