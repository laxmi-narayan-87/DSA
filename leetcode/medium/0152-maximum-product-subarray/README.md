# Maximum Product Subarray

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an integer array `nums`, find a subarray that has the largest product, and return *the product*.

The test cases are generated so that the answer will fit in a **32-bit** integer.

 **Note** that the product of an array with a single element is the value of that element.

 

 **​​​​​​​Example 1:** 

```
Input:
Original
Python3
 nums = [2,3,-2,4]
Output: 6
Explanation: [2,3] has the largest product 6.

```

 **Example 2:** 

```
Input: nums = [-2,0,-1]
Output: 0
Explanation: The result cannot be 2, because [-2,-1] is not a subarray.

```

 

 **Constraints:** 

- `1 <= nums.length <= 2 * 104`
- `-10 <= nums[i] <= 10`
- The product of any subarray of `nums` is **guaranteed** to fit in a **32-bit** integer.

## Solution

**Language:** Python  
**Runtime:** 4 ms (beats 77.06%)  
**Memory:** 20.2 MB (beats 10.53%)  
**Submitted:** 2027-01-01T14:36:58.391Z  

```py
class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        maxi = nums[0]
        mini = nums[0]
        ans = nums[0]
        for i in range(1, len(nums)):
            if nums[i] < 0:
                maxi, mini = mini, maxi
            maxi = max(nums[i], maxi * nums[i])
            mini = min(nums[i], mini * nums[i])
            ans = max(ans, maxi)
        return ans
```

---

[View on LeetCode](https://leetcode.com/problems/maximum-product-subarray/)