class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        numHashSet = set(nums)
        if len(nums) > len(numHashSet):
            return True
        else:
            return False
    
        
            