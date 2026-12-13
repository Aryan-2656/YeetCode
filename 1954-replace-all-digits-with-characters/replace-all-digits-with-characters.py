class Solution:
    def replaceDigits(self, s: str) -> str:
        new = ''

        for i in range(len(s)):
            if (i+1) % 2 == 0:
                new = new + chr(int(ord(s[i-1]))+int(s[i]))
            else:
                new = new + s[i]
        return new

        #note ord() gives ascii value of a character and chr() turns an ascii value back to corresponding character 
        