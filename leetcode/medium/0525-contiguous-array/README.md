# Contiguous Array

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given a binary array `nums`, return  *the maximum length of a contiguous subarray with an equal number of* `0` *and* `1`.

 

Original
Python
 **Example 1:** 

```
Input: nums = [0,1]
Output: 2
Explanation: [0, 1] is the longest contiguous subarray with an equal number of 0 and 1.

```

 **Example 2:** 

```
Input: nums = [0,1,0]
Output: 2
Explanation: [0, 1] (or [1, 0]) is a longest contiguous subarray with equal number of 0 and 1.

```

 **Example 3:** 

```
Input: nums = [0,1,1,1,1,1,0,0,0]
Output: 6
Explanation: [1,1,1,0,0,0] is the longest contiguous subarray with equal number of 0 and 1.

```

 

 **Constraints:** 

- 1 <= nums.length <= 105
- nums[i] is either 0 or 1.

## Solution

**Language:** Python  
**Runtime:** 107 ms (beats 75.29%)  
**Memory:** 15.5 MB (beats 93.53%)  
**Submitted:** 2026-12-02T16:05:14.975Z  

```py
class Solution(object):
    def findMaxLength(self, nums):
        d = {0: -1}
        count = ans = 0
        for i, n in enumerate(nums):
            count += 1 if n == 1 else -1
            if count in d:
                ans = max(ans, i - d[count])
            else:
                d[count] = i
        return ans
```

---

[View on LeetCode](https://leetcode.com/problems/contiguous-array/)