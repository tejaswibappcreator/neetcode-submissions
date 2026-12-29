class Solution:
    def countSeniors(self, details: List[str]) -> int:
        num = 0
        for i in details:
            ten = ord(i[11])-ord("0")
            one = ord(i[12])-ord("0")
            age = ten*10 + one
            if age>60:
                num += 1
        return num