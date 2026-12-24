class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        L=0
        for i in range(len(s)-1,-1,-1):
            if s[i] != " ":
                L+=1
            elif L > 0:
                break
        return L