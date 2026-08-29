class Solution:
    def validWordAbbreviation(self, word: str, abbr: str) -> bool:
        n=len(word)
        m=len(abbr)
        i,j=0,0

        while i<n and j<m:
            if abbr[j]=='0':  #abbr and word are strings
                return False

            if word[i]==abbr[j]:
                i,j=i+1,j+1

            elif abbr[j].isalpha():
                return False    #symbols;false

            else:
                subLen=0
                while j<m and abbr[j].isdigit():
                    subLen = (subLen * 10) + int(abbr[j]) #set substring length 
                    j+=1

                i+=subLen  #in word, move i from entire substring 

        return i==n and j==m
                