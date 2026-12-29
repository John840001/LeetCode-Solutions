class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        
        n = res = 0

        for x in nums:
            if n == 0:
                res = x

            n += 1 if x == res else -1
        
        return res