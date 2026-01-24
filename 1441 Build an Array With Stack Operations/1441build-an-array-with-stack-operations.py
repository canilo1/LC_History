class Solution(object):

    #PSUEDOCODE:
        #we have a target that goes from [1,3]
    def buildArray(self, target, n):
        stack = []
        Counter = 1
        for i in range(1,n+1):
            if(i in target):
                stack.append("Push")
                Counter+=1
                if(Counter>len(target)):
                    break
            else:
                stack.append("Push")
                stack.append("Pop")
        return stack
#Expeted:["Push","Pop","Push","Pop","Push","Push","Push","Push","Push","Pop","Push","Push"]