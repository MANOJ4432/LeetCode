from collections import deque
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ""
        countT=[0]*58
        for char in t:
            countT[ord(char)-ord('A')]+=1
        countS=[0]*58
        def valid():
            for i in range(58):
                if countS[i] < countT[i]:
                    return False
            return True
        q=[0,0]
        l,r=0,0
        n=len(s)
        ans=[0,n]
        while r < len(s):
            countS[ord(s[r])-ord('A')]+=1
            q[1]=r
            while valid():
                if q[1]-q[0]+1 < ans[1]-ans[0]+1:
                        ans=q[:]
                countS[ord(s[l])-ord('A')]-=1
                l+=1
                q[0]=l
            r+=1
        if ans==[0,n]:
            return ""
        output=""
        for i in range(ans[0],ans[1]+1):
            output+=s[i]
        return output
