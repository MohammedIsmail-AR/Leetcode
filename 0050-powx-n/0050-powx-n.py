class Solution:
    def myPow(self, x: float, n: int) -> float:
        neg = n < 0
        if neg:
            n = -n
        
        res = 1.0
        while n > 0:
            if n % 2 == 1:
                res *= x
            x *= x
            n //= 2
            
        return 1.0 / res if neg else res  