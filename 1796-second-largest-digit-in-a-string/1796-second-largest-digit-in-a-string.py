class Solution(object):
    def secondHighest(self, s):
        ans=[]
        for i in s:
            if i.isdigit():
                if i not in ans:
                    ans.append(i)

        ans.sort(reverse=True)

        if len(ans)<2:
            return -1
        return int(ans[1])
        



        """
        :type s: str
        :rtype: int
        """
        