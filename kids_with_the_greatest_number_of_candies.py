class Solution(object):
    def kidsWithCandies(self, candies, extraCandies):
        """
        :type candies: List[int]
        :type extraCandies: int
        :rtype: List[bool]
        """
        max_candies = max(candies)
        result = []
        for i in range (len(candies)):
            if candies[i] + extraCandies >= max_candies:
                result.append(True)
            else:
                result.append(False)
        return result

sol = Solution()
candies = [4,2,1,1,2]
extraCandies = 1
output = sol.kidsWithCandies(candies, extraCandies)
print(output)