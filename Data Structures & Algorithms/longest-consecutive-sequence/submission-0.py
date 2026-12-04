class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        newArray = sorted(nums)
        curLongest = [newArray[0]]
        result = 1

        for i in range(len(newArray) - 1):
            if newArray[i] == newArray[i+1] - 1:
                curLongest.append(newArray[i+1])
                result = max(result, len(curLongest))
            elif newArray[i] == newArray[i+1]:
                pass
            else:
                curLongest = []
                curLongest.append(newArray[i+1])

        return result
        



