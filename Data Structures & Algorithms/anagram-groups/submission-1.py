import copy
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # act cat hat , pots, stop, tops
        n = len(strs)
        l = copy.deepcopy(strs)
        d={}
        for i in range(n):
            l[i]="".join(sorted(l[i]))
      
        for i in range(n):
            if l[i] not in d:
                d[l[i]] = [i]
            else:
                d[l[i]].append(i)
        res=[]
        for key,value in d.items():
            mid_res =[]
            for i in value:
                mid_res.append(strs[i])
            res.append(mid_res)
        
        return res

        