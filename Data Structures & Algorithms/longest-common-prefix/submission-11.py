class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        n = len(strs)
        prefix = strs[0]
        for i in range(1, n):
            # q=[]
            j=0
            if min(len(prefix), len(strs[i])) == 0:
                return ""
            for j in range(min(len(prefix), len(strs[i]))):
                if strs[i][j] != prefix[j]:
                    break 
            else:
                j+=1
            prefix = prefix[:j]
        return prefix