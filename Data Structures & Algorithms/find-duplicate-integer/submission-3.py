class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        array = [0] * len(nums)
        for num in nums:
            if array[num - 1]: 
                return num
            array[num - 1] = 1
        return -1