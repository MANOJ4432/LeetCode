class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def valid(x):
            ans=x//a+x//b+x//c-x//LCM(a,b)-x//LCM(b,c)-x//LCM(a,c)+x//LCM(LCM(a,b),c)
            return ans
        l,h=min(a,b,c),min(a,b,c)*n
        while l < h:
            mid=(l+h)//2
            if valid(mid) >= n:
                h=mid
            else:
                l=mid+1
        return l
def GCD(a,b):
    if b == 0:
        return a
    return GCD(b,a%b)
def LCM(a,b):
    return a*b // GCD(a,b)

    

            
