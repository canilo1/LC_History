class Solution(object):
    def mergeAlternately(self, word1, word2):
        lenword1 = len(word1)
        lenword2 = len(word2)
        Counter = 0
        tempString = ""
        while Counter<= min(lenword1,lenword2)-1:
            tempString+=word1[Counter] + word2[Counter]
            Counter+=1
        if(Counter<lenword1):
            tempString+=word1[Counter::]
        if(Counter<lenword2):
            tempString+=word2[Counter::]
        return tempString