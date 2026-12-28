class Solution:
    def isPalindrome(self, s: str) -> bool:
        string=''.join(e for e in s if e.isalnum())
        string=string.lower()
        print(string)
        rev_string=string[::-1]
        print(rev_string)
        if string==rev_string:
            return True
        return False