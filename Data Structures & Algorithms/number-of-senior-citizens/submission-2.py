class Solution:
    def countSeniors(self, details: List[str]) -> int:
        num = 0

        for i in details:
            s=i[11]+i[12]
            if int(s)>60:
                num += 1
        return num