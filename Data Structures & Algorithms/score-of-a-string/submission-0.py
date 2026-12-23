class Solution:
    def scoreOfString(self, s: str) -> int:
        output=0
        Ls=list(s)
        n=len(Ls)
        a=0
        for i in range(n-1):
            a=abs(ord(Ls[i])-ord(Ls[i+1]))
            output+=a
        return output

