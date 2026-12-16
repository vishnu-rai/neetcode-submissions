class Solution:
    def findRedundantConnection(self, edg: List[List[int]]) -> List[int]:
        num=len(edg)
        par=[i for i in range(num+1)]
        rank=[1]*(num+1)
        def find(n):
            if n!=par[n]:
                par[n]=find(par[n])
            return par[n]

        def union(n1,n2):
            p1,p2=find(n1),find(n2)
            if p1==p2:
                return False
            if rank[p1]>rank[p2]:
                par[p2]=p1
                rank[p1]+=rank[p2]
            else:
                par[p1]=p2
                rank[p2]+=rank[p1]
            return True
        for i,j in edg:
            if not union(i,j):
                return [i,j]