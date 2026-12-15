class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        for i in nums:
            strg=str(i)
            if int(strg[::-1]) not in nums:
                return i
        return -1

            
            