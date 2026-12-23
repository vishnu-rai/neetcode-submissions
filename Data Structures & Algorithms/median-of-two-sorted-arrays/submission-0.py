class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:

        A,B=nums1,nums2
        if len(A)>len(B):
            A,B=B,A

        n=len(A)+len(B)
        h=(n+1)//2

        l,r=0,len(A)

        while l<=r:
            
            a=(l+r)//2
            
            b=h-a

            A_left = A[a-1] if a>0 else float('-inf')
            A_right = A[a] if a<len(A) else float('inf')

            B_left = B[b-1] if b>0 else float('-inf')
            B_right = B[b] if b<len(B) else float('inf')

            if A_left<=B_right and B_left<=A_right:
                if n%2:
                    return float(max(A_left,B_left))
                return (max(A_left,B_left)+min(A_right,B_right))/2.0
            elif A_left>B_right:
                r=a-1
            else:
                l=a+1