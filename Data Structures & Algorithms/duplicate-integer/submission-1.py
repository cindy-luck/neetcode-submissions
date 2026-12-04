class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        numHashSet = set()
        for num in nums:
            if num in numHashSet:
                return True
            numHashSet.add(num)
        return False
