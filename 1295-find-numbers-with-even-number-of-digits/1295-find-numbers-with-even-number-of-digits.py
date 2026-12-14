class Solution:
    def findNumbers(self, nums: list[int]) -> int:   
        out=0
        for i in nums:
            if len(str(i)) % 2==0:
                out+=1
        return out