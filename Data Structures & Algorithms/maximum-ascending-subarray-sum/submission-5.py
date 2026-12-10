class Solution:
    def maxAscendingSum(self, nums: List[int]) -> int:
        max = 0
        total = 0
        for i in range(len(nums)):
            total += nums[i]
            if total > max:
                max = total
            if i < len(nums) -1:
                if nums[i] >= nums[i+1]:
                    total = 0
        
        return max
                