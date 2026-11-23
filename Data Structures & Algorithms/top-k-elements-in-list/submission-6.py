from collections import Counter
from typing import List
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dd={}
        dd=Counter(nums)
        d=dict(sorted(dd.items(), key=lambda item: item[1], reverse=True))
        r=[]
        x=0
        for i,j in d.items():
            if len(r)==k:
                break
            r.append(i)
            x+=1
        return r