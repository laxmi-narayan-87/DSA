class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        count=0
        n=len(nums)
        for i in range(n):
            for j in range(i,n):
                if nums[i]==nums[j]:
                    count+=1
        if count>=n/2:
            return nums[i]