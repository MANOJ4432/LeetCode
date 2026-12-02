class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        parent=[i for i in range(len(s))]
        new_lis=[(i,value) for i,value in enumerate(s)]
        print(new_lis)
        def findUltimateParent(x):
            while parent[x]!=x:
                parent[x]=parent[parent[x]]
                x=parent[x]
            return x
        def union(a,b):
            pu,pv=findUltimateParent(a),findUltimateParent(b)
            if pu!=pv:
                parent[pv]=pu
        
        for pair in pairs:
            union(pair[0],pair[1])
        group={}
        for i in range(len(s)):
            pi=findUltimateParent(i)
            if pi not in group:
                group[pi]=set()
            group[pi].add(i)
        s=list(s)
        def perform(s,g):
            indexes=list(group[g])
            indexes.sort()
            lis=[]
            for i in group[g]:
                lis.append(s[i])
            lis.sort()
            j=0
            for i in indexes:
                s[i]=lis[j]
                j+=1
        for g in group.keys():
            perform(s,g)
        new_lis=[(i,value) for i,value in enumerate(s)]
        print(new_lis)
        return "".join(s)
