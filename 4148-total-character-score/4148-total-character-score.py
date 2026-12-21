class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        output=0
        for i in range(len(chars)):
            count=word.count(chars[i])
            output+=min(count,limits[i])
        return output
