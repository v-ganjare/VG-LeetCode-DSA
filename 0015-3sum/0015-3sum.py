class Solution(object):
    def threeSum(self, num):
        num.sort()
        result=[]
        for i in range(len(num)-2):
            left=i+1
            right=len(num)-1

            while left<right:
                sum=num[i]+num[left]+num[right]

                if sum==0:
                    ans=[num[i],num[left],num[right]]
                
                    if ans not in result:
                        result.append(ans)
                    left+=1
                    right -=1
                
                elif sum<0:
                    left+=1
                else:
                    right -=1
        return result
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        