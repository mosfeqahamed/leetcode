class Solution(object):
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        pro = 1
        for i in range (len(nums)):
            if nums[i] == 0:
                continue
            pro *= nums[i]
        
        print(pro)
        
        result = []
        for i in range (len(nums)):
            result.append(int(pro/(i+1)))
        
        return result

sol = Solution()
nums = [-1,1,0,-3,3]
output = sol.productExceptSelf(nums)
print(output)