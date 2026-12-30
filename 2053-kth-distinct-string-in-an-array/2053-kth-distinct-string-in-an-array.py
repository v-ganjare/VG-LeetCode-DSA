class Solution(object):
    def kthDistinct(self, arr, k):
        res=[]
        for i in arr:
            if arr.count(i)==1:
                res.append(i)

        if len(res) >=k :
            return res[k-1]

        return ""
            
        """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """
        