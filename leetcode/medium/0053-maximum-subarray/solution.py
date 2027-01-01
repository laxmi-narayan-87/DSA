class Solution:
    def maxSubArray(self, nums):
        maxsum=float('-inf')
        currentsum=0
        for num in nums:
            currentsum=max(currentsum+num, num)
            maxsum=max(maxsum,currentsum)
        return maxsum