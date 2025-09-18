class Solution(object):
    def longestCommonPrefix(self, strs):
        if not strs:
            return ""
        tempString = ""
        minString = min(strs, key=len)
        for i in range(len(minString)):
            char = minString[i]
            for element in strs:
                if(element[i] != char):
                    return tempString
            tempString+=char
        return tempString