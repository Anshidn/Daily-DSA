class Solution:
    def dominantIndex(self, nums: list[int]) -> int:
        largest_num=max(nums)
        index_of_large=nums.index(largest_num)
        for i in nums:
            if i!=largest_num and (i*2)>largest_num:
                return -1
        return index_of_large
