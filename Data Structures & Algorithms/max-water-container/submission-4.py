class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # maxAmount = height x width = min(height[i], height[j]) x (j-i)
        maxAmount = 0
        i = 0
        j = len(heights) - 1

        maxAmount = min(heights[i], heights[j]) * (j-i)

        while i < j:
            currAmount = min(heights[i], heights[j]) * (j-i) #2
            maxAmount = max(currAmount, maxAmount)
            if heights[i] < heights[j]:
                i+=1
            else:
                j-=1
        return maxAmount