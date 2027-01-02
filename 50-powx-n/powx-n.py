class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n==0:
            return 1
        if n<0:
            return 1/self.myPow(x,-n)    
        #return x*self.myPow(x,n-1)   
        half=self.myPow(x,n//2)
        if n%2==0:
            return half*half
        return x*half*half    
        