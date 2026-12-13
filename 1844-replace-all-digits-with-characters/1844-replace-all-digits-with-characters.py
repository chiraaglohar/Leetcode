class Solution:
    def replaceDigits(self, s: str) -> str:
        return ''.join(i&1 and chr(ord(s[i-1])+int(c)) or c for i,c in enumerate(s))