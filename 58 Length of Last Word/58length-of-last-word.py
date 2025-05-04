class Solution(object):
    def lengthOfLastWord(self, s):
        i = len(s) - 1
        counter = 0
        Word = False
    
        while i >= 0:
        # Skip trailing spaces and non-alphanumeric characters
            if not s[i].isalnum() and not Word:
                i -= 1
        # Start counting when you find a word character
            elif s[i].isalnum():
                Word = True
                counter += 1
                i -= 1
        # If you found a word and encounter a space or symbol, break
            elif Word and not s[i].isalnum():
                break

        return counter
