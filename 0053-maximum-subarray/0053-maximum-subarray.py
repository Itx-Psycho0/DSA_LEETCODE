class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        curr = 0
        maxSum = nums[0]
        for num in nums:
            if curr <0 :
                curr =0
            curr = curr + num
            maxSum = max(curr,maxSum)
        return maxSum
        