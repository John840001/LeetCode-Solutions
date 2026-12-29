class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        if not nums:
            return 0

        i = 1
        a = 1

        while i < len(nums):
            if nums[i] != nums[i-1]:
                nums[a] = nums[i]
                a += 1
            i += 1

        return a
