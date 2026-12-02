class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l,r,ans=0,0,0
        max_count=0
        count={}
        def maxArrCount():
            maxi=0
            for value in count.values():
                if value > maxi:
                    maxi=value
            return maxi
        while r < len(s):
            if s[r] not in count:
                count[s[r]]=0
            count[s[r]]+=1
            max_count=maxArrCount()
            if r-l+1-max_count > k:
                count[s[l]]-=1
                if count[s[l]]==0:
                    del count[s[l]]
                l+=1
                max_count=maxArrCount()
            if r-l+1-max_count <= k:
                ans=max(ans,r-l+1)
            r+=1
        return ans