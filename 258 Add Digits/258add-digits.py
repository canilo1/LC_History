class Solution(object):
    def addDigits(self, num):
        num = str(num)
        array = list(num)

        if len(array) == 1:
            return int(num)
        else:
            resNum = 0
            for char in array:
                resNum += int(char)
            return self.addDigits(resNum)
