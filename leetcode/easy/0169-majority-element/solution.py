class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        maj=None
        count=0
        n=len(nums)
        for i in nums:
            if count==0:
                maj=i
            count+=1 if i==maj else -1
        if nums.count(maj)>n//2:
            return maj
        return -1