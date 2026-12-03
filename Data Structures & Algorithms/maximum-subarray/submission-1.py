class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # [2,-3,(4,-2,2,1,-1,4)]
        # [4,-2,2,1,-1,4]

        #just return the largest possible sum

        maxSum = 0
        previousSum = 0
        for num in nums:
            currentSum = num + previousSum #4
            if currentSum < 0:
                previousSum = 0
                maxSum = -1 #-1
            else:
                maxSum = max(currentSum, maxSum) #4
                previousSum = currentSum #4

        return maxSum