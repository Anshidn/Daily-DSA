class Solution:
    def distributeCandies(self, candyType: list[int]) -> int:
        n=len(set(candyType))
        max_candies=len(candyType)//2
        if max_candies > n:
            return n
        else:
            return max_candies
        
        