from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # act cat hat , pots, stop, tops
        n = len(strs)
        d=defaultdict(list)
        for string in strs:
            char = [0]*26
            for i in range(len(string)):
                char[ord(string[i])-97] += 1
            s = tuple(char)
            d[s].append(string)
        
        return list(d.values())
