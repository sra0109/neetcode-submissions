class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        a1 = [0]*26
        a2 = [0]*26
        n = len(s)
        m = len(t)
        if n!=m:
            return False
        for i in range(n):
            a1[ord(s[i])-97]+=1
            a2[ord(t[i])-97]+=1
        if a1==a2:
            return True 
        return False

        

        