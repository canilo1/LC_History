class Solution(object):
    def isAnagram(self, s, t):
        Checker = False
        if(len(s) == len(t)):
            for char in set(s):
                if(t.count(char)!= 0 and (s.count(char) == t.count(char))):
                    Checker = True
                else:
                    Checker = False
                    return Checker
        else:
            return False 

        return Checker
    
