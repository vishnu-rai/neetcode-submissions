class Solution:

    def encode(self, strs: List[str]) -> str:
        ans=""
        for s in strs:
            for c in s:
                a=ord(c)
                a+=2
                ch=chr(a)
                ans=ans+ch
            ans=ans+' '
        return ans

    def decode(self, s: str) -> List[str]:
        ans=[]
        st=""
        for c in s:
            if c==' ':
                ans.append(st)
                st=""
                continue
            a=ord(c)
            a-=2
            ch=chr(a)
            st+=ch
        return ans