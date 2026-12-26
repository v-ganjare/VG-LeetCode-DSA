class Solution(object):
    def threeSumClosest(self, nums, target):
        nums.sort()
        nearest=nums[0]+nums[1]+nums[2]
        for i in range(len(nums)-2):
            left=i+1
            right=len(nums)-1

            while left<right:
                sum=nums[i]+nums[left]+nums[right]
                diff=abs(target-sum)
                if abs(target-nearest)>diff:
                    nearest=sum
                
                if sum < target:
                    left += 1
                else:
                    right -= 1
             
        
        return nearest

            

        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        