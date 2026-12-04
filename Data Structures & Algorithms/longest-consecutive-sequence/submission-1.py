class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numHashSet = set(nums)
        result = 0
        for num in numHashSet:
            if num - 1 not in numHashSet:
                length = 1
                while num + length in numHashSet:
                    length = length + 1
                result = max(length, result)
                

        return result 


        
