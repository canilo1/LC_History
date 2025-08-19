class Solution(object):
    def fizzBuzz(self, n):
        resultArray = []
        for i in range(1,n+1):
            if(i%3== 0 and i%5 == 0):
                resultArray.append("FizzBuzz")
                print('This is fizzBuz')
            elif(i%3 == 0 ):
                resultArray.append("Fizz")
                print("Fizz")
            elif(i%5== 0):
                resultArray.append("Buzz")
                print("Buzz")
            else:
                resultArray.append(str(i))
                print("i",i)
        return resultArray