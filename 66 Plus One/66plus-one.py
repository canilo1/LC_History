class Solution(object):
    def plusOne(self, digits):
        Digit = 0
        resarray = []
        for index,number in enumerate(reversed(digits)):
            Digit+=number*(10**index)
            print("This is the digt",Digit)
        Digit+=1
        Digit = str(Digit)
        for char in Digit:
            resarray.append(int(char))
        print("This is resArray",resarray)
        return resarray