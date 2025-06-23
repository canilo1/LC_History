class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        LP = 0
        seen_chars = {}
        max_len = 0

        for RP in range(len(s)):
            char = s[RP]
            if char in seen_chars and seen_chars[char] >= LP:
                LP = seen_chars[char] + 1

            seen_chars[char] = RP  
            max_len = max(max_len, RP - LP + 1)

        return max_len



'''
1. Initialize left = 0
2. Initialize a set or dict to track seen chars
3. For each char at index `right` in string:
   - If char not in set → add it, update max
   - If char is in set → move `left` forward & remove chars until it's not
'''


 

                 

        