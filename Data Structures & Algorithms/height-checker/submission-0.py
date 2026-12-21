class Solution:
    def heightChecker(self, heights: List[int]) -> int:
        sorted_heights = sorted(heights)
        uncorrect = 0
        for i in range(len(heights)):
            if sorted_heights[i] != heights[i]:
                uncorrect += 1
        
        return uncorrect